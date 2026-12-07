import unittest

import pandas as pd

from pres_analiz.oneriler import kategori_onerileri


class OneriTestleri(unittest.TestCase):
    def test_duzey_yayilim_ve_celiskili_bulgular(self):
        siralar = pd.DataFrame([
            dict(duzey="makine_urun", makine="M", urun="U", kategori=k, sira=i+1, medyan=i, iqr=1)
            for i, k in enumerate("ABCD")
        ])
        def karar(adaylar):
            return kategori_onerileri(adaylar).iloc[0]

        self.assertEqual(karar(siralar)["Önerilen kategori"], "A")
        self.assertEqual(karar(siralar.assign(iqr=[3, 1, 1, 1]))["Karar"], "Karşılaştırmalı ölç")
        self.assertEqual(karar(siralar.assign(sira=1, medyan=1))["Karar"], "Seçimi ertele")
        self.assertEqual(karar(siralar.iloc[:1])["Karar"], "Seçimi ertele")
        self.assertEqual(karar(siralar.assign(medyan=[3, 1, 2, 4], iqr=[3, 1, 2, 4]))["Deneme adayı"], "B")
