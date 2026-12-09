import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pres_analiz.hafiza import kaydet, panel_kaydi, panel_listesi
from pres_analiz.web import analiz, arsiv_paneli


class KaliciPanelTesti(unittest.TestCase):
    def test_arsiv_ve_eski_kayit_yeniden_acilir(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "hafiza.sqlite3"
            sutunlar = dict(makine="m", urun="u", kategori="k", olcum="x")
            icerik = b"m,u,k,x\nM,U,A,1\nM,U,A,2\nM,U,A,1\nM,U,B,4\nM,U,B,4\nM,U,B,5\n"
            with tempfile.TemporaryDirectory() as calisma:
                kaynak = Path(calisma) / "ilk.csv"
                kaynak.write_bytes(icerik)
                hedef = Path(calisma) / "sonuc"
                sonuc = analiz(kaynak, hedef, ",", sutunlar, db, "bir")
                kimlik = sonuc["hafiza_id"]
                self.assertTrue(sonuc["oneriler"] and sonuc["siralar"] and sonuc["grafikler"])
                yollar = sonuc["dosyalar"] + ["grafikler/" + ad for ad in sonuc["grafikler"]]
                beklenen = {ad: (hedef / ad).read_bytes() for ad in yollar}
            eski = kaydet(db, "iki", "eski.csv", icerik, ",", sutunlar, [])
            eski_panel = arsiv_paneli(db, "iki", eski)
            self.assertEqual(eski_panel["siralar"], sonuc["siralar"])
            with patch("pres_analiz.web.analizi_calistir", side_effect=AssertionError("Tekrar analiz")):
                self.assertEqual(arsiv_paneli(db, "bir", kimlik), sonuc)
                self.assertEqual(arsiv_paneli(db, "iki", eski), eski_panel)
                kopya = Path(tmp) / "kopya.csv"
                kopya.write_bytes(icerik)
                self.assertEqual(analiz(kopya, Path(tmp), ",", sutunlar, db, "bir"), sonuc)
            for ad, veri in beklenen.items():
                self.assertEqual(panel_kaydi(db, "bir", kimlik, ad), veri)
                with self.assertRaises(KeyError):
                    panel_kaydi(db, "iki", kimlik, ad)
            self.assertEqual(len(panel_listesi(db, "bir")), 1)
            with self.assertRaises(KeyError):
                arsiv_paneli(db, "iki", kimlik)

    def test_eksik_cikti_yarim_kayit_birakmaz(self):
        with tempfile.TemporaryDirectory() as tmp:
            hedef = Path(tmp)
            db = hedef / "hafiza.sqlite3"
            with self.assertRaises(FileNotFoundError):
                kaydet(db, "bir", "ilk.csv", b"x", ",", {}, [],
                       dict(grafikler=["eksik.png"], dosyalar=[]), hedef)
            self.assertEqual(panel_listesi(db, "bir"), [])
