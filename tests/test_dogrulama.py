import unittest

from pres_analiz.istatistik import gelismis_istatistik_hesapla


class SkorDogrulamaTesti(unittest.TestCase):
    def test_alt_kuyruk_skoru_dusurebilir(self):
        degisken = gelismis_istatistik_hesapla([6, 8, 10, 12, 14])
        sabit = gelismis_istatistik_hesapla([10] * 5)
        self.assertEqual(degisken["medyan"], sabit["medyan"])
        self.assertGreater(degisken["iqr"], sabit["iqr"])
        self.assertAlmostEqual(degisken["istikrar_skoru"], 9.54)
