"""Pres analiz paneli. Başlatmak için python -m pres_analiz.web."""
import argparse
import asyncio
import csv
import io
import json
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

from . import ORNEK_CSV, analizi_calistir
from .yapilandirma import CSV_SUTUNLARI
from .veri import CsvHucreHatasi

matplotlib.use("Agg")
PANEL = Path(__file__).with_name("panel")
LIMIT = 32 * 1024 * 1024
CIKTILAR = ("analiz_tablolari.xlsx", "kategori_onerileri.csv", "Rapor.md")


def analiz(kaynak, hedef, ayirac=",", sutunlar=None):
    sonuc = analizi_calistir(kaynak, hedef, ayirac=ayirac, sutunlar=sutunlar, detay=False)
    tablolar = sonuc["tablolar"]
    def kayitlar(ad):
        return json.loads(tablolar[ad].to_json(orient="records", double_precision=15))
    return dict(siralar=kayitlar("kategori_siralamasi"), oneriler=kayitlar("kategori_onerileri"),
                dosyalar=[ad for ad in CIKTILAR if (hedef / ad).is_file()],
                grafikler=sorted(p.name for p in (hedef / "grafikler").glob("*.png")))


class Sayfa(tornado.web.RequestHandler):
    def get(self):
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

    def csv_al(self):
        uploads = self.request.files.get("csv", [])
        if len(uploads) != 1 or not uploads[0].body:
            raise tornado.web.HTTPError(400, "Dolu bir CSV dosyası seçin.")
        return uploads[0]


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


class Ornek(API):
    def get(self):
        self.write(self.settings["ornek"])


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
        kimlik = secrets.token_hex(20)
        hedef = self.settings["kok"] / kimlik
        hedef.mkdir()
        try:
            with tempfile.TemporaryDirectory() as gecici:
                kaynak = Path(gecici) / (Path(dosya.filename.replace("\\", "/")).stem[:100] + ".csv")
                kaynak.write_bytes(dosya.body)
                sonuc = await asyncio.get_running_loop().run_in_executor(
                    self.settings["worker"], analiz, kaynak, hedef, ayirac, sutunlar)
            self.settings["sureler"][kimlik] = time.monotonic()
            self.write(dict(sonuc, kimlik=kimlik, kaynak=kaynak.name))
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


async def baslat(adres, port):
    with tempfile.TemporaryDirectory() as gecici, ThreadPoolExecutor(max_workers=1) as worker:
        kok = Path(gecici)
        ornek = dict(analiz(ORNEK_CSV, kok / "ornek"), kimlik="ornek", kaynak=ORNEK_CSV.name)
        sureler = {}
        def temizle():
            for kimlik, an in list(sureler.items()):
                if time.monotonic() - an > 4 * 3600:
                    shutil.rmtree(kok / kimlik, ignore_errors=True)
                    del sureler[kimlik]
        app = tornado.web.Application([
            (r"/", Sayfa), (r"/api/ornek", Ornek), (r"/api/basliklar", Basliklar), (r"/api/analiz", Calistir),
            (r"/dosya/((?:[a-f0-9]{40}|ornek)/(?:okuma_hatalari\.csv|analiz_tablolari\.xlsx|kategori_onerileri\.csv|Rapor\.md|grafikler/[a-zA-Z0-9_]+\.png))", Dosya, {"path": gecici}),
            (r"/panel/(panel\.(?:css|js))", tornado.web.StaticFileHandler, {"path": str(PANEL)}),
        ], xsrf_cookies=True, kok=kok, worker=worker, ornek=ornek, sureler=sureler)
        HTTPServer(app, max_buffer_size=LIMIT + 65536, max_body_size=LIMIT + 65536).listen(port, address=adres)
        PeriodicCallback(temizle, 60000).start()
        print(f"Panel hazır: http://{adres}:{port}", flush=True)
        await asyncio.Event().wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pres analiz paneli")
    parser.add_argument("--port", type=int, default=3000)
    parser.add_argument("--adres", default="127.0.0.1")
    args = parser.parse_args()
    asyncio.run(baslat(args.adres, args.port))
