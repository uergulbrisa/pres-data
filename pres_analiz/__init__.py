"""Pres ölçümlerini analiz etmek için ortak Python arayüzü."""

from pathlib import Path

from .calistir import analizi_calistir

ORNEK_CSV = Path(__file__).resolve().parent.parent / "veri" / "temiz_ara_tablo.csv"

__all__ = ["ORNEK_CSV", "analizi_calistir"]
