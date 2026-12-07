import unittest

import pandas as pd

from pres_analiz.dogrulama import skor_dogrulamasi
from pres_analiz.istatistik import gelismis_istatistik_hesapla


class SkorDogrulamaTesti(unittest.TestCase):
    def test_sonraki_donemde_tersine_donen_oruntu(self):
        satirlar = []
        for gun in range(1, 7):
            for kat in ["A", "B"]:
                deger = 1 if (kat == "A") == (gun <= 4) else 10
                satirlar.extend([dict(makine="M", urun="U", kategori=kat,
                                      tarih=f"2026-01-0{gun}", deger=deger)] * 2)
        veri = pd.DataFrame(satirlar)
        def sina(df):
            return skor_dogrulamasi(df, minimum=3, katsayi=1, tolerans=1e-9)
        sonuc = sina(veri)
        self.assertEqual(set(sonuc["Geçmişten seçilen"]), {"A"})
        self.assertEqual(set(sonuc["En düşük medyana fark"]), {9})
        self.assertEqual(set(sonuc["Tek başına üstün gün"]), {0})
        eksik = veri[(veri.tarih != "2026-01-06") | (veri.kategori != "B")]
        self.assertFalse((sina(eksik).Durum == "Sınandı").any())
        self.assertFalse((sina(veri.drop(columns="tarih")).Durum == "Sınandı").any())

    def test_alt_kuyruk_skoru_dusurebilir(self):
        degisken = gelismis_istatistik_hesapla([6, 8, 10, 12, 14])
        sabit = gelismis_istatistik_hesapla([10] * 5)
        self.assertEqual(degisken["medyan"], sabit["medyan"])
        self.assertGreater(degisken["iqr"], sabit["iqr"])
        self.assertAlmostEqual(degisken["istikrar_skoru"], 9.54)
