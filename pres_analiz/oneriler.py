from datetime import date

import pandas as pd


def _olcum_gunu(ham):
    # Tarih bölümü kaynakta yazılan yerel takvim günüdür.
    ham = str(ham).strip().split("T", 1)[0].split(" ", 1)[0]
    try:
        if "." in ham:
            gun, ay, yil = ham.split(".")
            if len(yil) == 4:
                return date(int(yil), int(ay), int(gun))
        return date.fromisoformat(ham)
    except ValueError:
        return None


ASGARI_DENEME_GUNU = 2
ONERI_KURALI = (
    "En az iki kategori ölçüm eşiğini geçtiğinde medyan ve orta %50 genişliği (IQR) karşılaştırılır. "
    "Bir rakip iki ölçütte de en az aday kadar iyi ve birinde daha iyiyse aday elenir. "
    "Kalanlar arasından mevcut skorda tek başına önde olan kategori deneme adayıdır. "
    "Uygun kategorilerin birlikte ölçüldüğü en az iki günün en az üçte ikisinde adayın günlük "
    "medyanı tüm rakiplerinden düşükse kontrollü deneme önerilir. Tarih desteği sınırlıysa "
    "aday karşılaştırmalı ölçüm için gösterilir. Bu eşikler uygulama tercihidir."
)


def skor_adaylari(uygun):
    adaylar = []
    for aday in uygun.itertuples():
        daha_iyi = ((uygun.medyan <= aday.medyan) & (uygun.iqr <= aday.iqr)
                    & ((uygun.medyan < aday.medyan) | (uygun.iqr < aday.iqr)))
        if not daha_iyi.any():
            adaylar.append(aday.kategori)
    kalan = uygun[uygun.kategori.isin(adaylar)]
    return kalan[kalan.sira == kalan.sira.min()]


def kategori_onerileri(uzun, siralar):
    ciftler = siralar[siralar.duzey == "makine_urun"]
    gunluk = {}
    if "tarih" in uzun:
        veri = uzun.assign(gun=uzun.tarih.map(_olcum_gunu))
        for anahtar, grup in veri.groupby(["makine", "urun"]):
            gunluk[anahtar] = grup.pivot_table(index="gun", columns="kategori", values="deger", aggfunc="median")
    satirlar = []
    for (makine, urun), grup in ciftler.groupby(["makine", "urun"]):
        uygun = grup.dropna(subset=["sira"])
        ortak = gunluk.get((makine, urun), pd.DataFrame()).reindex(columns=uygun.kategori).dropna()
        satir = {"Makine": makine, "Ürün": urun, "Karar": "Seçimi ertele", "Önerilen kategori": "",
                 "Deneme adayı": "", "Uygun kategori": len(uygun), "Ortak gün": len(ortak) if len(uygun) >= 2 else 0,
                 "Üstün gün": None, "En küçük günlük fark": None}
        if len(uygun) < 2:
            gerekce = f"{len(uygun)} kategori ölçüm eşiğini geçti. Karşılaştırma için en az iki kategori gerekli."
        else:
            birinci = skor_adaylari(uygun)
            if len(birinci) > 1:
                gerekce = f"{', '.join(birinci.kategori)} aynı skor sırasında. Aynı koşullarda karşılaştırın."
            else:
                aday = birinci.iloc[0]
                kat = aday.kategori
                satir.update({"Karar": "Karşılaştırmalı ölç", "Deneme adayı": kat})
                gerekce = (f"{len(uygun)} uygun kategori içinde aday {kat}. Medyan {aday.medyan:.4g} "
                           f"(en düşük {uygun.medyan.min():.4g}), IQR {aday.iqr:.4g} "
                           f"(en dar {uygun.iqr.min():.4g}). ")
                if len(ortak):
                    fark = ortak.drop(columns=kat).min(axis=1) - ortak[kat]
                    galibiyet = int((fark > 0).sum())
                    satir["Üstün gün"] = galibiyet
                    satir["En küçük günlük fark"] = fark.min()
                    gerekce += f"{len(ortak)} ortak günün {galibiyet} tanesinde en düşük günlük medyan."
                    if len(ortak) >= ASGARI_DENEME_GUNU and 3 * galibiyet >= 2 * len(ortak):
                        satir.update({"Karar": "Kontrollü dene", "Önerilen kategori": kat})
                else:
                    gerekce += "Ortak gün yok. Adayı rakipleriyle aynı gün ölçün."
        satirlar.append(dict(satir, Gerekçe=gerekce))
    return pd.DataFrame(satirlar)
