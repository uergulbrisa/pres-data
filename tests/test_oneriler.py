import unittest

import pandas as pd

from pres_analiz.oneriler import kategori_onerileri


class OneriTestleri(unittest.TestCase):
    def test_ortak_gunler_tekrarlar_ve_celiskili_bulgular(self):
        siralar = pd.DataFrame([
            dict(duzey="makine_urun", makine="M", urun="U", kategori=k, sira=i+1, medyan=i, iqr=1)
            for i, k in enumerate("ABCD")
        ])
        uzun = pd.DataFrame([
            dict(makine="M", urun="U", kategori=k, tarih=f"2026-01-0{gun}", deger=i)
            for gun in range(1, 6) for i, k in enumerate("ABCD")
        ])

        def karar(veri, adaylar=siralar):
            return kategori_onerileri(veri, adaylar).iloc[0]

        self.assertEqual(karar(uzun)["Önerilen kategori"], "A")
        self.assertEqual(karar(uzun)["En küçük günlük fark"], 1)
        self.assertEqual(karar(uzun.assign(tarih="2026-01-01"))["Ortak gün"], 1)
        self.assertEqual(karar(uzun.drop(columns="tarih"))["Önerilen kategori"], "")
        self.assertEqual(karar(uzun, siralar.iloc[:3])["Önerilen kategori"], "")
        self.assertEqual(karar(uzun, siralar.assign(sira=1))["Önerilen kategori"], "")
        self.assertEqual(karar(uzun, siralar.assign(iqr=[3, 1, 1, 1]))["Önerilen kategori"], "")
        uzun.loc[0, "deger"] = 2
        self.assertEqual(karar(uzun)["Üstün gün"], 4)
        self.assertEqual(karar(uzun)["Önerilen kategori"], "")
