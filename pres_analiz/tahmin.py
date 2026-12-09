"""Makine–ürün içinde dosya merkezli skor için kategoriye göre medyan regresyonu."""
import numpy as np

from .istatistik import VARSAYILAN_IQR_AGIRLIGI


def _skorlar(grup, kategoriler):
    uygun = {c["kategori"]: c for c in grup["hucreler"] if c["sira"] is not None}
    return [uygun[k]["medyan"] + VARSAYILAN_IQR_AGIRLIGI * uygun[k]["iqr"] for k in kategoriler]


def _adaylar(degerler, yon):
    hedef = np.min(degerler) if yon == "ilk" else np.max(degerler)
    return np.abs(degerler - hedef) <= 1e-9


def _kayip(test, adaylar, yon):
    # Eşit tahminlerde adayların her birine aynı ağırlık verilir.
    secim = test[:, adaylar].mean(axis=1)
    if yon == "ilk":
        return np.maximum(0, secim - test.min(axis=1))
    return np.maximum(0, test.max(axis=1) - secim)


def kategori_tahmini(gecmis, secilen):
    """Geçmiş daha önce kaynak ve ölçüm imzasına göre tekilleştirilmiştir."""
    kategoriler = sorted(c["kategori"] for c in secilen["hucreler"] if c["sira"] is not None)
    if len(gecmis) < 3 or len(kategoriler) < 2:
        return []
    # İmzaya göre sıralama doğrulama bölümlerini yükleme sırasından bağımsız kılar.
    gruplar = sorted(gecmis, key=lambda g: g["imza"])
    skor = np.array([_skorlar(g, kategoriler) for g in gruplar], dtype=float)
    fark = skor - np.median(skor, axis=1, keepdims=True)
    tahmin = np.median(fark, axis=0)
    gozlem = np.array(_skorlar(secilen, kategoriler))
    sonuc = []
    siralar = []
    for grup in gruplar:
        sira = {c["kategori"]: c["sira"] for c in grup["hucreler"]}
        siralar.append([sira[k] for k in kategoriler])
    siralar = np.asarray(siralar)
    for yon in ("ilk", "son"):
        aday = _adaylar(tahmin, yon)
        kayip, temel = [], []
        if len(gruplar) >= 5:
            uc = siralar.min(axis=1) if yon == "ilk" else siralar.max(axis=1)
            oylar = siralar == uc[:, None]
            oylar &= oylar.sum(axis=1, keepdims=True) == 1
            for bolum in range(5):
                test = np.arange(len(gruplar)) % 5 == bolum
                egitim = fark[~test]
                model = _adaylar(np.median(egitim, axis=0), yon)
                sayim = oylar[~test].sum(axis=0)
                kayip.extend(_kayip(fark[test], model, yon))
                temel.extend(_kayip(fark[test], sayim == sayim.max(), yon))
        sonuc.append(dict(yon=yon, aday=[k for k, sec in zip(kategoriler, aday) if sec],
                          gozlenen=[k for k, sec in zip(kategoriler, _adaylar(gozlem, yon)) if sec],
                          dosya=len(gruplar), sinanan=len(kayip),
                          model_farki=float(np.mean(kayip)) if kayip else None,
                          siklik_farki=float(np.mean(temel)) if temel else None))
    return sonuc
