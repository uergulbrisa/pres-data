import unittest

from pres_analiz.istatistik import gelismis_istatistik_hesapla


class SkorDogrulamaTesti(unittest.TestCase):
    def test_ayni_medyanda_dar_iqr_once_gelir(self):
        degisken = gelismis_istatistik_hesapla([6, 8, 10, 12, 14])
        sabit = gelismis_istatistik_hesapla([10] * 5)
        self.assertEqual(degisken["medyan"], sabit["medyan"])
        self.assertGreater(degisken["iqr"], sabit["iqr"])
        self.assertAlmostEqual(degisken["istikrar_skoru"], 12.0)
        self.assertEqual(sabit["istikrar_skoru"], 10.0)
