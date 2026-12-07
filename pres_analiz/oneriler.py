import pandas as pd


ONERI_KURALI = (
    "Aynı makine ve üründe yeterli ölçümü olan kategoriler karşılaştırılır. "
    "Düşük medyan ve düşük IQR tercih edilir. Bir kategori, rakibinden daha düşük medyana ve aynı ya da daha düşük "
    "IQR değerine sahipse o rakibi geride bırakır. Medyanlar eşitse düşük IQR tercih edilir. "
    "Kalan kategoriler arasında skor sırası en iyi olan kategori deneme adayıdır. "
    "Aday bu karşılaştırmada tüm rakiplerini geride bırakırsa ‘Kontrollü dene’ önerilir."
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
                medyan = f"{aday.medyan:.6g}".replace(".", ",")
                iqr = f"{aday.iqr:.6g}".replace(".", ",")
                gerekce = f"{kat} için medyan {medyan}, IQR {iqr}. "
                rakipler = uygun[uygun.kategori != kat]
                ustun = ((aday.medyan <= rakipler.medyan) & (aday.iqr <= rakipler.iqr)
                         & ((aday.medyan < rakipler.medyan) | (aday.iqr < rakipler.iqr)))
                if ustun.all():
                    satir.update({"Karar": "Kontrollü dene", "Önerilen kategori": kat})
                    for kosul, aciklama in [
                        ((rakipler.medyan > aday.medyan) & (rakipler.iqr > aday.iqr),
                         "ile karşılaştırıldığında hem medyanı hem de IQR değeri daha düşük"),
                        (rakipler.iqr == aday.iqr, "ile IQR değeri aynı, medyanı daha düşük"),
                        (rakipler.medyan == aday.medyan, "ile medyanı aynı, IQR değeri daha düşük"),
                    ]:
                        isimler = ", ".join(rakipler.loc[kosul, "kategori"])
                        if isimler:
                            gerekce += f"{isimler} {aciklama}. "
                    gerekce = gerekce.rstrip()
                else:
                    for kosul, aciklama in [
                        (rakipler.medyan < aday.medyan, "daha düşük medyana sahip"),
                        (rakipler.iqr < aday.iqr, "daha düşük IQR değerine sahip"),
                        ((rakipler.medyan == aday.medyan) & (rakipler.iqr == aday.iqr),
                         "aynı medyan ve IQR değerlerine sahip"),
                    ]:
                        isimler = ", ".join(rakipler.loc[kosul, "kategori"])
                        if isimler:
                            gerekce += f"{isimler} {aciklama}. "
                    gerekce += "Bu kategorileri aynı koşullarda ölçün."
        satirlar.append(dict(satir, Gerekçe=gerekce))
    return pd.DataFrame(satirlar)
