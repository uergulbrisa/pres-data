"""Yerel CSV eşleştirmesi varsa onu, yoksa örnek başlıkları kullan."""

try:
    from .ayarlar import CSV_SUTUNLARI
except ModuleNotFoundError as exc:
    if exc.name != __package__ + ".ayarlar":
        raise
    from .ayarlar_ornek import CSV_SUTUNLARI
