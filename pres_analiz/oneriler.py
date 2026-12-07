import pandas as pd


ONERI_KURALI = (
    "Aynı makine ve üründe yeterli ölçümü olan kategoriler karşılaştırılır. "
    "Medyan tipik ölçümü, IQR ise ortadaki %50’lik ölçüm grubunun genişliğini gösterir. "
    "Her ikisinin de düşük olması tercih edilir. Başka bir kategori aynı veya daha düşük medyanı "
    "daha dar yayılımla sunuyorsa ya da aynı yayılımda daha düşük medyan veriyorsa önce o kategori tercih edilir. "
    "Kalanlar arasında skor sırası en iyi olan aday seçilir. "
    "‘Kontrollü dene’ için aday her rakiple ayrı karşılaştırılır. "
    "Aday daha düşük tipik ölçüm veriyorsa yayılımı rakibinden geniş olmamalıdır. "
    "Tipik ölçümleri eşitse adayın yayılımı daha dar olmalıdır. "
    "‘Karşılaştırmalı ölç’ gerekçesinde ayrıca ölçülmesi gereken kategoriler belirtilir."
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
                gerekce = f"{kat} için medyan {medyan}, yayılım (IQR) {iqr}. "
                rakipler = uygun[uygun.kategori != kat]
                ustun = ((aday.medyan <= rakipler.medyan) & (aday.iqr <= rakipler.iqr)
                         & ((aday.medyan < rakipler.medyan) | (aday.iqr < rakipler.iqr)))
                if ustun.all():
                    satir.update({"Karar": "Kontrollü dene", "Önerilen kategori": kat})
                    for kosul, aciklama in [
                        ((rakipler.medyan > aday.medyan) & (rakipler.iqr > aday.iqr),
                         "ile karşılaştırıldığında hem tipik ölçümü daha düşük hem de yayılımı daha dar"),
                        (rakipler.iqr == aday.iqr, "ile yayılımı aynı, tipik ölçümü daha düşük"),
                        (rakipler.medyan == aday.medyan, "ile tipik ölçümü aynı, yayılımı daha dar"),
                    ]:
                        isimler = ", ".join(rakipler.loc[kosul, "kategori"])
                        if isimler:
                            gerekce += f"{isimler} {aciklama}. "
                    gerekce = gerekce.rstrip()
                else:
                    for kosul, aciklama in [
                        (rakipler.medyan < aday.medyan, "daha düşük tipik ölçüm veriyor"),
                        (rakipler.iqr < aday.iqr, "daha dar yayılım gösteriyor"),
                        ((rakipler.medyan == aday.medyan) & (rakipler.iqr == aday.iqr),
                         "aynı medyan ve yayılıma sahip"),
                    ]:
                        isimler = ", ".join(rakipler.loc[kosul, "kategori"])
                        if isimler:
                            gerekce += f"{isimler} {aciklama}. "
                    gerekce += "Bu kategorileri aynı koşullarda ölçün."
        satirlar.append(dict(satir, Gerekçe=gerekce))
    return pd.DataFrame(satirlar)
