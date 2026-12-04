import csv
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from pres_analiz import analizi_calistir
from pres_analiz.karsilastir import kaynak_farklari


class KaynakTestleri(unittest.TestCase):
    def test_saha_ve_liste_ayni_sonuclari_verir(self):
        with tempfile.TemporaryDirectory() as tmp:
            klasor = Path(tmp)
            saha = klasor / "saha.csv"
            liste = klasor / "liste.csv"
            saha.write_text(
                "MAKINE_KODU,URUN_KODU,C,D\n" + "01,02,C1,12\n" * 3 + "01,02,C2,4\n" * 3 + "03,02,C1,18\n",
                encoding="utf-8",
            )
            with liste.open("w", newline="") as f:
                csv.writer(f).writerows(
                    [
                        ["makine", "urun", *["tum_degerler_C" + str(i) for i in range(1, 5)]],
                        ["01", "02", "[12,12,12]", "[4,4,4]", "", ""],
                        ["03", "02", "[18]", "", "", ""],
                    ]
                )

            def analiz(csv_yolu):
                return analizi_calistir(csv_yolu, klasor, grafik=False, excel=False)["tablolar"]

            ilk = analiz(liste)
            son = analiz(saha)
            pd.testing.assert_frame_equal(ilk["kategori_siralamasi"], son["kategori_siralamasi"])
            genel = son["kategori_siralamasi"].query("duzey == 'genel'").set_index("kategori")
            self.assertEqual(genel.loc["C2", "sira"], 1)
            self.assertEqual(genel.loc["C1", "adet"], 4)
            self.assertTrue(pd.isna(genel.loc["C4", "sira"]))
            saha.write_text(saha.read_text().replace("C2,4", "C2,2").replace("03,02", "04,02"))
            fark = kaynak_farklari(ilk["urun_makine_c_siralamasi"], analiz(saha)["urun_makine_c_siralamasi"])
            self.assertAlmostEqual(
                fark.query("kategori == 'C2' and makine == '01'").iloc[0].istikrar_skoru_farki, -2
            )
            self.assertTrue(fark.loc[~fark.karsilastirilabilir, "istikrar_skoru_farki"].isna().all())
            self.assertEqual(set(fark.kapsam), {"ortak hücre", "yalnız referansta", "yalnız güncelde"})
