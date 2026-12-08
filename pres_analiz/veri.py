import ast
import csv
import hashlib
import math
import re
from decimal import Decimal
from pathlib import Path

import numpy as np
import pandas as pd

from . import yapilandirma


SAYI_DESENI = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\Z")
EKSIK_METINLER = {"", "nan", "none", "null", "na", "n/a", "<na>"}


class CsvHucreHatasi(ValueError):
    def __init__(self, adet, ornekler, rapor):
        self.adet = adet
        self.ornekler = ornekler
        super().__init__(f"{adet} hücre hatası bulundu. Ayrıntılar: {rapor}")


def _sayisal_eleman(x):
    """Yalnız sayı veya açık eksik değer. Metnin içinden sayı avlanmaz."""
    if x is None:
        return None
    if isinstance(x, (bool, complex)):
        raise ValueError("Boolean veya karmaşık değer ölçüm değildir.")
    if isinstance(x, str):
        if x.strip().lower() in EKSIK_METINLER:
            return None
        if not SAYI_DESENI.fullmatch(x.strip()):
            raise ValueError(f"Geçersiz sayısal eleman: {x!r}")
        if re.fullmatch(r"[+-]?\d+", x.strip()) and abs(int(x)) > 2**53:
            raise ValueError("Tam sayı float için güvenli hassasiyet aralığını aşıyor.")
        original = Decimal(x.strip())
        x = float(x)
        if x == 0 and original != 0:
            raise ValueError("Sayı float aralığının altında; sıfıra yuvarlanmasına izin verilmedi.")
    if not isinstance(x, (int, float, np.integer, np.floating)):
        raise ValueError(f"Desteklenmeyen eleman: {x!r}")
    # Büyük tam sayılarda sessiz float hassasiyet kaybı da kabul edilmez.
    if isinstance(x, (int, np.integer)) and abs(int(x)) > 2**53:
        raise ValueError("Tam sayı float için güvenli hassasiyet aralığını aşıyor.")
    if math.isnan(float(x)):
        return None
    if not math.isfinite(float(x)):
        raise ValueError("Sonsuz değer ölçüm olarak kabul edilmez.")
    return float(x)


def _ast_eleman(node, kaynak):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return _sayisal_eleman(ast.get_source_segment(kaynak, node))
        return _sayisal_eleman(node.value)
    if isinstance(node, ast.Name) and node.id.lower() in {"nan", "none", "null", "na"}:
        return None
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        if (
            not isinstance(node.operand, ast.Constant)
            or isinstance(node.operand.value, bool)
            or not isinstance(node.operand.value, (int, float))
        ):
            raise ValueError("İşaret yalnız sayısal sabitin başında kullanılabilir.")
        val = _ast_eleman(node.operand, kaynak)
        if val is None:
            raise ValueError("İşaretli eksik değer desteklenmiyor.")
        return _sayisal_eleman(-val if isinstance(node.op, ast.USub) else val)
    raise ValueError("Hücre yalnız sayılar ve açık eksik elemanlar içerebilir.")


def listeyi_ayristir(deger):
    """Liste/tuple, tek sayı, boşluk/noktalı virgül ayracı. Virgül ondalık ayracı değildir."""
    if deger is None or (isinstance(deger, (float, np.floating)) and np.isnan(deger)):
        ham = ""
    else:
        ham = str(deger).strip()
    if ham.lower() in EKSIK_METINLER:
        return dict(degerler=[], konumlar=[], giris_adedi=0, eksik_eleman_adedi=0, durum="eksik_hucre")
    if "#" in ham:
        raise ValueError("Ölçüm hücresinde yorum/açıklama metni bulunuyor.")
    if isinstance(deger, (list, tuple)):
        elemanlar = [_sayisal_eleman(x) for x in deger]
    else:
        try:
            node = ast.parse(ham, mode="eval").body
        except SyntaxError:
            # Alternatif ayrılmış biçimler de baştan sona doğrulanır. Bozuk JSON kurtarılmaz.
            icerik = ham
            if ham[0] in "[(":
                beklenen = "]" if ham[0] == "[" else ")"
                if not ham.endswith(beklenen):
                    raise ValueError("Kapanmamış liste/tuple.")
                icerik = ham[1:-1].strip()
            if any(ch in icerik for ch in "[](){}"):
                raise ValueError("İç içe veya bozuk liste.")
            if "," in icerik and ";" not in icerik:
                raise ValueError("Bozuk virgülle ayrılmış liste.")
            parcalar = re.split(r"\s*[,;]\s*", icerik)
            if any(not p.strip() for p in parcalar):
                raise ValueError("Ayraçlar arasında tanımsız boş eleman.")
            elemanlar = [_sayisal_eleman(t) for p in parcalar for t in p.split()]
        else:
            if isinstance(node, (ast.List, ast.Tuple)):
                elemanlar = [_ast_eleman(e, ham) for e in node.elts]
            else:
                elemanlar = [_ast_eleman(node, ham)]
    degerler = [x for x in elemanlar if x is not None]
    konumlar = [i for i, x in enumerate(elemanlar, 1) if x is not None]
    eksik = sum(x is None for x in elemanlar)
    durum = "bos_liste" if not elemanlar else ("tamami_eksik" if not degerler else "olcum_var")
    assert len(degerler) + eksik == len(elemanlar)
    return dict(
        degerler=degerler,
        konumlar=konumlar,
        giris_adedi=len(elemanlar),
        eksik_eleman_adedi=eksik,
        durum=durum,
    )


def stringi_listeye_cevir(deger):
    """Önceki fonksiyon adını korur; hata varsa artık sessizce [] döndürmez."""
    return listeyi_ayristir(deger)["degerler"]


def guvenli_dosya_adi(deger):
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", str(deger)).strip(" .")
    return (s[:85] or "bos") + "_" + hashlib.sha256(str(deger).encode()).hexdigest()[:8]


def _kolon_sec(df, istenen, adaylar, rol):
    if istenen is not None:
        if istenen not in df.columns:
            raise ValueError(f"{rol} sütunu bulunamadı: {istenen}")
        return istenen
    bulunan = [x for x in adaylar if x in df.columns]
    if len(bulunan) != 1:
        raise ValueError(f"{rol} sütununu ayarlarda belirtin. Eşleşen adaylar: {bulunan}")
    return bulunan[0]


def veriyi_hazirla(
    csv_yolu, cikti, makine_sutunu=None, urun_sutunu=None, hedef_sutun=None, ayirac=",", kodlama="utf-8-sig",
    sutunlar=None,
):
    with open(csv_yolu, encoding=kodlama, newline="") as f:
        okuyucu = csv.reader(f, delimiter=ayirac)
        header = [x.strip() for x in next(okuyucu, [])]
        if not header:
            raise ValueError("CSV başlığı eksik.")
        if len(set(header)) != len(header):
            raise ValueError("Yinelenen CSV sütun başlığı var.")
        for satir, values in enumerate(okuyucu, 2):
            if len(values) != len(header):
                raise ValueError(f"CSV kayıt {satir}: sütun sayısı başlıkla uyuşmuyor.")
    if sutunlar is None:
        varsayilan = yapilandirma.CSV_SUTUNLARI
        # Arşiv dosyaları doğrudan okunabilir. İki biçime de uyan CSV'de
        # kullanıcının tanımladığı dört sütun önceliklidir.
        eski_bicim = {"C", "D"}.issubset(header) or any(
            ad.startswith("tum_degerler_") or ad.endswith("_tum_degerler") for ad in header
        )
        if not eski_bicim or all(ad in header for rol, ad in varsayilan.items() if rol != "tarih"):
            sutunlar = varsayilan
    secilen = None
    if sutunlar is not None:
        if isinstance(sutunlar, dict):
            sutunlar = {rol: ad for rol, ad in sutunlar.items() if rol != "tarih"}
        roller = {"makine", "urun", "kategori", "olcum"}
        if not isinstance(sutunlar, dict) or set(sutunlar) != roller:
            raise ValueError("Sütun ayarlarında makine, urun, kategori ve olcum tanımlanmalı.")
        if any(not isinstance(ad, str) or not ad.strip() for ad in sutunlar.values()):
            raise ValueError("Her alan için bir CSV sütun adı yazılmalı.")
        secilen = set(sutunlar.values())
        if len(secilen) != len(roller):
            raise ValueError("Her alan farklı bir CSV sütununa eşlenmeli.")
        eksik = secilen.difference(header)
        if eksik:
            raise ValueError(f"CSV başlığında bulunamayan sütunlar: {', '.join(sorted(eksik))}. "
                             f"ayarlar.py eşleştirmesini ve CSV ayracını kontrol edin. Okunan başlıklar: {header}")
        makine_sutunu, urun_sutunu = sutunlar["makine"], sutunlar["urun"]
    df = pd.read_csv(
        csv_yolu, sep=ayirac, encoding=kodlama, names=header, header=0, usecols=secilen, dtype=str, keep_default_na=False, na_filter=False
    )
    if df.empty:
        raise ValueError("CSV hiç veri satırı içermiyor.")
    m = _kolon_sec(df, makine_sutunu, ["MAKINE_KODU", "BUILDING_MACHINE", "makine", "a"], "Makine")
    u = _kolon_sec(df, urun_sutunu, ["URUN_KODU", "PRODUCT_CODE", "urun", "b"], "Ürün")
    if m == u:
        raise ValueError("Makine ve ürün sütunu aynı olamaz.")
    hedefler = (
        [m, u]
        if hedef_sutun is None
        else ([hedef_sutun] if isinstance(hedef_sutun, str) else list(hedef_sutun))
    )
    if not hedefler or len(set(hedefler)) != len(hedefler) or any(x not in df for x in hedefler):
        raise ValueError("HEDEF_SUTUN var olan, yinelenmeyen kolonlardan oluşmalı.")
    katmap = {}
    for c in ([] if sutunlar else df.columns):
        kat = (
            c[len("tum_degerler_") :]
            if c.startswith("tum_degerler_")
            else (c[: -len("_tum_degerler")] if c.endswith("_tum_degerler") else None)
        )
        if kat is not None:
            if not kat or kat in katmap:
                raise ValueError(f"Boş veya yinelenen kategori eşlemesi: {kat!r}")
            katmap[kat] = c
    kategori_col, olcum_col = (sutunlar["kategori"], sutunlar["olcum"]) if sutunlar else ("C", "D")
    saha = {kategori_col, olcum_col}.issubset(df.columns)
    if saha and katmap:
        raise ValueError("C/D ve liste sütunları aynı CSV içinde birlikte kullanılamaz.")
    if sutunlar:
        kategoriler = sorted(set(df[kategori_col].str.strip()) - {""})
        if len(kategoriler) > 4:
            raise ValueError(f"CSV dört kategoriden fazlasını içeriyor: {kategoriler}")
    elif saha:
        kategoriler = ["C1", "C2", "C3", "C4"]
    elif katmap:
        kategoriler = sorted(katmap)
    else:
        raise ValueError("C ve D sütunları veya tum_degerler_X / X_tum_degerler sütunları gerekli.")
    gozlemler, kalite, hatalar, kapsam = [], [], [], []
    for idx, row in df.iterrows():
        makine, urun = row[m].strip(), row[u].strip()
        temel = dict(makine=makine, urun=urun, kaynak_kayit_no=int(idx) + 2)
        for sutun, kod in ((m, makine), (u, urun)):
            if kod.lower() in EKSIK_METINLER:
                hatalar.append(dict(**temel, kategori="", sutun=sutun, ham_hucre=row[sutun],
                                    hata=f"{sutun} alanında geçerli bir kod yok."))
        grup = {f"grup_{i}": row[h].strip() for i, h in enumerate(hedefler)}
        kapsam.append(dict(makine=makine, urun=urun, **grup))
        hucreler = [(row[kategori_col].strip(), olcum_col)] if saha else katmap.items()
        for kat, col in hucreler:
            ham = row[col]
            hata_sutunu = col
            try:
                if saha:
                    if kat not in kategoriler:
                        hata_sutunu = kategori_col
                        raise ValueError(f"Geçersiz kategori: {kat!r}. Beklenen: {kategoriler}")
                    deger = _sayisal_eleman(ham)
                    parsed = listeyi_ayristir([deger] if deger is not None else "")
                else:
                    parsed = listeyi_ayristir(ham)
            except (ValueError, TypeError, OverflowError, RecursionError) as e:
                hatalar.append(dict(**temel, kategori=kat, sutun=hata_sutunu, ham_hucre=row[hata_sutunu], hata=str(e)))
                continue
            aday_adetler = [c for c in [f"adet_{kat}", f"{kat}_adet"] if not sutunlar and c in df]
            if len(aday_adetler) > 1:
                raise ValueError(f"{kat} için birden fazla adet sütunu bulundu.")
            adet_ham = row[aday_adetler[0]] if aday_adetler else ""
            bildirilen = None
            adet_durumu = "eksik"
            if adet_ham.strip().lower() not in EKSIK_METINLER:
                try:
                    bildirilen = _sayisal_eleman(adet_ham)
                    if bildirilen is None or bildirilen < 0 or not bildirilen.is_integer():
                        raise ValueError("Adet negatif veya kesirli olamaz.")
                    adet_durumu = "uyumlu" if int(bildirilen) == len(parsed["degerler"]) else "uyusmazlik"
                except (ValueError, OverflowError):
                    adet_durumu = "gecersiz_adet"
            kalite.append(
                dict(
                    **temel,
                    kategori=kat,
                    ham_hucre=ham,
                    adet_ham=adet_ham,
                    bildirilen_adet=bildirilen,
                    ayristirilan_adet=len(parsed["degerler"]),
                    giris_adedi=parsed["giris_adedi"],
                    eksik_eleman_adedi=parsed["eksik_eleman_adedi"],
                    hucre_durumu=parsed["durum"],
                    adet_durumu=adet_durumu,
                )
            )
            for konum, deger in zip(parsed["konumlar"], parsed["degerler"]):
                gozlemler.append(dict(**temel, **grup, kategori=kat, deger=deger, liste_konumu=konum))
    cikti = Path(cikti)
    pd.DataFrame(kalite).to_csv(cikti / "veri_kalitesi.csv", index=False, encoding="utf-8-sig")
    if hatalar:
        pd.DataFrame(hatalar).to_csv(cikti / "okuma_hatalari.csv", index=False, encoding="utf-8-sig")
        raise CsvHucreHatasi(len(hatalar), hatalar[:5], cikti / "okuma_hatalari.csv")
    kolonlar = ["makine", "urun", "kaynak_kayit_no"] + list(grup) + ["kategori", "deger", "liste_konumu"]
    uzun = pd.DataFrame(gozlemler, columns=kolonlar)
    kalite = pd.DataFrame(kalite)
    if not uzun.empty:
        uzun["deger"] = uzun["deger"].astype(float)
    assert len(uzun) == int(kalite.ayristirilan_adet.sum())
    assert (kalite.giris_adedi == kalite.ayristirilan_adet + kalite.eksik_eleman_adedi).all()
    return dict(
        uzun=uzun,
        kalite=kalite,
        kapsam=pd.DataFrame(kapsam).drop_duplicates(),
        kategoriler=kategoriler,
        hedefler=hedefler,
        sutunlar=sutunlar,
        makine_sutunu=m,
        urun_sutunu=u,
        kaynak_satir_sayisi=len(df),
        bicim="saha" if saha else "liste",
    )
