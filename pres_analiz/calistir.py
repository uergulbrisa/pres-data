import hashlib
import json
import shutil
import warnings
import platform
from importlib.metadata import version
from datetime import datetime
from pathlib import Path
from uuid import uuid4

import numpy as np
import pandas as pd

from .grafikler import grafikleri_uret
from .istatistik import karsilastirmalari_hazirla
from .karsilastir import kaynak_farklari
from .rapor import raporu_yaz
from .veri import guvenli_dosya_adi, veriyi_hazirla


def analizi_calistir(
    csv_dosya_adi,
    cikti_koku="analiz_ciktilari",
    makine_sutunu=None,
    urun_sutunu=None,
    hedef_sutun=None,
    minimum=3,
    katsayi=1.0,
    tolerans=1e-9,
    ayirac=",",
    kodlama="utf-8-sig",
    grafik=True,
    detay=True,
    maksimum=None,
    excel=True,
    referans_csv=None,
    sutunlar=None,
):
    kaynak = Path(csv_dosya_adi).expanduser().resolve()
    if not kaynak.is_file():
        raise FileNotFoundError(f"CSV bulunamadı: {kaynak}")
    if maksimum is not None and (not isinstance(maksimum, int) or isinstance(maksimum, bool) or maksimum < 1):
        raise ValueError("MAKSIMUM_DETAY_GRAFIK pozitif tamsayı veya None olmalı.")
    if not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 2:
        raise ValueError("Asgarî adet en az 2 olan bir tamsayı olmalı.")
    if not np.isfinite(katsayi) or not 0 <= katsayi <= 1:
        raise ValueError("CEZA_KATSAYISI 0–1 arasında olmalı.")
    stamp = datetime.now().astimezone().strftime("%Y%m%d_%H%M%S_%f")
    cikti = Path(cikti_koku).resolve() / f"{guvenli_dosya_adi(kaynak.stem)}_{stamp}_{uuid4().hex[:6]}"
    cikti.mkdir(parents=True, exist_ok=False)
    shutil.copyfile(kaynak, cikti / "kaynak.csv")
    meta = dict(
        durum="basladi",
        olusturma_zamani=datetime.now().astimezone().isoformat(),
        kaynak=str(kaynak),
        kaynak_sha256=hashlib.sha256((cikti / "kaynak.csv").read_bytes()).hexdigest(),
        ayarlar=dict(
            makine_sutunu=makine_sutunu,
            urun_sutunu=urun_sutunu,
            hedef_sutun=hedef_sutun,
            sutunlar=sutunlar,
            minimum=minimum,
            katsayi=katsayi,
            tolerans=tolerans,
            ayirac=ayirac,
            kodlama=kodlama,
            grafik=grafik,
            detay=detay,
            maksimum=maksimum,
            excel=excel,
        ),
        surumler=dict(
            python=platform.python_version(),
            pandas=pd.__version__,
            numpy=np.__version__,
            matplotlib=version("matplotlib"),
        ),
        uyarilar=[],
    )
    modul_koku = Path(__file__).resolve().parent
    referans = cikti / "referans" / "pres_analiz"
    referans.mkdir(parents=True)
    meta["modul_sha256"] = {}
    for modul in sorted(modul_koku.glob("*.py")):
        kopya = referans / modul.name
        shutil.copyfile(modul, kopya)
        meta["modul_sha256"][modul.name] = hashlib.sha256(kopya.read_bytes()).hexdigest()

    def kaydet():
        gecici = cikti / "calisma_kaydi.tmp"
        gecici.write_text(json.dumps(meta, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
        gecici.replace(cikti / "calisma_kaydi.json")

    kaydet()
    try:
        veri = veriyi_hazirla(
            cikti / "kaynak.csv", cikti, makine_sutunu, urun_sutunu, hedef_sutun, ayirac, kodlama, sutunlar
        )
        meta["ayarlar"]["sutunlar"] = veri["sutunlar"]
        tablolar = karsilastirmalari_hazirla(veri, minimum, katsayi, tolerans)
        if referans_csv is not None:
            referans = analizi_calistir(
                referans_csv,
                cikti_koku,
                makine_sutunu,
                urun_sutunu,
                hedef_sutun,
                minimum,
                katsayi,
                tolerans,
                ayirac,
                kodlama,
                grafik=False,
                excel=False,
                sutunlar=sutunlar,
            )
            meta["referans"] = dict(
                calisma=referans["cikti_klasoru"].name,
                kaynak=str(referans_csv),
                sha256=referans["kayit"]["kaynak_sha256"],
            )
            tablo = "urun_makine_c_siralamasi"
            tablolar["kaynak_farklari"] = kaynak_farklari(referans["tablolar"][tablo], tablolar[tablo])
        veri["uzun"].to_csv(cikti / "ham_olcumler.csv", index=False, encoding="utf-8-sig")
        for name, table in tablolar.items():
            if isinstance(table, pd.DataFrame):
                table.to_csv(cikti / f"{name}.csv", index=False, encoding="utf-8-sig")
        if grafik:
            grafikleri_uret(veri, tablolar, cikti, detay, maksimum, tolerans)
        raporu_yaz(veri, tablolar, cikti, minimum, katsayi)
        if excel:
            try:
                import openpyxl
            except ImportError:
                mesaj = "openpyxl yok: Excel atlandı; bütün CSV tabloları, rapor ve grafikler hazır."
                meta["uyarilar"].append(mesaj)
                warnings.warn(mesaj)
            else:
                meta["surumler"]["openpyxl"] = openpyxl.__version__
                with pd.ExcelWriter(cikti / "analiz_tablolari.xlsx", engine="openpyxl") as writer:
                    for name, table in tablolar.items():
                        if isinstance(table, pd.DataFrame):
                            table.to_excel(writer, sheet_name=name[:31], index=False)
                    veri["kalite"].to_excel(writer, sheet_name="veri_kalitesi", index=False)
                    veri["uzun"].to_excel(writer, sheet_name="ham_olcumler", index=False)
        meta.update(
            durum="tamamlandi",
            bicim=veri["bicim"],
            kaynak_satiri=veri["kaynak_satir_sayisi"],
            sayisal_olcum=len(veri["uzun"]),
            giris_elemani=int(veri["kalite"].giris_adedi.sum()),
            eksik_eleman=int(veri["kalite"].eksik_eleman_adedi.sum()),
            gercek_sifir=int((veri["uzun"].deger == 0).sum()),
            adet_uyusmazligi=int((veri["kalite"].adet_durumu == "uyusmazlik").sum()),
            urun=len(tablolar["urun_karar_ozeti"]),
            makine=veri["kapsam"].makine.nunique(),
            cozulen_sutunlar=dict(
                makine=veri["makine_sutunu"], urun=veri["urun_sutunu"], hedef=veri["hedefler"]
            ),
        )
        kaydet()
    except Exception as e:
        meta.update(durum="hata", hata=f"{type(e).__name__}: {e}")
        kaydet()
        raise
    print(
        f"Tamamlandı: {len(veri['uzun'])} ölçüm; {len(tablolar['urun_karar_ozeti'])} ürün.\nRapor: {cikti / 'Rapor.md'}"
    )
    return dict(cikti_klasoru=cikti, veri=veri, tablolar=tablolar, kayit=meta)
