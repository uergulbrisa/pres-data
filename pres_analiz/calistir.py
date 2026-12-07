import warnings
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd

from .dogrulama import skor_dogrulamasi
from .grafikler import grafikleri_uret
from .istatistik import karsilastirmalari_hazirla
from .karsilastir import kaynak_farklari
from .oneriler import kategori_onerileri
from .rapor import raporu_yaz
from .veri import veriyi_hazirla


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
    hedef = Path(cikti_koku).resolve()
    hedef.mkdir(parents=True, exist_ok=True)
    girdiler = {kaynak}
    if referans_csv is not None:
        girdiler.add(Path(referans_csv).expanduser().resolve())
    meta = {"kaynak": str(kaynak), "uyarilar": []}
    okuma_ayarlari = (makine_sutunu, urun_sutunu, hedef_sutun, ayirac, kodlama, sutunlar)

    def oku(dosya, klasor):
        try:
            return veriyi_hazirla(dosya, klasor, *okuma_ayarlari)
        except ValueError as exc:
            hatalar = klasor / "okuma_hatalari.csv"
            if hatalar.exists() and (hedef / hatalar.name).resolve() not in girdiler:
                hatalar.replace(hedef / hatalar.name)
                raise ValueError(f"{dosya}: Okuma hataları için {hedef / hatalar.name}") from exc
            raise

    with TemporaryDirectory(dir=hedef) as gecici:
        cikti = Path(gecici)
        veri = oku(kaynak, cikti)
        tablolar = karsilastirmalari_hazirla(veri, minimum, katsayi, tolerans)
        if referans_csv is not None:
            with TemporaryDirectory(dir=cikti) as ref_klasoru:
                ref = oku(referans_csv, Path(ref_klasoru))
                ref_tablolar = karsilastirmalari_hazirla(ref, minimum, katsayi, tolerans)
            tablo = "urun_makine_c_siralamasi"
            tablolar["kaynak_farklari"] = kaynak_farklari(ref_tablolar[tablo], tablolar[tablo])
        oneriler = kategori_onerileri(veri["uzun"], tablolar["kategori_siralamasi"])
        tablolar = {"kategori_onerileri": oneriler, **tablolar}
        tablolar["skor_dogrulamasi"] = skor_dogrulamasi(veri["uzun"], minimum, katsayi, tolerans)
        oneriler.to_csv(cikti / "kategori_onerileri.csv", index=False, encoding="utf-8-sig")
        (cikti / "veri_kalitesi.csv").unlink()
        if grafik:
            grafikleri_uret(veri, tablolar, cikti, detay, maksimum, tolerans)
        raporu_yaz(veri, tablolar, cikti, minimum, katsayi, kaynak.name)
        if excel:
            try:
                import openpyxl
            except ImportError:
                mesaj = "openpyxl yok: Excel atlandı; öneri CSV dosyası ve rapor hazır."
                meta["uyarilar"].append(mesaj)
                warnings.warn(mesaj)
            else:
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
        dosyalar = [yol.relative_to(cikti) for yol in cikti.rglob("*") if yol.is_file()]
        for ad in dosyalar:
            if (hedef / ad).resolve() in girdiler:
                raise ValueError(f"Çıktı yolu girdi dosyasıyla aynı: {hedef / ad}")
        for ad in dosyalar:
            (hedef / ad).parent.mkdir(exist_ok=True)
            (cikti / ad).replace(hedef / ad)

        # Önceki çalıştırmada üretilmiş isteğe bağlı sonuçları temizle.
        eski = [hedef / ad for ad in ("kaynak_farklari.csv", "analiz_tablolari.xlsx", "okuma_hatalari.csv")]
        eski.extend(hedef / f"{ad}.csv" for ad, tablo in tablolar.items() if isinstance(tablo, pd.DataFrame))
        eski.extend(hedef / ad for ad in ("ham_olcumler.csv", "veri_kalitesi.csv"))
        grafikler = hedef / "grafikler"
        for ad in ("01_genel_kesif", "02_kapsam_medyan_skor", "03_kategori_birincilikleri",
                   "04_grup_medyanlari", "05_skor_dagilimi_ve_farklar", "06_genel_ecdf"):
            eski.append(grafikler / f"{ad}.png")
        for desen in ("urun_*_", "grup_*_"):
            desen += "[0-9a-f]" * 8 + ".png"
            eski.extend(grafikler.glob(desen))
        for yol in eski:
            if yol.relative_to(hedef) not in dosyalar and yol.resolve() not in girdiler:
                yol.unlink(missing_ok=True)
        if grafikler.is_dir() and not any(grafikler.iterdir()):
            grafikler.rmdir()
    print(
        f"Tamamlandı: {len(veri['uzun'])} ölçüm; {len(tablolar['urun_karar_ozeti'])} ürün.\nRapor: {hedef / 'Rapor.md'}"
    )
    return dict(cikti_klasoru=hedef, veri=veri, tablolar=tablolar, kayit=meta)
