"""Pres analiz paneli. Başlatmak için python -m pres_analiz.web."""
import argparse
import asyncio
import csv
import io
import json
import mimetypes
import re
import secrets
import shutil
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import matplotlib
import tornado.web
from tornado.httpserver import HTTPServer
from tornado.ioloop import PeriodicCallback

from .hafiza import (arsiv, grup_ozetleri, kaydet, proje_hafizasi, panel_kaydi, panel_listesi,
                     eski_panel_kaynagi, eski_paneli_kaydet, mevcut_panel_id)
from . import analizi_calistir
from .yapilandirma import CSV_SUTUNLARI
from .veri import CsvHucreHatasi

matplotlib.use("Agg")
PANEL = Path(__file__).with_name("panel")
LIMIT = 32 * 1024 * 1024
CIKTILAR = ("analiz_tablolari.xlsx", "kategori_onerileri.csv", "Rapor.md")


def analiz(kaynak, hedef, ayirac=",", sutunlar=None, hafiza=None, sahip=None):
    if hafiza is not None:
        icerik = kaynak.read_bytes()
        kimlik = mevcut_panel_id(hafiza, sahip, icerik, ayirac, sutunlar)
        if kimlik is not None:
            return panel_kaydi(hafiza, sahip, kimlik)
    sonuc = analizi_calistir(kaynak, hedef, ayirac=ayirac, sutunlar=sutunlar, detay=False)
    tablolar = sonuc["tablolar"]
    def kayitlar(ad):
        return json.loads(tablolar[ad].to_json(orient="records", double_precision=15))
    siralar = kayitlar("kategori_siralamasi")
    oneriler = kayitlar("kategori_onerileri")
    panel = dict(siralar=siralar, oneriler=oneriler,
                 dosyalar=[ad for ad in CIKTILAR if (hedef / ad).is_file()],
                 grafikler=sorted(p.name for p in (hedef / "grafikler").glob("*.png")))
    if hafiza is None:
        return panel
    ozet = grup_ozetleri(sonuc["veri"]["uzun"], siralar, oneriler)
    kimlik = kaydet(hafiza, sahip, kaynak.name, icerik, ayirac, sutunlar, ozet, panel, hedef)
    return panel_kaydi(hafiza, sahip, kimlik)


def arsiv_paneli(db, sahip, kimlik):
    panel = panel_kaydi(db, sahip, kimlik)
    if panel is None:
        ad, icerik, ayar = eski_panel_kaynagi(db, sahip, kimlik)
        ayirac, sutunlar = json.loads(ayar)
        with tempfile.TemporaryDirectory() as gecici:
            klasor = Path(gecici)
            kaynak = klasor / Path(ad.replace("\\", "/")).name
            kaynak.write_bytes(icerik)
            hedef = klasor / "sonuc"
            panel = analiz(kaynak, hedef, ayirac, sutunlar)
            eski_paneli_kaydet(db, kimlik, panel, hedef)
        panel = panel_kaydi(db, sahip, kimlik)
    return panel


class Sayfa(tornado.web.RequestHandler):
    def get(self):
        if not re.fullmatch(r"[a-f0-9]{64}", self.get_cookie("hafiza_sahibi", "")):
            self.set_cookie("hafiza_sahibi", secrets.token_hex(32), httponly=True, samesite="Strict", expires_days=3650)
        self.xsrf_token
        self.set_header("Content-Type", "text/html; charset=utf-8")
        self.finish((PANEL / "index.html").read_bytes())


class API(tornado.web.RequestHandler):
    def set_default_headers(self):
        self.set_header("Cache-Control", "no-store")
        self.set_header("X-Content-Type-Options", "nosniff")

    def write_error(self, status_code, **kwargs):
        exc = kwargs.get("exc_info", (None, None, None))[1]
        mesaj = exc.log_message if isinstance(exc, tornado.web.HTTPError) else None
        self.finish({"hata": mesaj or self._reason})

    def hafiza_sahibi(self):
        if self.settings["yerel_proje"] and self.request.host_name.lower() in ("localhost", "127.0.0.1", "[::1]", "::1"):
            return None
        sahip = self.get_cookie("hafiza_sahibi")
        if not re.fullmatch(r"[a-f0-9]{64}", sahip or ""):
            raise tornado.web.HTTPError(400, "Hafızaya erişmek için paneli yeniden açın.")
        return sahip

    def csv_al(self):
        uploads = self.request.files.get("csv", [])
        if len(uploads) != 1 or not uploads[0].body:
            raise tornado.web.HTTPError(400, "Dolu bir CSV dosyası seçin.")
        return uploads[0]


class Hafiza(API):
    async def get(self):
        id_metni = self.get_query_argument("id", "")
        try:
            secilen = int(id_metni) if id_metni else None
            sonuc = await asyncio.to_thread(arsiv, self.settings["hafiza"], self.hafiza_sahibi(), secilen)
        except (KeyError, ValueError):
            raise tornado.web.HTTPError(404, "Kayıt bulunamadı.")
        self.write(sonuc)


class ArsivPaneli(API):
    async def get(self, kimlik=None, dosya=None):
        db, sahip = self.settings["hafiza"], self.hafiza_sahibi()
        try:
            if kimlik is None:
                self.write(dict(dosyalar=await asyncio.to_thread(panel_listesi, db, sahip)))
            elif dosya is None:
                sonuc = await asyncio.get_running_loop().run_in_executor(
                    self.settings["worker"], arsiv_paneli, db, sahip, int(kimlik))
                self.write(sonuc)
            else:
                icerik = await asyncio.to_thread(panel_kaydi, db, sahip, int(kimlik), dosya)
                self.set_header("Content-Type", mimetypes.guess_type(dosya)[0] or "application/octet-stream")
                if not dosya.endswith(".png"):
                    self.set_header("Content-Disposition", f'attachment; filename="{dosya}"')
                self.finish(icerik)
        except KeyError:
            raise tornado.web.HTTPError(404, "Kayıt bulunamadı.")


class Basliklar(API):
    def post(self):
        dosya = self.csv_al()
        try:
            with io.TextIOWrapper(io.BytesIO(dosya.body), encoding="utf-8-sig", newline="") as metin:
                ornek = metin.read(8192)
                ayirac = self.get_body_argument("ayirac", "")
                if not ayirac:
                    try:
                        ayirac = csv.Sniffer().sniff(ornek, delimiters=",;\t").delimiter
                    except csv.Error:
                        ayirac = max(",;\t", key=ornek.splitlines()[0].count)
                if ayirac not in (",", ";", "\t"):
                    raise ValueError
                metin.seek(0)
                baslik = [s.strip() for s in next(csv.reader(metin, delimiter=ayirac))]
                if len(baslik) < 4 or len(set(baslik)) != len(baslik):
                    raise ValueError
        except (ValueError, csv.Error, IndexError, StopIteration):
            raise tornado.web.HTTPError(400, "Başlıkları okuyamadık. UTF-8 kodlamasını ve sütun ayracını kontrol edin.")
        self.write(dict(baslik=baslik, ayirac=ayirac, varsayilan=CSV_SUTUNLARI))


class Calistir(API):
    async def post(self):
        dosya = self.csv_al()
        ayirac = self.get_body_argument("ayirac")
        if ayirac not in (",", ";", "\t"):
            raise tornado.web.HTTPError(400, "Geçersiz ayraç.")
        try:
            sutunlar = json.loads(self.get_body_argument("sutunlar"))
            if not isinstance(sutunlar, dict) or set(sutunlar) != {"makine", "urun", "kategori", "olcum"}:
                raise ValueError
        except ValueError:
            raise tornado.web.HTTPError(400, "Dört alanı CSV sütunlarıyla eşleştirin.")
        sahip = self.hafiza_sahibi()
        kimlik = secrets.token_hex(20)
        hedef = self.settings["kok"] / kimlik
        hedef.mkdir()
        try:
            with tempfile.TemporaryDirectory() as gecici:
                kaynak = Path(gecici) / (Path(dosya.filename.replace("\\", "/")).stem[:100] + ".csv")
                kaynak.write_bytes(dosya.body)
                sonuc = await asyncio.get_running_loop().run_in_executor(
                    self.settings["worker"], analiz, kaynak, hedef, ayirac, sutunlar, self.settings["hafiza"], sahip)
            shutil.rmtree(hedef, ignore_errors=True)
            self.write(sonuc)
        except CsvHucreHatasi as exc:
            self.settings["sureler"][kimlik] = time.monotonic()
            self.set_status(400)
            self.finish(dict(hata=f"{kaynak.name} dosyasında {exc.adet} hücre hatası bulundu.",
                             ornekler=exc.ornekler, rapor=f"/dosya/{kimlik}/okuma_hatalari.csv"))
        except (ValueError, csv.Error) as exc:
            shutil.rmtree(hedef, ignore_errors=True)
            raise tornado.web.HTTPError(400, str(exc))
        except Exception:
            shutil.rmtree(hedef, ignore_errors=True)
            raise


class Dosya(tornado.web.StaticFileHandler):
    def set_extra_headers(self, path):
        self.set_header("Cache-Control", "no-store")
        self.set_header("X-Content-Type-Options", "nosniff")
        if not path.endswith(".png"):
            self.set_header("Content-Disposition", "attachment")


async def baslat(adres, port, hafiza):
    with tempfile.TemporaryDirectory() as gecici, ThreadPoolExecutor(max_workers=1) as worker:
        kok = Path(gecici)
        sureler = {}
        def temizle():
            for kimlik, an in list(sureler.items()):
                if time.monotonic() - an > 4 * 3600:
                    shutil.rmtree(kok / kimlik, ignore_errors=True)
                    del sureler[kimlik]
        app = tornado.web.Application([
            (r"/", Sayfa), (r"/api/hafiza", Hafiza), (r"/api/basliklar", Basliklar), (r"/api/analiz", Calistir),
            (r"/api/arsiv", ArsivPaneli), (r"/api/arsiv/([0-9]{1,18})", ArsivPaneli),
            (r"/api/arsiv/([0-9]{1,18})/(analiz_tablolari\.xlsx|kategori_onerileri\.csv|Rapor\.md|grafikler/[a-zA-Z0-9_]+\.png)", ArsivPaneli),
            (r"/dosya/([a-f0-9]{40}/okuma_hatalari\.csv)", Dosya, {"path": gecici}),
            (r"/panel/(panel\.(?:css|js))", tornado.web.StaticFileHandler, {"path": str(PANEL)}),
        ], xsrf_cookies=True, hafiza=hafiza, kok=kok, worker=worker, yerel_proje=adres in ("localhost", "127.0.0.1", "::1"), sureler=sureler)
        HTTPServer(app, max_buffer_size=LIMIT + 65536, max_body_size=LIMIT + 65536).listen(port, address=adres)
        PeriodicCallback(temizle, 60000).start()
        print(f"Panel hazır: http://{adres}:{port}", flush=True)
        await asyncio.Event().wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pres analiz paneli")
    parser.add_argument("--port", type=int, default=3000)
    parser.add_argument("--adres", default="127.0.0.1")
    parser.add_argument("--hafiza", type=Path, help="SQLite dosyası (varsayılan: proje kökündeki hafiza.sqlite3)")
    args = parser.parse_args()
    hafiza = args.hafiza.expanduser() if args.hafiza else proje_hafizasi(
        Path(__file__).resolve().parents[1] / "hafiza.sqlite3", Path.home() / ".pres-analiz" / "hafiza.sqlite3"
    )
    asyncio.run(baslat(args.adres, args.port, hafiza))
