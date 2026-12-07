import pandas as pd


ONERI_KURALI = (
    "En az iki kategori ölçüm eşiğini geçtiğinde medyan ve orta %50 genişliği (IQR) karşılaştırılır. "
    "Bir rakip iki ölçütte de en az aday kadar iyi ve birinde daha iyiyse aday elenir. "
    "Kalanlar arasından mevcut skorda tek başına önde olan kategori deneme adayıdır. "
    "Aday her rakibe karşı medyan ve IQR bakımından en az onun kadar iyi, en az bir ölçütte "
    "daha iyiyse kontrollü deneme önerilir. Diğer durumlarda aday karşılaştırmalı ölçüm için gösterilir."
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


def kategori_onerileri(siralar):
    ciftler = siralar[siralar.duzey == "makine_urun"]
    satirlar = []
    for (makine, urun), grup in ciftler.groupby(["makine", "urun"]):
        uygun = grup.dropna(subset=["sira"])
        satir = {"Makine": makine, "Ürün": urun, "Karar": "Seçimi ertele", "Önerilen kategori": "",
                 "Deneme adayı": "", "Uygun kategori": len(uygun)}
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
                rakipler = uygun[uygun.kategori != kat]
                ustun = ((aday.medyan <= rakipler.medyan) & (aday.iqr <= rakipler.iqr)
                         & ((aday.medyan < rakipler.medyan) | (aday.iqr < rakipler.iqr)))
                if ustun.all():
                    satir.update({"Karar": "Kontrollü dene", "Önerilen kategori": kat})
                    gerekce += "Her rakibe karşı iki ölçütten en az birinde üstün."
                else:
                    gerekce += "Düzey ve yayılım açısından diğer adaylarla karşılaştırın."
        satirlar.append(dict(satir, Gerekçe=gerekce))
    return pd.DataFrame(satirlar)
