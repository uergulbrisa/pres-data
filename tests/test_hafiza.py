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

    def test_proje_hafizasi_eski_arsivi_bir_kez_kopyalar(self):
        import sqlite3
        from contextlib import closing
        from pres_analiz.hafiza import proje_hafizasi

        with tempfile.TemporaryDirectory() as tmp:
            eski = Path(tmp) / "eski.sqlite3"
            hedef = Path(tmp) / "hafiza.sqlite3"
            self.assertEqual(proje_hafizasi(hedef, eski), hedef)
            self.assertFalse(hedef.exists())
            with closing(sqlite3.connect(eski)) as kaynak:
                kaynak.execute("CREATE TABLE deneme (id INTEGER)")
                kaynak.execute("INSERT INTO deneme VALUES (1)")
                kaynak.commit()
            proje_hafizasi(hedef, eski)
            with closing(sqlite3.connect(hedef)) as db:
                self.assertEqual(db.execute("SELECT id FROM deneme").fetchall(), [(1,)])
                db.execute("INSERT INTO deneme VALUES (2)")
                db.commit()
            proje_hafizasi(hedef, eski)
            with closing(sqlite3.connect(hedef)) as db:
                self.assertEqual(db.execute("SELECT id FROM deneme").fetchall(), [(1,), (2,)])

    def test_arsiv_siralari_esitlikler_ve_kapsam(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "hafiza.sqlite3"
            def ekle(ad, imza, ranks):
                grup = dict(makine="M", urun="U", kategori="", imza=imza, hucreler=[
                    dict(kategori=k, sira=r, medyan=2, iqr=1) for k,r in zip("ABC", ranks)])
                return kaydet(db, "u", ad, ad.encode(), ",", {}, [grup])
            ilk = ekle("ilk", "1", [1, 2, 2])
            ekle("kopya", "1", [1, 2, 2])
            ekle("ikinci", "2", [1, 1, 2])
            ekle("ucuncu", "3", [1, 1, 1])
            ekle("iki kategori", "4", [2, 1, None])
            ekle("yetersiz", "5", [1, None, None])
            sonuc = arsiv(db, "u", ilk)
            self.assertEqual(sonuc["gruplar"][0]["gecmis"], 0)
            self.assertEqual(sonuc["yetersiz"], 1)
            iki, uc = sonuc["tutarlilik"]
            self.assertEqual(iki["dosya"], 1)
            self.assertEqual((uc["dosya"], uc["tekrar"], uc["tam_esit"]), (3, 1, 1))
            self.assertEqual(uc["kategoriler"]["A"], {"ilk":1, "ilk_ortak":1})
            self.assertEqual(uc["kategoriler"]["C"], {"son_ortak":1, "son":1})

    def test_eski_csv_yeni_skorla_bir_kez_sayilir(self):
        import sqlite3
        from contextlib import closing

        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "hafiza.sqlite3"
            veri = ("m,u,k,x\n" + "".join(f"M,U,A,{x}\n" for x in [6, 8, 10, 12, 14])
                    + "M,U,B,10\n" * 5).encode()
            sutunlar = dict(makine="m", urun="u", kategori="k", olcum="x")
            ilk = kaydet(db, "u", "eski.csv", veri, ",", sutunlar, [])
            with closing(sqlite3.connect(db)) as conn, conn:
                conn.execute("UPDATE analiz SET yontem=1")
            sonuc = arsiv(db, "u", ilk)
            sayim = sonuc["tutarlilik"][0]["kategoriler"]
            self.assertEqual(sayim["B"]["ilk"], 1)
            self.assertEqual(sayim["A"]["son"], 1)
            self.assertEqual(sonuc["gruplar"][0]["kategori"], "B")
            self.assertEqual(kaydet(db, "u", "kopya.csv", veri, ",", sutunlar, []), ilk)

    def test_agirlik_degistiginde_ilk_ve_son_ayri_sinanir(self):
        from pres_analiz.hafiza import _siralama_say

        hucreler = [dict(kategori=k, medyan=m, iqr=q, sira=r)
                    for k, m, q, r in [("A", 0, 3, 1), ("B", 2, 0, 2), ("C", 8, 0, 3)]]
        ozetler = {}
        _siralama_say(ozetler, dict(hucreler=hucreler, makine="M", urun="U", imza="a", kategori=""), "a")
        sayim = next(iter(ozetler.values()))["kategoriler"]
        self.assertEqual(sayim["A"], {"ilk": 1})
        self.assertEqual(sayim["C"], {"son": 1, "son_korunan": 1})

    def test_proje_arsivi_tarayici_degisiminde_kayitlari_bulur(self):
        from pres_analiz.hafiza import proje_hafizasi

        with tempfile.TemporaryDirectory() as tmp:
            kok = Path(tmp)
            db = kok / "hafiza.sqlite"
            ilk = kaydet(db, "eski", "ilk.csv", b"1", ",", {}, [])
            son = kaydet(db, None, "son.csv", b"2", ",", {}, [])
            self.assertEqual(proje_hafizasi(kok / "hafiza.sqlite3", kok / "eski"), db)
            self.assertEqual(arsiv(db, None)["secilen"], son)
            self.assertEqual([d["id"] for d in arsiv(db, None)["dosyalar"]], [son, ilk])
            self.assertEqual(kaydet(db, None, "kopya.csv", b"1", ",", {}, []), ilk)
            self.assertEqual(arsiv(db, "eski")["secilen"], ilk)
