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


ASGARI_ORTAK_GUN = 5
ONERI_KURALI = (
    f"Kontrollü deneme için dört kategori aynı makine ve üründe karşılaştırılır. Tek skor liderinin "
    "tüm ölçümlerde medyanı en düşük ve orta %50 genişliği (IQR) en dar olmalıdır. "
    f"Dört kategorinin ölçüldüğü en az {ASGARI_ORTAK_GUN} gün aranır. Liderin günlük medyanı bu günlerin "
    "her birinde bütün rakiplerinden düşük olmalıdır. Beş gün bir uygulama eşiğidir. "
    "Parti ve vardiya etkileri sürebilir. Kalıcı seçimden önce benzer koşullarda tekrar doğrulayın."
)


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
        liderler = uygun[uygun.sira == 1]
        ortak = gunluk.get((makine, urun), pd.DataFrame()).reindex(columns=grup.kategori).dropna()
        satir = {"Makine": makine, "Ürün": urun, "Karar": "Seçimi ertele", "Önerilen kategori": "",
                 "Uygun kategori": len(uygun), "Ortak gün": len(ortak), "Üstün gün": None,
                 "En küçük günlük fark": None}
        if len(uygun) != 4:
            gerekce = f"Dört kategoriden {len(uygun)} tanesi ölçüm eşiğini geçti."
        elif len(liderler) != 1:
            gerekce = "Skor birinciliği paylaşılıyor."
        else:
            lider = liderler.iloc[0]
            kat = lider.kategori
            if lider.medyan > uygun.medyan.min() or lider.iqr > uygun.iqr.min():
                gerekce = f"{kat} skor lideri. En düşük medyan ve en dar yayılım birlikte sağlanmadı."
            elif len(ortak) < ASGARI_ORTAK_GUN:
                gerekce = f"{kat} düşük ve az değişken. Dört kategoride {len(ortak)} ortak gün var."
            else:
                fark = ortak.drop(columns=kat).min(axis=1) - ortak[kat]
                galibiyet = int((fark > 0).sum())
                satir["Üstün gün"] = galibiyet
                satir["En küçük günlük fark"] = fark.min()
                gerekce = f"{kat}, {len(ortak)} ortak günün {galibiyet} tanesinde en düşük günlük medyana sahip."
                if galibiyet == len(ortak):
                    satir.update({"Karar": "Kontrollü dene", "Önerilen kategori": kat})
                    gerekce += f" En yakın rakiple en küçük günlük fark {fark.min():.4g} ölçüm birimi."
        satirlar.append(dict(satir, Gerekçe=gerekce))
    return pd.DataFrame(satirlar)
