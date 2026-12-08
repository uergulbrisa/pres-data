import tempfile
import unittest
from pathlib import Path

from pres_analiz.hafiza import arsiv, kaydet


class HafizaTestleri(unittest.TestCase):
    def test_arsiv_ve_gecmisten_sinama(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "hafiza.sqlite3"
            def ekle(ad, imza, karar="A", kategoriler="AB"):
                grup = dict(makine="001", urun="007", kategori=karar, imza=imza,
                            hucreler=[dict(kategori=k, sira=i+1, medyan=i+1, iqr=2-i)
                                      for i,k in enumerate(kategoriler)])
                return kaydet(db, "kullanici", ad, ad.encode(), ",", {}, [grup])
            def oku(i):
                return arsiv(db, "kullanici", i)["gruplar"][0]
            ilk = ekle("ilk","1")
            self.assertEqual(ilk, ekle("ilk","1"))
            ekle("kopya","1")
            ekle("farkli kapsam","3",kategoriler="AC")
            ikinci = ekle("ikinci","2")
            self.assertEqual(oku(ikinci)["gecmis"], 1)
            degisen = ekle("degisen","4","B")
            satir = oku(degisen)
            self.assertEqual((satir["tahmin"],satir["oylar"]), ("A", {"A":2}))
            self.assertEqual((satir["medyan_farki"],satir["iqr_farki"]), (-1,1))
            self.assertIn("değişti",satir["yorum"])
            ekle("kararsiz","5","")
            self.assertEqual(oku(ekle("son","6"))["tahmin"], "")
            self.assertEqual(oku(ilk)["gecmis"],0)
            self.assertEqual(arsiv(db,"diger")["dosyalar"],[])
