"""best.py analiz akışı için veri bütünlüğü ve sıralama regresyonları."""

import ast
import csv
import math
import os
import statistics
import sys
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import best
import pandas as pd

NS = vars(best)


def write_csv(path, rows, categories=("C1", "C2", "C3"), headers=None):
    keys = headers or ["MAKINE_KODU", "URUN_KODU"] + [f"tum_degerler_{c}" for c in categories]
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(keys)
        w.writerows(rows)


class BestTests(unittest.TestCase):
    def setUp(self):
        base = ROOT / ".verification"
        base.mkdir(exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=base)
        self.p = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_parser_preserves_numbers_order_duplicates(self):
        x = [0, 1, -2, 12.5, 3.14, -12.5, 0.001, 2000, 0, 1]
        a = NS["listeyi_ayristir"]("[0, 1, -2, 12.5, 3.14, -12.5, 1e-3, 2e3, 0, 1]")
        self.assertEqual(a["degerler"], x)
        self.assertEqual(a["konumlar"], list(range(1, 11)))
        for text, expected in [
            ("[4, 8, 12]", [4, 8, 12]),
            ("[1,2,3]", [1, 2, 3]),
            ("[0, 5, 9]", [0, 5, 9]),
            ("10; 20; -3.5", [10, 20, -3.5]),
            ("[1 2 3]", [1, 2, 3]),
            ("12.5", [12.5]),
        ]:
            with self.subTest(text=text):
                self.assertEqual(NS["stringi_listeye_cevir"](text), expected)

    def test_missing_positions_are_accounted(self):
        a = NS["listeyi_ayristir"]("[0, NaN, None, null, 12.5]")
        self.assertEqual(a["degerler"], [0, 12.5])
        self.assertEqual(a["konumlar"], [1, 5])
        self.assertEqual(a["eksik_eleman_adedi"], 3)
        self.assertEqual(a["giris_adedi"], 5)
        self.assertEqual(NS["listeyi_ayristir"]("")["durum"], "eksik_hucre")
        self.assertEqual(NS["listeyi_ayristir"]("[]")["durum"], "bos_liste")
        self.assertEqual(NS["listeyi_ayristir"]("[None]")["durum"], "tamami_eksik")

    def test_malformed_values_fail_instead_of_disappearing(self):
        for text in [
            "[1,foo,3]",
            "[1,,2]",
            "[1,2",
            "[True]",
            "[1,inf]",
            "[12x5]",
            "[0x10]",
            "[9007199254740993]",
            "9007199254740993; 2",
            "[1e-9999]",
            "[1e9999]",
            "[1;;2]",
            "{}",
            "--1",
            "[1,2] # açıklama",
        ]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                NS["listeyi_ayristir"](text)

    def test_stats_match_independent_quantiles_and_score(self):
        x = [0, 1, 2, 3, 4]
        s = NS["gelismis_istatistik_hesapla"](x)
        self.assertAlmostEqual(s["istikrar_skoru"], 1.77)
        self.assertAlmostEqual(s["medyan"], statistics.median(x))
        self.assertAlmostEqual(s["std"], statistics.stdev(x))
        self.assertTrue(math.isnan(NS["gelismis_istatistik_hesapla"]([1])["std"]))
        with self.assertRaises(ValueError):
            NS["gelismis_istatistik_hesapla"]([1, float("inf")])

    def fixture(self):
        f = self.p / "fixture.csv"
        write_csv(
            f,
            [
                ["001", "U01", "[20,20,20]", "[10,10,10]", "[0]"],
                ["002", "U01", "[30,30,30]", "[9,9,9]", "[]"],
            ],
        )
        v = NS["veriyi_hazirla"](f, self.p)
        return v, NS["karsilastirmalari_hazirla"](v)

    def test_condition_rank_and_fixed_category_rank(self):
        v, t = self.fixture()
        self.assertEqual(set(v["uzun"].makine), {"001", "002"})
        summary = t["urun_karar_ozeti"].iloc[0]
        self.assertEqual(summary.en_iyi_aday, "002 / C2")
        self.assertEqual(summary.en_kotu_aday, "002 / C1")
        self.assertEqual(
            t["ayni_c_makine_siralamasi"]
            .query("kategori=='C2'")
            .sort_values("ayni_c_makine_sirasi")
            .iloc[0]
            .makine,
            "002",
        )
        # Optimize edilmiş C seçimi ile aynı C karışımı altında makine sırası farklı olabilir.
        self.assertEqual(t["ortak_c_makine_siralamasi"].sort_values("makine_sirasi").iloc[0].makine, "001")
        low = t["urun_makine_c_siralamasi"].query("makine=='001' and kategori=='C3'").iloc[0]
        self.assertTrue(pd.isna(low.sira))
        self.assertEqual(low.adet, 1)

    def test_ties_are_kept_and_no_forced_low_sample_winner(self):
        f = self.p / "ties.csv"
        write_csv(f, [["M1", "P", "[10,10,10]", "[10,10,10]", "[0]"]])
        v = NS["veriyi_hazirla"](f, self.p)
        t = NS["karsilastirmalari_hazirla"](v)
        self.assertEqual(t["urun_karar_ozeti"].iloc[0].en_iyi_aday, "M1 / C1; M1 / C2")
        self.assertTrue((t["urun_makine_c_siralamasi"].query("adet>=3").sira == 1).all())
        f = self.p / "low.csv"
        write_csv(f, [["M1", "P", "[10]", "[11]", "[]"]])
        t = NS["karsilastirmalari_hazirla"](NS["veriyi_hazirla"](f, self.p))
        self.assertEqual(t["urun_karar_ozeti"].iloc[0].en_iyi_aday, "")

    def test_zero_data_and_no_common_supported_categories(self):
        f = self.p / "empty.csv"
        write_csv(f, [["M1", "P", "[]", "", "[None]"]])
        v = NS["veriyi_hazirla"](f, self.p)
        t = NS["karsilastirmalari_hazirla"](v)
        self.assertEqual(len(v["uzun"]), 0)
        self.assertEqual(len(t["urun_makine_c_siralamasi"]), 3)
        f = self.p / "no_common.csv"
        write_csv(f, [["M1", "P", "[1,1,1]", "[]", "[]"], ["M2", "P", "[]", "[2,2,2]", "[]"]])
        t = NS["karsilastirmalari_hazirla"](NS["veriyi_hazirla"](f, self.p))
        self.assertTrue(t["ortak_c_makine_siralamasi"].makine_sirasi.isna().all())

    def test_schema_and_malformed_input_do_not_produce_rankings(self):
        f = self.p / "bad.csv"
        write_csv(f, [["M1", "P", "[1,error,3]", "[]", "[]"]])
        with self.assertRaises(ValueError):
            NS["analizi_calistir"](f, self.p / "runs", grafik=False, excel=False)
        out = self.p / "runs"
        self.assertTrue((out / "okuma_hatalari.csv").is_file())
        self.assertFalse((out / "urun_makine_c_siralamasi.csv").exists())
        self.assertFalse((out / "calisma_kaydi.json").exists())

    def test_alternate_schema_duplicate_keys_and_source_positions(self):
        f = self.p / "alt.csv"
        write_csv(f, [["A", "B", "[0,NaN,2.5]"], ["A", "B", "[1,1]"]], headers=["a", "b", "C9_tum_degerler"])
        v = NS["veriyi_hazirla"](f, self.p, hedef_sutun="b")
        self.assertEqual(v["uzun"].deger.tolist(), [0, 2.5, 1, 1])
        self.assertEqual(v["uzun"].liste_konumu.tolist(), [1, 3, 1, 2])
        t = NS["karsilastirmalari_hazirla"](v)
        self.assertEqual(t["urun_makine_c_siralamasi"].iloc[0].adet, 4)
        self.assertEqual(len(t["grup_karar_tablosu"]), 1)

    def test_real_snapshot_reconciles_every_measurement(self):
        f = ROOT / "deneyler/001_dagilim_atlasi/kaynak.csv"
        v = NS["veriyi_hazirla"](f, self.p)
        expected = []
        with f.open(encoding="utf-8-sig") as source:
            kaynak = list(csv.DictReader(source))
        for i, r in enumerate(kaynak, 2):
            for c in ["C1", "C2", "C3", "C4"]:
                vals = ast.literal_eval(r["tum_degerler_" + c]) if r["tum_degerler_" + c] else []
                expected.extend((i, c, j, float(a)) for j, a in enumerate(vals, 1))
        actual = list(
            v["uzun"][["kaynak_kayit_no", "kategori", "liste_konumu", "deger"]].itertuples(
                index=False, name=None
            )
        )
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 1456)
        self.assertEqual(int((v["uzun"].deger == 0).sum()), 2)
        self.assertEqual(int((v["kalite"].adet_durumu == "uyusmazlik").sum()), 1)
        t = NS["karsilastirmalari_hazirla"](v)
        c = (
            t["makineler_arasi_farklar"]
            .query("urun=='U10' and kategori=='C2' and makine_A=='M04' and makine_B=='M08'")
            .iloc[0]
        )
        self.assertEqual(c.medyan_farki_B_A, -2.5)
        self.assertEqual(c.iqr_farki_B_A, -2.75)

    def test_end_to_end_small_case_generates_consistent_graphs(self):
        f = self.p / "small.csv"
        write_csv(f, [["M1", "P", "[0,10,20]", "[5,5,5]", "[]"], ["M2", "P", "[20,30,40]", "[4,4,4]", "[1]"]])
        a = NS["analizi_calistir"](f, self.p / "runs", grafik=True, detay=True, excel=False)
        out = self.p / "runs"
        self.assertEqual(len(list((out / "grafikler").glob("*.png"))), 9)
        b = NS["analizi_calistir"](f, out, grafik=False, excel=False, referans_csv=f)
        self.assertEqual(a["cikti_klasoru"], out)
        self.assertEqual(b["cikti_klasoru"], out)
        self.assertEqual(a["kayit"]["sayisal_olcum"], 13)
        self.assertTrue((out / "Rapor.md").is_file())
        self.assertIn("kaynak_farklari", b["tablolar"])
        self.assertEqual([p.name for p in out.glob("*.csv")], ["kategori_onerileri.csv"])
        self.assertFalse(any(p.is_dir() for p in out.iterdir()))
        self.assertFalse((out / "kaynak.csv").exists())
        self.assertFalse((out / "calisma_kaydi.json").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
