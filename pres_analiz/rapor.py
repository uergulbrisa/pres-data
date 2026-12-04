from pathlib import Path

import numpy as np
import pandas as pd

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


def raporu_yaz(veri, tablolar, cikti, minimum, katsayi):
    p = Path(cikti)
    lines = [
        "# Ürün–makine–C sıralaması",
        "",
        f"Kaynak: `{p.name}`. {veri['kaynak_satir_sayisi']} kaynak satırı; {len(veri['uzun'])} sayısal ölçüm.",
        "",
        "**EN İYİ = EN DÜŞÜK SKOR. EN KÖTÜ = EN YÜKSEK SKOR. Sıra 1 en düşük skora aittir.** "
        "Skor bir istatistiksel güven veya zaman içi kararlılık ölçüsü değildir. Makine/parti/ayar etkileri nedensel olarak ayrılmamıştır.",
        "",
        f"Asgarî adet: {minimum}. Eşik altındaki ölçümler korunur, aday sırası verilmez. Eşit skorlarda adaylar birlikte gösterilir. "
        "Tek uygun seçenek varsa karşılaştırmalı kazanan sayılmaz.",
        "",
        f"Skor = 0.20 Q10 + 0.40 Q25 + 0.40 Medyan + {katsayi:g} × [0.25(Q75−Medyan) + 0.15(P90−Medyan)]. "
        "Katsayı 1 iken medyan terimi sadeleşir. Tam hassasiyetle sıralanır; tabloda gösterim yuvarlanır.",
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
            "Adetler kullanılabilir sayısal ölçümleri sayar. Kaynak adetleri değiştirilmez. Tam kayıt `veri_kalitesi.csv` dosyasındadır.",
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
            "Makine, ürün ve çift sıralamaları kategori_siralamasi.csv içindedir.",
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
                "[Tüm farklar](kaynak_farklari.csv) güncel eksi referans yönündedir. "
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
            "Liste konumu zaman değildir. Eksiklerin yerine sıfır konmaz, uç ölçümler silinmez. "
            "Kaynak kopyası ve SHA-256, ayarlar ve sürümler `calisma_kaydi.json` içindedir. "
            "Dosya adındaki benzersiz çalışma kimliği eski sonuçların üzerine yazılmasını önler.",
        ]
    )
    (p / "Rapor.md").write_text("\n".join(lines), encoding="utf-8")
