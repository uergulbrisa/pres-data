"""Aynı makine, ürün ve kategorinin iki kaynaktaki dağılım farkları."""


def kaynak_farklari(referans, guncel):
    anahtarlar = ["makine", "urun", "kategori"]
    olculer = ["medyan", "iqr", "p90", "istikrar_skoru"]
    kolonlar = anahtarlar + ["adet", "adet_esigi_saglandi"] + olculer
    tablo = referans[kolonlar].merge(
        guncel[kolonlar],
        on=anahtarlar,
        how="outer",
        validate="one_to_one",
        suffixes=("_referans", "_guncel"),
        indicator=True,
        sort=True,
    )
    tablo["kapsam"] = tablo.pop("_merge").map(
        {
            "left_only": "yalnız referansta",
            "right_only": "yalnız güncelde",
            "both": "ortak hücre",
        }
    )
    uygun = tablo.adet_esigi_saglandi_referans.eq(True) & tablo.adet_esigi_saglandi_guncel.eq(True)
    tablo["karsilastirilabilir"] = uygun
    for olcu in olculer:
        tablo[olcu + "_farki"] = (tablo[olcu + "_guncel"] - tablo[olcu + "_referans"]).where(uygun)
    return tablo
