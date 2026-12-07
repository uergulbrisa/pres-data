# Pres ölçüm analizi

Makine ve ürün bazında C1–C4 ayarlarının D ölçümlerini karşılaştırır. Her çalışma genel kategori sıralamasını, makine ve ürün bazındaki değişimi, her makine–ürün çifti için en iyi ve en kötü uygun seçenekleri üretir.

**Örnek sonuçları inceleyin:** [Grafikli yorumlama rehberi](raporlar/ornek-analiz/README.md) · [Tam rapor](raporlar/ornek-analiz/Rapor.md) · [Excel tabloları](raporlar/ornek-analiz/analiz_tablolari.xlsx)

## Çalıştırma

Depo kökünde Python 3.13 ile sanal ortam oluşturun ve etkinleştirin. Linux ve macOS için `source .venv/bin/activate`, Windows PowerShell için `.\.venv\Scripts\Activate.ps1` kullanılır.

```sh
python -m venv .venv
# Ortamı etkinleştirdikten sonra
python -m pip install -r requirements.txt
python -m pres_analiz
```

Son komut örnek veriyi işler. Kendi kaynağınız için yalnız CSV yolunu verin. Boşluk içeren yolları tırnak içine alın.

```sh
python -m pres_analiz "veri/vardiya_02.csv"
python -m pres_analiz "veri/vardiya_02.csv" --referans "veri/vardiya_01.csv"
```

`--grafiksiz` grafik üretimini kapatır. `--ayirac ";"` noktalı virgülle ayrılan dosyaları okur. Etkileşimli kullanım için aynı ortama `jupyterlab` kurup depo kökünde [best.ipynb](best.ipynb) dosyasını açın. `CSV_DOSYA_ADI` alanına yolu yazıp tüm hücreleri çalıştırın. Eski `python best.py` komutu da aynı analizi açar.

## Tarihli saha CSV’si

[pres_analiz/ayarlar.py](pres_analiz/ayarlar.py) dosyasındaki `CSV_SUTUNLARI` sözlüğünde sağdaki beş değeri CSV başlıklarınıza göre düzenleyin. Komut satırı, Python ve notebook bu eşleştirmeyi otomatik kullanır. Sütun sırası serbesttir. Her satır bir makine, ürün ve kategori için bir ölçüm içerir. Tarih ham ölçüm ve kalite tablolarında kaynak biçiminde saklanır. Veri gelmeyen günler için satır eklenmez.

```sh
python -m pres_analiz "veri/uretim.csv"
```

## Girdi sözleşmesi

- **Saha biçimi** her satırda bir ölçüm taşır. Başlıklar `MAKINE_KODU,URUN_KODU,C,D` şeklindedir. Örnek satır `M01,U04,C2,12.5`. Kategoriler C1–C4, D sonlu bir sayıdır. Eksik D kalite kaydına geçer.
- **Liste biçimi** her satırda bir makine–ürün çifti ve `tum_degerler_C1` gibi sütunlar taşır. Ölçümler örneğin `"[12,15,12]"` biçiminde yazılır. İsteğe bağlı `adet_C1` alanı bildirilen adedi kontrol eder. Kategoriler başlıklardan okunur.
- UTF-8 veya UTF-8 BOM ve noktalı ondalık kullanın. Kimlikler metin olarak korunur. Aynı çifte ait satırların ölçümleri bir arada değerlendirilir. Bozuk ölçüm veya eksik kimlik çalışmayı durdurur. Bildirilen adet farkında ölçülen değerler kullanılır ve uyuşmazlık kaydedilir.

## Raporu okuma

Her çalışma sonuçları doğrudan `analiz_ciktilari/` içine yazar ve önceki sonuçları günceller. İlk olarak `analiz_ciktilari/Rapor.md` dosyasını açın.

| Soru | Çıktı |
|---|---|
| Genel olarak ve her makine, ürün veya çiftte C sırası nasıl? | `kategori_siralamasi.csv` |
| Bu ürün için en iyi ve en kötü makine–C seçeneği hangisi? | `urun_karar_ozeti.csv` |
| Aynı ürün ve C altında makineler nasıl farklılaşıyor? | `makineler_arasi_farklar.csv` |
| İki dosyada aynı makine–ürün–C için D nasıl değişti? | `--referans` ile `kaynak_farklari.csv`. Fark güncel eksi referanstır. Karşılaştırma için iki dosyada da aynı D birimi ve kod tanımları kullanılmalıdır. |
| Hangi ölçümler hesaba girdi? | `ham_olcumler.csv`, `veri_kalitesi.csv` |

Düşük skor tercih edilir. Varsayılan skor **0,20 × Q10 + 0,40 × Q25 + 0,25 × Q75 + 0,15 × P90** olarak hesaplanır. Medyan tipik D değerini, IQR orta %50’nin genişliğini, P90 yüksek D kuyruğunu açıklar. Eşit skorlu adaylar aynı sırayı paylaşır. Üçten az ölçüm içeren hücreler görünür ve sıra almaz. Genel sonuç üretim karışımından etkilenir. Zaman damgası ve parti sırası olmadan yayılım yalnız gözlenen dağılımı tanımlar.

## Depo düzeni

| Konum | İçerik |
|---|---|
| `pres_analiz/` | CSV doğrulama, istatistik, kaynak karşılaştırması, grafik, rapor ve çalıştırma modülleri |
| `veri/` | Örnek CSV ve yerel saha girdileri. Yeni girdiler varsayılan olarak Git dışında kalır. |
| `tests/` | Veri bütünlüğü, sıralama ve uçtan uca regresyonlar |
| `deneyler/` | Numaralı deneyler, kullandıkları veri ve bulgular |
| `belgeler/`, `arsiv/` | Yöntem ve geçmiş çalışma notları, eski notebook sürümleri ve tarihli referans çıktıları |

Test komutu `python -m unittest discover -s tests -v`. [Deney dizini](deneyler/README.md) · [Yöntem raporu](belgeler/Analiz_Yontem_ve_On_Inceleme_Raporu.md)
