"""Komut satırından tek çalışma veya iki kaynak karşılaştırması."""

import argparse

from . import ORNEK_CSV, analizi_calistir
from .yapilandirma import CSV_SUTUNLARI


def main():
    parser = argparse.ArgumentParser(description="Makine, ürün ve C bazında pres ölçümlerini analiz eder.")
    parser.add_argument("csv", nargs="?", default=ORNEK_CSV, help="Kaynak CSV yolu")
    parser.add_argument("--referans", help="Farkları hesaplamak için aynı birimdeki referans CSV")
    parser.add_argument("--cikti", default="analiz_ciktilari", help="Çalıştırmaların yazılacağı klasör")
    parser.add_argument("--ayirac", default=",", help="CSV sütun ayracı")
    parser.add_argument("--grafiksiz", action="store_true", help="Yalnız tablo ve rapor üret")
    parser.add_argument("--saha", action="store_true", help="ayarlar.py içindeki dört CSV başlığını kullan")
    args = parser.parse_args()
    ayarlar = dict(cikti_koku=args.cikti, ayirac=args.ayirac)
    if args.saha:
        ayarlar["sutunlar"] = CSV_SUTUNLARI
    analizi_calistir(args.csv, **ayarlar, grafik=not args.grafiksiz, referans_csv=args.referans)


if __name__ == "__main__":
    main()
