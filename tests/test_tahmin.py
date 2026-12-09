import unittest

from pres_analiz.tahmin import kategori_tahmini


def grup(i, a, b):
    return dict(imza=str(i), hucreler=[
        dict(kategori=k, medyan=v, iqr=0, sira=1 if v == min(a, b) else 2)
        for k, v in zip("AB", (a, b))])


class TahminTesti(unittest.TestCase):
    def test_secilen_dosya_egitime_girmez_ve_duzey_kaymasi(self):
        gecmis = [grup(i, 100*i, 100*i+3) for i in range(5)]
        for i, t in enumerate(kategori_tahmini(gecmis, grup(6, 8, 4))):
            self.assertEqual(t["aday"], ["AB"[i]])
            self.assertEqual(t["gozlenen"], ["BA"[i]])
            self.assertEqual((t["sinanan"], t["model_farki"], t["siklik_farki"]), (5, 0, 0))

    def test_egitim_disinda_kalan_dosyanin_hatasi(self):
        gecmis = [grup(i, 2, 5) for i in range(4)] + [grup(4, 20, 5)]
        for t in kategori_tahmini(gecmis, grup(5, 2, 3)):
            self.assertEqual(t["model_farki"], 3)
            self.assertEqual(t["siklik_farki"], 3)

    def test_az_dosya_ve_esitlik(self):
        gecmis = [grup(i, i, i) for i in range(4)]
        self.assertEqual(kategori_tahmini(gecmis[:2], gecmis[3]), [])
        for t in kategori_tahmini(gecmis[:3], gecmis[3]):
            self.assertEqual(t["aday"], ["A", "B"])
            self.assertIsNone(t["model_farki"])
