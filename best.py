"""Önceki çalıştırma ve içe aktarma yolu için uyumluluk."""

from pres_analiz import analizi_calistir
from pres_analiz.__main__ import main
from pres_analiz.grafikler import grafikleri_uret
from pres_analiz.istatistik import gelismis_istatistik_hesapla, karsilastirmalari_hazirla
from pres_analiz.rapor import raporu_yaz
from pres_analiz.veri import guvenli_dosya_adi, listeyi_ayristir, stringi_listeye_cevir, veriyi_hazirla


__all__ = [
    "analizi_calistir",
    "grafikleri_uret",
    "gelismis_istatistik_hesapla",
    "karsilastirmalari_hazirla",
    "raporu_yaz",
    "guvenli_dosya_adi",
    "listeyi_ayristir",
    "stringi_listeye_cevir",
    "veriyi_hazirla",
]


if __name__ == "__main__":
    main()
