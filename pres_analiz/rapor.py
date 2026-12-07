from pathlib import Path

import numpy as np
import pandas as pd

from .oneriler import _olcum_gunu, ONERI_KURALI
from .istatistik import _aday_etiketleri
from .veri import guvenli_dosya_adi


def _markdown_tablo(df, kolonlar, maksimum=None):
    df = df[kolonlar].head(maksimum) if maksimum is not None else df[kolonlar]

    def fmt(v):
        if pd.isna(v):
            return "—"
        if isinstance(v, (float, np.floating)):
            return f"{v:.3f}"
        return str(v).replace("|", " / ").replace("\n", " ")

    return "\n".join(
        ["| " + " | ".join(kolonlar) + " |", "|" + "|".join(["---"] * len(kolonlar)) + "|"]
        + ["| " + " | ".join(fmt(x) for x in row) + " |" for row in df.itertuples(index=False, name=None)]
    )


def _zaman_kapsami(uzun):
    if "tarih" not in uzun:
        return ["Kaynakta tarih alanı yok. Yorumlar ölçümlerin düzeyini ve yayılımını kapsar."], None
    tarihler = uzun.tarih.map(_olcum_gunu)
    gunler = sorted(set(tarihler.dropna()))
    mesajlar = []
    if gunler:
        mesajlar.append(f"{gunler[0]:%d.%m.%Y} ile {gunler[-1]:%d.%m.%Y} arasında "
                        f"{len(gunler)} ayrı günde ölçüm var.")
        if len(gunler) > 1:
            once, sonra = max(zip(gunler, gunler[1:]), key=lambda c: c[1] - c[0])
            bos = (sonra - once).days - 1
            if bos:
                mesajlar.append(f"En uzun kayıt boşluğu {once:%d.%m.%Y} ile {sonra:%d.%m.%Y} "
                                f"arasındaki {bos} tam gün. Bu dönemde ölçümün nasıl değiştiği bilinmiyor.")
        else:
            mesajlar.append("Tek günlük gözlem, günler arası kararlılığı değerlendirmek için yetersiz.")
    if tarihler.isna().any():
        mesajlar.append(f"{tarihler.isna().sum()} ölçümün tarihi boş veya okunamadı. "
                        "Gün hesapları yalnızca okunabilen tarihlere dayanıyor.")
    gun_kumeleri = uzun.assign(gun=tarihler).groupby(["makine", "urun", "kategori"]).gun.agg(
        lambda g: set(g.dropna())
    ).to_dict()
    return mesajlar, gun_kumeleri


def _karar_ozeti(veri, siralar, minimum):
    zaman, gunler = _zaman_kapsami(veri["uzun"])
    ciftler = siralar[siralar.duzey == "makine_urun"]
    satirlar = []
    for (makine, urun), grup in ciftler.groupby(["makine", "urun"]):
        uygun = grup.dropna(subset=["sira"])
        liderler = uygun[uygun.sira == 1]
        if len(uygun) < 2:
            yorum = f"Karşılaştırma için en az iki kategoride {minimum}’er ölçüm gerekiyor."
        elif len(liderler) > 1:
            yorum = "İlk sırayı " + ", ".join(liderler.kategori) + " paylaşıyor."
        else:
            lider = liderler.iloc[0]
            dar = uygun[uygun.iqr == uygun.iqr.min()]
            dusuk = uygun[uygun.medyan == uygun.medyan.min()]
            yorum = (f"{lider.kategori} skorla ilk sırada ({int(lider.adet)} ölçüm). "
                     f"Tipik değer {lider.medyan:.4g}, orta %50’nin genişliği {lider.iqr:.4g}. ")
            if lider.kategori in set(dar.kategori) and lider.kategori in set(dusuk.kategori):
                yorum += "Hem tipik değer hem yayılım bu grupta en düşük düzeyde."
            else:
                yorum += (f"En düşük tipik değer {', '.join(dusuk.kategori)} ({dusuk.medyan.min():.4g}), "
                          f"en dar yayılım {', '.join(dar.kategori)} ({dar.iqr.min():.4g}).")
        satir = {"Makine": makine, "Ürün": urun, "Eşiği geçen kategoriler": len(uygun), "Yorum": yorum}
        if gunler is not None and len(uygun) >= 2:
            ortak = set.intersection(*(gunler.get((makine, urun, k), set()) for k in uygun.kategori))
            satir["Ortak ölçüm günü"] = len(ortak)
        satirlar.append(satir)
    tablo = pd.DataFrame(satirlar)
    sayi = sum(r["Eşiği geçen kategoriler"] >= 2 for r in satirlar)
    lines = ["## Sonuçları nasıl yorumlamalı?", "",
             f"{len(satirlar)} makine–ürün çiftinin {sayi} tanesinde en az iki kategori karşılaştırılabildi. "
             f"Her kategori için alt sınır {minimum} sayısal ölçüm.", "",
             "Tipik değer medyandır. Yayılım, ölçümlerin ortadaki yarısının kapladığı aralıktır. "
             "Düşük medyan ve dar yayılım birlikte tercih edilir. Skor sırası ile bu iki ölçüyü yan yana okuyun.",
             "", *zaman, ""]
    if gunler is not None:
        lines.extend(["Ortak ölçüm günü, sıralanan kategorilerin tümünün aynı makine ve üründe ölçüldüğü "
                      "günleri sayar. Sıfırsa dönem farkı kategori karşılaştırmasını etkilemiş olabilir. "
                      "Skorlar tüm ölçümleri kullanır.", ""])
    if satirlar:
        lines.extend([_markdown_tablo(tablo, list(tablo.columns)), ""])
    return lines


def _skor_sinamasi(tablo):
    lines = ["## Geçmişten seçilen kategori sonraki ölçümlerde nasıl performans verdi?", "",
             "Her makine–ürün çiftinde tarihli günlerin yaklaşık ilk üçte ikisiyle aday seçilir. "
             "Sonraki dönemde uygun kategorilerin birlikte ölçüldüğü günler karşılaştırılır. "
             "Her iki dönemde kategori başına ölçüm eşiği uygulanır. "
             "En az iki ortak sınama günü gerekir. Ayrıntılar Excel’de skor_dogrulamasi sayfasındadır.", ""]
    sayi = tablo[["Makine", "Ürün"]].drop_duplicates().shape[0]
    sinanan = tablo[tablo.Durum == "Sınandı"].copy()
    if not sinanan.empty:
        sinanan = sinanan.groupby(["Makine", "Ürün"]).filter(lambda grup: len(grup) == 3)
    lines.append(f"Üç yöntemin aynı koşullarda sınanabildiği çift sayısı {len(sinanan) // 3} / {sayi}.")
    if sinanan.empty:
        lines.extend(["Mevcut verilerle yöntemlerin ileri tarihli performansı karşılaştırılamadı.", ""])
    else:
        ozet = sinanan.groupby("Yöntem").agg(
            **{"En düşük sınama medyanını seçtiği çift": ("En düşük medyana fark", lambda x: (x == 0).sum()),
               "En dar sınama IQR’sini seçtiği çift": ("En dar IQR’ye fark", lambda x: (x == 0).sum())}
        ).reset_index()
        lines.extend(["Eşit en iyi değerler sayıya dahildir. Her makine–ürün çifti bir kez sayılır.", "",
                      _markdown_tablo(ozet, list(ozet.columns)), ""])
    return lines


def raporu_yaz(veri, tablolar, cikti, minimum, katsayi, kaynak_adi=None):
    p = Path(cikti)
    lines = [
        "# Ürün–makine–C sıralaması",
        "",
        f"Kaynak: `{kaynak_adi or p.name}`. {veri['kaynak_satir_sayisi']} kaynak satırı; {len(veri['uzun'])} sayısal ölçüm.",
        "",
        "## Bir sonraki üretimde hangi kategori denenmeli?",
        "",
        ONERI_KURALI,
        "",
        _markdown_tablo(tablolar["kategori_onerileri"], ["Makine", "Ürün", "Karar", "Deneme adayı", "Önerilen kategori", "Gerekçe"]),
        "",
        *_skor_sinamasi(tablolar["skor_dogrulamasi"]),
        *_karar_ozeti(veri, tablolar["kategori_siralamasi"], minimum),
        "## Sıralama yöntemi",
        "",
        "**Sıra 1, bu formüle göre en düşük skoru gösterir.** "
        "Skor bir istatistiksel güven veya zaman içi kararlılık ölçüsü değildir. Makine/parti/ayar etkileri nedensel olarak ayrılmamıştır.",
        "",
        f"Asgarî adet: {minimum}. Eşik altındaki ölçümler korunur, aday sırası verilmez. Eşit skorlarda adaylar birlikte gösterilir. "
        "Tek uygun seçenek varsa karşılaştırmalı kazanan sayılmaz.",
        "",
        f"Skor = 0.20 Q10 + 0.40 Q25 + 0.40 Medyan + {katsayi:g} × [0.25(Q75−Medyan) + 0.15(P90−Medyan)]. "
        "Katsayı 1 iken medyan terimi sadeleşir. Düşük alt yüzdelikler daha geniş bir dağılımın skorunu iyileştirebilir. Tam hassasiyetle sıralanır; tabloda gösterim yuvarlanır.",
        "",
        "İki ayrı makine sorusu: Her makinenin en iyi mevcut C’siyle karşılaştırma, ayar seçimine izin verir. "
        "Ortak-C tablosu ise bütün makinelerde adet eşiğini sağlayan aynı C kümesini eşit ağırlıkla kullanır. "
        "Bu ortalama skor, gözlenen ortak kapsamın betimsel özetidir; gerçek üretim karışımı değildir.",
        "",
        "## Veri kalitesi",
        "",
    ]
    k = veri["kalite"]
    lines.extend(
        [
            f"- Eksik hücre: {int((k.hucre_durumu == 'eksik_hucre').sum())}; boş liste: {int((k.hucre_durumu == 'bos_liste').sum())}.",
            f"- Liste içindeki açık eksik eleman: {int(k.eksik_eleman_adedi.sum())}; korunmuş gerçek sıfır: {int((veri['uzun'].deger == 0).sum())}.",
            f"- Bildirilen adet uyuşmazlığı: {int((k.adet_durumu == 'uyusmazlik').sum())}; geçersiz adet: {int((k.adet_durumu == 'gecersiz_adet').sum())}.",
            "Adetler kullanılabilir sayısal ölçümleri sayar. Kaynak adetleri değiştirilmez. Tam kayıt Excel’deki `veri_kalitesi` sayfasındadır.",
            "",
            "## Ürün başına en iyi ve en kötü (yalnız skor)",
            "",
            _markdown_tablo(
                tablolar["urun_karar_ozeti"],
                ["urun", "en_iyi_aday", "en_iyi_skor", "en_kotu_aday", "en_kotu_skor", "siralanan_aday"],
            ),
            "",
        ]
    )
    siralar = tablolar["kategori_siralamasi"]
    genel = siralar[siralar.duzey == "genel"]
    ciftler = siralar[siralar.duzey == "makine_urun"].dropna(subset=["sira"])
    uygun = ciftler.groupby(["makine", "urun"]).filter(lambda g: len(g) >= 2)
    liderler = uygun[uygun.sira == 1]
    lines.extend(
        [
            "## D ölçümü ve kategori performansı",
            "",
            _markdown_tablo(genel, ["kategori", "sira", "adet", "medyan", "iqr", "p90", "istikrar_skoru"]),
            "",
            "Medyan tipik D düzeyini, IQR ortadaki ölçümlerin yayılımını, P90 üst kuyruğu gösterir. "
            "Genel sırada çok ölçülen makine ve ürünlerin ağırlığı daha fazladır. "
            "Makine, ürün ve çift sıralamaları Excel’deki `kategori_siralamasi` sayfasındadır.",
            "",
        ]
    )
    for kategori, grup in liderler.groupby("kategori"):
        lines.append(
            f"- {kategori}, en az iki uygun kategori bulunan "
            f"{uygun.groupby(['makine', 'urun']).ngroups} çiftin {len(grup)} tanesinde "
            "ilk sırayı aldı (eşit birincilikler dahil)."
        )
    lines.append("")
    if "kaynak_farklari" in tablolar:
        farklar = tablolar["kaynak_farklari"]
        ortak = farklar[farklar.karsilastirilabilir]
        lines.extend(
            [
                "## Kaynaklar arası değişim",
                "",
                f"{len(ortak)} hücre iki kaynakta da adet eşiğini sağladı. "
                "Excel’deki `kaynak_farklari` sayfasındaki farklar güncel eksi referans yönündedir. "
                "Negatif skor farkı güncel kaynaktaki daha düşük skoru gösterir.",
                "",
            ]
        )
        if not ortak.empty:
            en_buyuk = ortak.loc[ortak.istikrar_skoru_farki.abs().idxmax()]
            lines.append(
                f"Mutlak skor farkı en yüksek hücrelerden biri {en_buyuk.makine} / "
                f"{en_buyuk.urun} / {en_buyuk.kategori}. Skor farkı {en_buyuk.istikrar_skoru_farki:+.3f}, "
                f"medyan farkı {en_buyuk.medyan_farki:+.3f}, IQR farkı {en_buyuk.iqr_farki:+.3f}."
            )
            lines.append("")
    for u in sorted(tablolar["urun_karar_ozeti"].urun):
        lines.extend(
            [
                f"## Ürün {u}",
                "",
                next(x for x in tablolar["yorumlar"] if x.startswith(f"**{u}:**")),
                "",
                "### Mevcut makine–C seçenekleri",
                "",
                _markdown_tablo(
                    tablolar["urun_makine_c_siralamasi"].query("urun == @u"),
                    [
                        "makine",
                        "kategori",
                        "sira",
                        "adet",
                        "medyan",
                        "iqr",
                        "p90",
                        "istikrar_skoru",
                        "veri_durumu",
                        "pareto_durumu",
                    ],
                ),
                "",
                "### C sabitken makineler",
                "",
                _markdown_tablo(
                    tablolar["ayni_c_makine_siralamasi"].query("urun == @u"),
                    [
                        "kategori",
                        "makine",
                        "ayni_c_makine_sirasi",
                        "adet",
                        "medyan",
                        "iqr",
                        "p90",
                        "istikrar_skoru",
                    ],
                ),
                "",
                "### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)",
                "",
                _markdown_tablo(
                    tablolar["ortak_c_makine_siralamasi"].query("urun == @u").sort_values("makine_sirasi"),
                    ["makine", "ortak_kategoriler", "ortak_c_ortalama_skor", "makine_sirasi", "durum"],
                ),
                "",
                "### Aynı C için ölçülmüş makine farkları",
                "",
            ]
        )
        d = tablolar["makineler_arasi_farklar"]
        for yorum in d.loc[d.urun == u, "yorum"]:
            lines.append("- " + yorum)
        if not (d.urun == u).any():
            lines.append("İki makinede ortak gözlenen kategori olmadığı için karşılaştırma yok.")
        # Skorun en düşük medyan/en dar IQR ile aynı olmak zorunda olmadığını göster.
        a = tablolar["urun_makine_c_siralamasi"]
        a = a[(a.urun == u) & a.adet_esigi_saglandi]
        if len(a):
            med = a[abs(a.medyan - a.medyan.min()) < 1e-12]
            iqr = a[abs(a.iqr - a.iqr.min()) < 1e-12]
            lines.extend(
                [
                    "",
                    f"Açıklayıcı ölçüler: en düşük medyan {_aday_etiketleri(med)}; en dar IQR {_aday_etiketleri(iqr)}. "
                    "Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.",
                ]
            )
        img = p / "grafikler" / f"urun_{guvenli_dosya_adi(u)}.png"
        if img.exists():
            lines.extend(["", f"![{u} makine ve C karşılaştırması]({img.relative_to(p).as_posix()})"])
        lines.append("")
    lines.extend(
        [
            "## İzlenebilirlik",
            "",
            "Ham ölçümlerde kaynak CSV kayıt numarası, liste konumu, makine, ürün ve kategori korunur. "
            "Liste konumu zaman değildir. Eksiklerin yerine sıfır konmaz, uç ölçümler silinmez.",
        ]
    )
    (p / "Rapor.md").write_text("\n".join(lines), encoding="utf-8")
