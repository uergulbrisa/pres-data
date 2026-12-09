"""Yerel CSV arşivi ve dosyalar arası kategori karşılaştırması."""
import hashlib
import json
import sqlite3
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

from .tahmin import kategori_tahmini

YONTEM = 2


def proje_hafizasi(hedef):
    if not hedef.exists() and hedef.with_suffix(".sqlite").is_file():
        return hedef.with_suffix(".sqlite")
    return hedef


def _okuma_baglantisi(db):
    return sqlite3.connect(Path(db).resolve().as_uri() + "?mode=ro", uri=True, timeout=30)


def grup_ozetleri(uzun, siralar, oneriler):
    hucreler = defaultdict(list)
    for satir in siralar:
        if satir["duzey"] == "makine_urun" and satir["adet"]:
            hucreler[satir["makine"], satir["urun"]].append({
                k: satir[k] for k in ("kategori", "adet", "medyan", "iqr", "p90", "sira", "istikrar_skoru")
            })
    imzalar = {}
    for anahtar, grup in uzun.groupby(["makine", "urun"]):
        olcumler = grup[["kategori", "deger"]].sort_values(["kategori", "deger"])
        imza = hashlib.sha256()
        for kat, deger in olcumler.itertuples(index=False, name=None):
            imza.update(json.dumps([kat, float(deger).hex()]).encode() + b"\n")
        imzalar[anahtar] = imza.hexdigest()
    sonuc = []
    for oneri in oneriler:
        anahtar = oneri["Makine"], oneri["Ürün"]
        sonuc.append(dict(makine=anahtar[0], urun=anahtar[1], hucreler=hucreler[anahtar],
                          imza=imzalar.get(anahtar, ""), karar=oneri["Karar"],
                          kategori=oneri["Önerilen kategori"], aday=oneri["Deneme adayı"]))
    return sonuc


def kaydet(db, sahip, ad, icerik, ayirac, sutunlar, gruplar, panel=None, hedef=None):
    db = Path(db)
    db.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    sha = hashlib.sha256(icerik).hexdigest()
    ayar = json.dumps([ayirac, sutunlar], sort_keys=True)
    with closing(sqlite3.connect(db, timeout=30)) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS analiz (
            id INTEGER PRIMARY KEY, sahip TEXT NOT NULL, yontem INTEGER NOT NULL, sha TEXT NOT NULL,
            ayar TEXT NOT NULL, ad TEXT NOT NULL, csv BLOB NOT NULL, ozet TEXT NOT NULL,
            UNIQUE(sahip, yontem, sha, ayar))""")
        if not conn.in_transaction:
            conn.execute("BEGIN IMMEDIATE")
        onceki = conn.execute("""SELECT id FROM analiz WHERE (? IS NULL OR sahip=?) AND yontem=? AND sha=? AND ayar=?
                                 ORDER BY id LIMIT 1""", (sahip, sahip, YONTEM, sha, ayar)).fetchone()
        if onceki:
            kimlik = onceki[0]
        else:
            kimlik = conn.execute("""INSERT INTO analiz (sahip,yontem,sha,ayar,ad,csv,ozet)
                                     VALUES (?,?,?,?,?,?,?)""", (sahip or "proje", YONTEM, sha, ayar, ad,
                                     icerik, json.dumps(gruplar, ensure_ascii=False))).lastrowid
        if panel is not None:
            _paneli_yaz(conn, kimlik, panel, hedef)
        return kimlik


def _paneli_yaz(conn, kimlik, panel, hedef):
    conn.execute("""CREATE TABLE IF NOT EXISTS panel_sonuc (
                    analiz_id INTEGER, yontem INTEGER, sonuc TEXT NOT NULL, PRIMARY KEY(analiz_id,yontem))""")
    conn.execute("""CREATE TABLE IF NOT EXISTS panel_dosya (
                    analiz_id INTEGER, yontem INTEGER, ad TEXT, icerik BLOB NOT NULL,
                    PRIMARY KEY(analiz_id,yontem,ad))""")
    eklenen = conn.execute("INSERT OR IGNORE INTO panel_sonuc VALUES (?,?,?)",
                           (kimlik, YONTEM, json.dumps(panel, ensure_ascii=False)))
    if eklenen.rowcount:
        yollar = panel["dosyalar"] + ["grafikler/" + ad for ad in panel["grafikler"]]
        conn.executemany("INSERT INTO panel_dosya VALUES (?,?,?,?)",
                         ((kimlik, YONTEM, ad, (hedef / ad).read_bytes()) for ad in yollar))


def panel_listesi(db, sahip):
    if not Path(db).is_file():
        return []
    with closing(_okuma_baglantisi(db)) as conn:
        return [dict(id=i, ad=ad) for i, ad in conn.execute(
            "SELECT id,ad FROM analiz WHERE (? IS NULL OR sahip=?) AND yontem<=? ORDER BY id DESC",
            (sahip, sahip, YONTEM))]


def mevcut_panel_id(db, sahip, icerik, ayirac, sutunlar):
    if not Path(db).is_file():
        return None
    with closing(_okuma_baglantisi(db)) as conn:
        if not _panel_var(conn):
            return None
        satir = conn.execute("""SELECT a.id FROM analiz a JOIN panel_sonuc p ON p.analiz_id=a.id
                                WHERE (? IS NULL OR a.sahip=?) AND a.sha=? AND a.ayar=? AND p.yontem=?
                                ORDER BY a.id LIMIT 1""", (sahip, sahip, hashlib.sha256(icerik).hexdigest(),
                                json.dumps([ayirac, sutunlar], sort_keys=True), YONTEM)).fetchone()
        return satir[0] if satir else None


def panel_kaydi(db, sahip, kimlik, dosya=None):
    if not Path(db).is_file():
        raise KeyError(kimlik)
    with closing(_okuma_baglantisi(db)) as conn:
        kayit = conn.execute("SELECT ad FROM analiz WHERE id=? AND (? IS NULL OR sahip=?)",
                             (kimlik, sahip, sahip)).fetchone()
        if not kayit:
            raise KeyError(kimlik)
        if dosya is not None:
            satir = conn.execute("SELECT icerik FROM panel_dosya WHERE analiz_id=? AND yontem=? AND ad=?",
                                 (kimlik, YONTEM, dosya)).fetchone() if _panel_var(conn) else None
            if not satir:
                raise KeyError(dosya)
            return satir[0]
        if _panel_var(conn):
            satir = conn.execute("SELECT sonuc FROM panel_sonuc WHERE analiz_id=? AND yontem=?",
                                 (kimlik, YONTEM)).fetchone()
            if satir:
                return dict(json.loads(satir[0]), hafiza_id=kimlik, kaynak=kayit[0])
        return None


def _panel_var(conn):
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='panel_sonuc'").fetchone()


def _siralama_say(ozetler, grup, sha):
    siralar = {c["kategori"]: c["sira"] for c in grup["hucreler"] if c["sira"] is not None}
    if len(siralar) < 2:
        return False
    anahtar = (grup["makine"], grup["urun"], tuple(sorted(siralar)))
    if anahtar not in ozetler:
        ozetler[anahtar] = dict(makine=anahtar[0], urun=anahtar[1], kapsam=anahtar[2],
                                 dosya=0, tekrar=0, tam_esit=0, imzalar=set(), kaynaklar=set(),
                                 kategoriler={k: Counter() for k in anahtar[2]})
    ozet = ozetler[anahtar]
    if grup["imza"] in ozet["imzalar"] or sha in ozet["kaynaklar"]:
        ozet["tekrar"] += 1
        return True
    ozet["imzalar"].add(grup["imza"])
    ozet["kaynaklar"].add(sha)
    ozet["dosya"] += 1
    if grup["kategori"]:
        ozet["kategoriler"][grup["kategori"]]["deneme"] += 1
    en_iyi, en_kotu = min(siralar.values()), max(siralar.values())
    if en_iyi == en_kotu:
        ozet["tam_esit"] += 1
        return True
    uygun = {c["kategori"]: c for c in grup["hucreler"] if c["kategori"] in siralar}
    for sira, ad in [(en_iyi, "ilk"), (en_kotu, "son")]:
        secilenler = [k for k, deger in siralar.items() if deger == sira]
        alan = ad if len(secilenler) == 1 else ad + "_ortak"
        for k in secilenler:
            ozet["kategoriler"][k][alan] += 1
        if len(secilenler) == 1:
            k = secilenler[0]
            aday = uygun[k]
            yon = 1 if ad == "ilk" else -1
            # Skor farkı ağırlığa göre doğrusaldır. İki uçtaki üstünlük aralığın tamamında sürer.
            korunur = all(
                yon * ((rakip["medyan"] - aday["medyan"]) + agirlik * (rakip["iqr"] - aday["iqr"])) > 1e-9
                for isim, rakip in uygun.items() if isim != k
                for agirlik in (0.25, 1.0)
            )
            if korunur:
                ozet["kategoriler"][k][ad + "_korunan"] += 1
    return True


def arsiv(db, sahip, secilen=None):
    if not Path(db).is_file():
        return dict(dosyalar=[], gruplar=[], secilen=None)
    with closing(_okuma_baglantisi(db)) as conn:
        dosyalar = [dict(id=i, ad=ad) for i, ad in conn.execute(
            "SELECT id,ad FROM analiz WHERE (? IS NULL OR sahip=?) AND yontem=? ORDER BY id DESC", (sahip, sahip, YONTEM))]
        if not dosyalar:
            return dict(dosyalar=[], gruplar=[], secilen=None)
        secilen = dosyalar[0]["id"] if secilen is None else secilen
        kayit = conn.execute("SELECT sha,ozet FROM analiz WHERE (? IS NULL OR sahip=?) AND id=? AND yontem=?",
                             (sahip, sahip, secilen, YONTEM)).fetchone()
        if not kayit:
            raise KeyError(secilen)
        sha, ozet = kayit
        gruplar = json.loads(ozet)
        gecmis = defaultdict(list)
        ozetler = {}
        yetersiz = 0
        anahtarlar = {(g["makine"], g["urun"]) for g in gruplar}
        for eski_id, onceki_sha, eski in conn.execute(
                "SELECT id,sha,ozet FROM analiz WHERE (? IS NULL OR sahip=?) AND yontem=? ORDER BY id",
                (sahip, sahip, YONTEM)):
            for grup in json.loads(eski):
                if not _siralama_say(ozetler, grup, onceki_sha):
                    yetersiz += 1
                anahtar = grup["makine"], grup["urun"]
                if eski_id < secilen and onceki_sha != sha and anahtar in anahtarlar:
                    gecmis[anahtar].append((onceki_sha, grup))
    tutarlilik = []
    for anahtar in sorted(ozetler):
        ozet = ozetler[anahtar]
        del ozet["imzalar"], ozet["kaynaklar"]
        tutarlilik.append(ozet)
    for g in gruplar:
        kapsam = {c["kategori"] for c in g["hucreler"] if c["sira"] is not None}
        gorulen = {g["imza"]}
        kaynaklar = set()
        oy = Counter()
        egitim = []
        for eski_sha, eski in gecmis[g["makine"], g["urun"]]:
            if len(kapsam) < 2 or kapsam != {c["kategori"] for c in eski["hucreler"] if c["sira"] is not None}:
                continue
            if eski["imza"] in gorulen or eski_sha in kaynaklar:
                continue
            gorulen.add(eski["imza"])
            kaynaklar.add(eski_sha)
            egitim.append(eski)
            if eski["kategori"]:
                oy[eski["kategori"]] += 1
        adet = len(egitim)
        g["skor_tahminleri"] = kategori_tahmini(egitim, g)
        aday, destek = oy.most_common(1)[0] if oy else ("", 0)
        if adet < 2 or 2 * destek <= adet:
            aday = ""
        if not adet:
            yorum = "Karşılaştırılabilir geçmiş kayıt yok."
        elif not aday:
            yorum = "Tekrarlanan bir tercih için geçmiş destek yetersiz."
        elif aday == g["kategori"]:
            yorum = "Geçmiş tercih bu dosyada da kontrollü deneme koşulunu sağladı."
        elif g["kategori"]:
            yorum = f"Sonuç değişti. Bu dosyada {g['kategori']} kontrollü deneme koşulunu sağladı."
        else:
            yorum = "Geçmiş tercih bu dosyada kontrollü deneme koşulunu sağlamadı."
        # Her farkın karşılaştırma noktası ilgili ölçütteki en iyi rakiptir.
        medyan_farki = iqr_farki = None
        if aday:
            hucreler = {c["kategori"]: c for c in g["hucreler"] if c["kategori"] in kapsam}
            rakipler = [c for k, c in hucreler.items() if k != aday]
            medyan_farki = hucreler[aday]["medyan"] - min(c["medyan"] for c in rakipler)
            iqr_farki = hucreler[aday]["iqr"] - min(c["iqr"] for c in rakipler)
        g.update(medyan_farki=medyan_farki, iqr_farki=iqr_farki, gecmis=adet, oylar=dict(oy), kararsiz=adet-sum(oy.values()), tahmin=aday, yorum=yorum)
    return dict(dosyalar=dosyalar, gruplar=gruplar, secilen=secilen, tutarlilik=tutarlilik, yetersiz=yetersiz)
