import itertools

import numpy as np
import pandas as pd


def gelismis_istatistik_hesapla(lst, ceza_katsayisi=1.0):
    if not 0 <= ceza_katsayisi <= 1:
        raise ValueError(
            "İlk sürümde CEZA_KATSAYISI 0–1 arasında olmalı (yüzdelik ağırlıkları negatif olmamalı)."
        )
    a = np.array(lst, dtype=float)
    if not np.isfinite(a).all():
        raise ValueError("İstatistiğe sonlu olmayan sayı geldi; sessiz eleme yapılmaz.")
    n = len(a)
    names = [
        "min",
        "max",
        "ortalama",
        "q10",
        "q25",
        "medyan",
        "q75",
        "p90",
        "std",
        "mad",
        "mad_sag",
        "iqr",
        "cv",
        "robust_cv",
        "outlier_orani",
        "taban_konumu",
        "ust_yayilma_cezasi",
        "agirlikli_ceza",
        "istikrar_skoru",
    ]
    if not n:
        return dict(adet=0, outlier_sayisi=0, **{k: np.nan for k in names})
    q10, q25, med, q75, p90 = np.quantile(a, [0.1, 0.25, 0.5, 0.75, 0.9], method="linear")
    ort = a.mean()
    sd = a.std(ddof=1) if n > 1 else np.nan
    mad = np.median(abs(a - med))
    iqr = q75 - q25
    if mad > 0:
        out = 0.6745 * abs(a - med) / mad > 3
    elif iqr > 0:
        out = (a < q25 - 1.5 * iqr) | (a > q75 + 1.5 * iqr)
    else:
        out = a != med  # Çok tekrarlı merkezdeki az sayıdaki farklı ölçümü de görünür tut.
    taban = 0.2 * q10 + 0.4 * q25 + 0.4 * med
    ceza = 0.25 * (q75 - med) + 0.15 * (p90 - med)
    return dict(
        adet=n,
        min=a.min(),
        max=a.max(),
        ortalama=ort,
        q10=q10,
        q25=q25,
        medyan=med,
        q75=q75,
        p90=p90,
        std=sd,
        mad=mad,
        mad_sag=np.median(a[a >= med] - med),
        iqr=iqr,
        cv=sd / abs(ort) if ort != 0 and n > 1 else np.nan,
        robust_cv=1.4826 * mad / abs(med) if med != 0 else np.nan,
        outlier_sayisi=int(out.sum()),
        outlier_orani=out.mean(),
        taban_konumu=taban,
        ust_yayilma_cezasi=ceza,
        agirlikli_ceza=ceza_katsayisi * ceza,
        istikrar_skoru=taban + ceza_katsayisi * ceza,
    )


def _ozet_tablo(uzun, kapsam, anahtarlar, kategoriler, katsayi):
    sonuc = []
    look = (
        {
            key if isinstance(key, tuple) else (key,): g.deger.tolist()
            for key, g in uzun.groupby(anahtarlar + ["kategori"], sort=True, dropna=False)
        }
        if len(uzun)
        else {}
    )
    for values in (
        kapsam[anahtarlar].drop_duplicates().sort_values(anahtarlar).itertuples(index=False, name=None)
    ):
        for c in kategoriler:
            sonuc.append(
                dict(
                    zip(anahtarlar, values),
                    kategori=c,
                    **gelismis_istatistik_hesapla(look.get(tuple(values) + (c,), []), katsayi),
                )
            )
    return pd.DataFrame(sonuc)


def _sirala(df, anahtarlar, minimum, tolerans):
    """Tam hassasiyetle sırala. Az veri görünür; aday sırası verilmez. Eşit skor aynı sıra."""
    r = df.copy()
    r["adet_esigi_saglandi"] = r.adet >= minimum
    r["veri_durumu"] = np.where(
        r.adet == 0,
        "Veri yok",
        np.where(r.adet_esigi_saglandi, "Adet eşiği sağlandı", "Az ölçüm; sıralama dışı"),
    )
    r["sira"] = pd.Series(pd.NA, index=r.index, dtype="Int64")
    r["_adet_negatif"] = -r.adet
    r["_aday_disi"] = ~r.adet_esigi_saglandi
    kolonlar = list(
        dict.fromkeys(
            anahtarlar
            + ["_aday_disi", "istikrar_skoru", "medyan", "iqr", "_adet_negatif"]
            + [c for c in ["makine", "kategori"] if c in r]
        )
    )
    r = r.sort_values(kolonlar, ascending=True, na_position="last").drop(
        columns=["_adet_negatif", "_aday_disi"]
    )
    for _, g in r.groupby(anahtarlar, dropna=False, sort=False):
        anchor = None
        rank = 0
        for idx, row in g[g.adet_esigi_saglandi].iterrows():
            if anchor is None or row.istikrar_skoru - anchor > tolerans:
                rank += 1
                anchor = row.istikrar_skoru
            r.loc[idx, "sira"] = rank
    return r


def _aday_etiketleri(g):
    return "; ".join(g["makine"].astype(str) + " / " + g["kategori"].astype(str))


def kategori_siralamalari(veri, ciftler, minimum, katsayi, tolerans):
    """Her düzeyde yüzdelikleri doğrudan o düzeyin D ölçümlerinden hesaplar."""
    uzun = veri["uzun"]
    kapsam = veri["kapsam"]
    parcalar = []
    for duzey, kolonlar in [("genel", ["tum_veri"]), ("makine", ["makine"]), ("urun", ["urun"])]:
        if duzey == "genel":
            uzun = uzun.assign(tum_veri="genel")
            kapsam = kapsam.assign(tum_veri="genel")
        ozet = _ozet_tablo(uzun, kapsam, kolonlar, veri["kategoriler"], katsayi)
        sirali = _sirala(ozet, kolonlar, minimum, tolerans)
        parcalar.append(sirali.assign(duzey=duzey))
    parcalar.append(ciftler.assign(duzey="makine_urun"))
    kolonlar = [
        "duzey",
        "makine",
        "urun",
        "kategori",
        "sira",
        "adet",
        "medyan",
        "iqr",
        "p90",
        "istikrar_skoru",
        "veri_durumu",
    ]
    return pd.concat(parcalar, ignore_index=True)[kolonlar]


def karsilastirmalari_hazirla(veri, minimum=3, katsayi=1.0, tolerans=1e-9):
    if not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 2:
        raise ValueError("Asgarî adet en az 2 olan bir tamsayı olmalı.")
    if not np.isfinite(tolerans) or tolerans < 0:
        raise ValueError("Skor eşitlik toleransı sonlu ve negatif olmayan sayı olmalı.")
    s = _ozet_tablo(veri["uzun"], veri["kapsam"], ["urun", "makine"], veri["kategoriler"], katsayi)
    r = _sirala(s, ["urun"], minimum, tolerans)
    ayni_c = _sirala(s, ["urun", "kategori"], minimum, tolerans).rename(
        columns={"sira": "ayni_c_makine_sirasi"}
    )
    ciftler = _sirala(s, ["urun", "makine"], minimum, tolerans)
    c_sira = ciftler[["urun", "makine", "kategori", "sira"]].rename(columns={"sira": "makinede_c_sirasi"})
    r = r.merge(c_sira, on=["urun", "makine", "kategori"], validate="one_to_one")
    # Ürün içi Pareto: medyan, IQR, P90. Bu skor sıralamasının yerine geçmez.
    r["pareto_durumu"] = "Değerlendirme dışı"
    for _, g in r[r.adet_esigi_saglandi].groupby("urun"):
        values = g[["medyan", "iqr", "p90"]].to_numpy()
        for pos, idx in enumerate(g.index):
            dominated = np.any(np.all(values <= values[pos], axis=1) & np.any(values < values[pos], axis=1))
            r.loc[idx, "pareto_durumu"] = (
                "Başka aday üç ölçütte baskın" if dominated else "Pareto adayı / ödünleşim"
            )
    summary = []
    machine_best = []
    fair = []
    diffs = []
    yorumlar = []
    for u, g in r.groupby("urun", sort=True):
        eligible = g[g.adet_esigi_saglandi]
        row = dict(
            urun=u,
            makine_sayisi=g.makine.nunique(),
            toplam_olcum=int(g.adet.sum()),
            siralanan_aday=len(eligible),
            disarida_az_olcum=int(((g.adet > 0) & ~g.adet_esigi_saglandi).sum()),
            en_iyi_aday="",
            en_kotu_aday="",
            en_iyi_skor=np.nan,
            en_kotu_skor=np.nan,
            skor_farki=np.nan,
            yorum="Adet eşiğini sağlayan seçenek yok; karar üretilmedi.",
        )
        if len(eligible):
            best = eligible[abs(eligible.istikrar_skoru - eligible.istikrar_skoru.min()) <= tolerans]
            worst = eligible[abs(eligible.istikrar_skoru - eligible.istikrar_skoru.max()) <= tolerans]
            row.update(
                en_iyi_aday=_aday_etiketleri(best),
                en_kotu_aday=_aday_etiketleri(worst),
                en_iyi_skor=eligible.istikrar_skoru.min(),
                en_kotu_skor=eligible.istikrar_skoru.max(),
                skor_farki=eligible.istikrar_skoru.max() - eligible.istikrar_skoru.min(),
                yorum=(
                    "Tek sıralanabilir aday; karşılaştırmalı kazanan yok."
                    if len(eligible) == 1
                    else "En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez."
                ),
            )
            b = best.iloc[0]
            yorumlar.append(
                f"**{u}:** en düşük skorlu seçenek(ler) {row['en_iyi_aday']}; skor {row['en_iyi_skor']:.3f}. "
                f"En yüksek skorlu seçenek(ler) {row['en_kotu_aday']}; skor {row['en_kotu_skor']:.3f}. "
                f"İlk adayın medyanı {b.medyan:.2f}, IQR'si {b.iqr:.2f}, P90'ı {b.p90:.2f}, n={int(b.adet)}. {row['yorum']}"
            )
        else:
            yorumlar.append(f"**{u}:** {row['yorum']}")
        summary.append(row)
        for m, mg in g.groupby("makine"):
            ok = mg[mg.adet_esigi_saglandi]
            mb = dict(
                urun=u,
                makine=m,
                gozlenen_c="; ".join(mg.loc[mg.adet > 0, "kategori"]),
                en_iyi_c="",
                skor=np.nan,
                n=0,
            )
            if len(ok):
                b = ok[abs(ok.istikrar_skoru - ok.istikrar_skoru.min()) <= tolerans]
                mb.update(en_iyi_c="; ".join(b.kategori), skor=ok.istikrar_skoru.min(), n=int(b.iloc[0].adet))
            machine_best.append(mb)
        ms = sorted(g.makine.unique())
        sets = [set(g.loc[(g.makine == m) & g.adet_esigi_saglandi, "kategori"]) for m in ms]
        ortak = sorted(set.intersection(*sets))
        for m in ms:
            fg = g[(g.makine == m) & g.kategori.isin(ortak)]
            fair.append(
                dict(
                    urun=u,
                    makine=m,
                    ortak_kategoriler="; ".join(ortak),
                    ortak_c_sayisi=len(ortak),
                    ortak_c_ortalama_skor=fg.istikrar_skoru.mean() if ortak else np.nan,
                    durum="Ortak C ile karşılaştırma"
                    if ortak and len(ms) > 1
                    else ("Tek makine; karşılaştırma yok" if len(ms) == 1 else "Ortak destekli C yok"),
                )
            )
        for c, cg in g.groupby("kategori"):
            cg = cg[cg.adet > 0].sort_values("makine")
            for (_, a), (_, b) in itertools.combinations(cg.iterrows(), 2):
                destek = bool(a.adet_esigi_saglandi and b.adet_esigi_saglandi)
                dm = b.medyan - a.medyan
                di = b.iqr - a.iqr
                dp = b.p90 - a.p90
                if destek:
                    yorum = (
                        f"{u}, {c}: {b.makine}, {a.makine} ile karşılaştırıldığında medyan {dm:+.2f}, "
                        f"IQR {di:+.2f}, P90 {dp:+.2f} değişiyor (B−A; n={int(b.adet)}/{int(a.adet)})."
                    )
                else:
                    yorum = f"{u}, {c}: {a.makine}–{b.makine} karşılaştırmasında adet eşiği sağlanmıyor."
                diffs.append(
                    dict(
                        urun=u,
                        kategori=c,
                        makine_A=a.makine,
                        makine_B=b.makine,
                        n_A=int(a.adet),
                        n_B=int(b.adet),
                        medyan_farki_B_A=dm,
                        iqr_farki_B_A=di,
                        p90_farki_B_A=dp,
                        skor_farki_B_A=b.istikrar_skoru - a.istikrar_skoru,
                        destekli_karsilastirma=destek,
                        yorum=yorum,
                    )
                )
    fair = pd.DataFrame(fair)
    fair["makine_sirasi"] = pd.Series(pd.NA, index=fair.index, dtype="Int64")
    for _, g in fair[fair.durum == "Ortak C ile karşılaştırma"].groupby("urun"):
        rank = 0
        anchor = None
        for idx, row in g.sort_values("ortak_c_ortalama_skor").iterrows():
            if anchor is None or row.ortak_c_ortalama_skor - anchor > tolerans:
                anchor = row.ortak_c_ortalama_skor
                rank += 1
            fair.loc[idx, "makine_sirasi"] = rank
    grup_cols = [f"grup_{i}" for i in range(len(veri["hedefler"]))]
    grup = _ozet_tablo(veri["uzun"], veri["kapsam"], grup_cols, veri["kategoriler"], katsayi)
    grup = _sirala(grup, grup_cols, minimum, tolerans)
    # Kimlikler ayrı kalır; bileşik etiket yalnız gösterim içindir.
    grup["grup_etiketi"] = grup[grup_cols].astype(str).agg(" | ".join, axis=1)
    grup["adet_esigi_saglandi"] = grup.adet >= minimum
    grup_karar = []
    for key, g in grup.groupby(grup_cols, sort=True, dropna=False):
        if not isinstance(key, tuple):
            key = (key,)
        ok = g[g.adet_esigi_saglandi].sort_values("istikrar_skoru")
        row = dict(
            zip(veri["hedefler"], key),
            grup_etiketi=g.iloc[0].grup_etiketi,
            SECILEN_KATEGORI="",
            SECILEN_SKOR=np.nan,
            EN_KOTU_KATEGORI="",
            EN_YUKSEK_SKOR=np.nan,
            IKINCI_ALTERNATIF="",
            BIRINCI_IKINCI_SKOR_FARKI=np.nan,
            MAX_MIN_SKOR_FARKI=np.nan,
            SECIM_DURUMU="Adet eşiği sağlanmıyor; seçim yok",
            SKOR_SIRALAMA_OZETI="",
        )
        for _, c in g.iterrows():
            for met in [
                "adet",
                "medyan",
                "iqr",
                "p90",
                "ortalama",
                "std",
                "mad",
                "taban_konumu",
                "ust_yayilma_cezasi",
                "istikrar_skoru",
            ]:
                row[f"{c.kategori}_{met}"] = c[met]
        if len(ok):
            first = ok.istikrar_skoru.min()
            last = ok.istikrar_skoru.max()
            row.update(
                SECILEN_KATEGORI="; ".join(ok.loc[abs(ok.istikrar_skoru - first) <= tolerans, "kategori"]),
                SECILEN_SKOR=first,
                EN_KOTU_KATEGORI="; ".join(ok.loc[abs(ok.istikrar_skoru - last) <= tolerans, "kategori"]),
                EN_YUKSEK_SKOR=last,
                SECIM_DURUMU="Adet eşiği sağlandı" if len(ok) > 1 else "Tek uygun aday; kıyas yok",
                SKOR_SIRALAMA_OZETI=" ≤ ".join(
                    f"{c.kategori}({c.istikrar_skoru:.3f})" for _, c in ok.iterrows()
                ),
            )
            if len(ok) > 1:
                row.update(
                    IKINCI_ALTERNATIF=ok.iloc[1].kategori,
                    BIRINCI_IKINCI_SKOR_FARKI=ok.iloc[1].istikrar_skoru - first,
                    MAX_MIN_SKOR_FARKI=last - first,
                )
        grup_karar.append(row)
    return dict(
        kategori_siralamasi=kategori_siralamalari(veri, ciftler, minimum, katsayi, tolerans),
        urun_makine_c_siralamasi=r,
        urun_karar_ozeti=pd.DataFrame(summary),
        ayni_c_makine_siralamasi=ayni_c,
        makine_en_iyi_c=pd.DataFrame(machine_best),
        ortak_c_makine_siralamasi=fair,
        makineler_arasi_farklar=pd.DataFrame(
            diffs,
            columns=[
                "urun",
                "kategori",
                "makine_A",
                "makine_B",
                "n_A",
                "n_B",
                "medyan_farki_B_A",
                "iqr_farki_B_A",
                "p90_farki_B_A",
                "skor_farki_B_A",
                "destekli_karsilastirma",
                "yorum",
            ],
        ),
        grup_analizi=grup,
        grup_karar_tablosu=pd.DataFrame(grup_karar),
        yorumlar=yorumlar,
    )
