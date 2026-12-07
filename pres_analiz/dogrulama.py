"""Aynı makine ve üründe geçmişten seçilen kategoriyi sonraki ölçümlerde sına."""

import pandas as pd

from .istatistik import _sirala, gelismis_istatistik_hesapla
from .oneriler import _olcum_gunu, skor_adaylari


def skor_dogrulamasi(uzun, minimum, katsayi, tolerans):
    sonuc = []
    veri = uzun.copy()
    veri["gun"] = veri.tarih.map(_olcum_gunu) if "tarih" in veri else None
    for (makine, urun), grup in veri.groupby(["makine", "urun"]):
        gunler = sorted(grup.gun.dropna().unique())
        temel = {"Makine": makine, "Ürün": urun, "Tarihli gün": len(gunler)}
        # En az iki eğitim ve iki sınama günü. Aynı gün iki bölüme dağıtılamaz.
        if len(gunler) < 4:
            sonuc.append(dict(temel, Durum="En az dört ayrı ölçüm günü gerekli"))
            continue
        kesim = gunler[min(2 * len(gunler) // 3, len(gunler) - 2)]
        egitim = grup[grup.gun.isin([g for g in gunler if g < kesim])]
        ozet = pd.DataFrame([
            dict(makine=makine, kategori=k, **gelismis_istatistik_hesapla(g.deger, katsayi))
            for k, g in egitim.groupby("kategori")
        ])
        uygun = _sirala(ozet, ["makine"], minimum, tolerans).dropna(subset=["sira"])
        temel["Sınama başlangıcı"] = kesim
        if len(uygun) < 2:
            sonuc.append(dict(temel, Durum="Geçmiş dönemde iki uygun kategori yok"))
            continue
        dengeli = uygun.medyan + 0.5 * uygun.iqr
        yontemler = {
            "Mevcut filtreli skor": skor_adaylari(uygun),
            "Medyan": uygun[uygun.medyan <= uygun.medyan.min() + tolerans],
            "Medyan + 0,5 IQR": uygun[dengeli <= dengeli.min() + tolerans],
        }
        test = grup[grup.gun.isin([g for g in gunler if g >= kesim]) & grup.kategori.isin(uygun.kategori)]
        gunluk = test.pivot_table(index="gun", columns="kategori", values="deger", aggfunc="median")
        ortak = gunluk.reindex(columns=uygun.kategori).dropna()
        test = test[test.gun.isin(ortak.index)]
        olcum = test.groupby("kategori").deger
        medyan = olcum.median()
        iqr = olcum.quantile(.75) - olcum.quantile(.25)
        for yontem, adaylar in yontemler.items():
            kayit = dict(temel, Yöntem=yontem, **{"Ortak sınama günü": len(ortak)})
            if len(adaylar) != 1:
                sonuc.append(dict(kayit, Durum="Geçmiş dönemde eşitlik"))
                continue
            kat = kayit["Geçmişten seçilen"] = adaylar.iloc[0].kategori
            if len(ortak) < 2 or olcum.size().min() < minimum:
                sonuc.append(dict(kayit, Durum="Ortak sınama günü veya ölçüm sayısı yetersiz"))
                continue
            fark = ortak.drop(columns=kat).min(axis=1) - ortak[kat]
            sonuc.append(dict(kayit, Durum="Sınandı", **{
                "Sınama ölçümü": int(olcum.size()[kat]),
                "Sınama medyanı": medyan[kat], "Sınama IQR": iqr[kat],
                "En düşük medyana fark": medyan[kat] - medyan.min(),
                "En dar IQR’ye fark": iqr[kat] - iqr.min(),
                "Tek başına üstün gün": int((fark > tolerans).sum()),
                "Birinciliği paylaştığı gün": int((fark.abs() <= tolerans).sum()),
            }))
    return pd.DataFrame(sonuc, columns=list(dict.fromkeys(
        ["Makine", "Ürün", "Durum", "Yöntem"] + [k for r in sonuc for k in r]
    )))
