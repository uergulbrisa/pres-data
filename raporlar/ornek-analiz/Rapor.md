# Ürün–makine–C sıralaması

Kaynak: `temiz_ara_tablo_460ed683_20261204_200523_469250_860284`. 32 kaynak satırı; 1456 sayısal ölçüm.

**EN İYİ = EN DÜŞÜK SKOR. EN KÖTÜ = EN YÜKSEK SKOR. Sıra 1 en düşük skora aittir.** Skor bir istatistiksel güven veya zaman içi kararlılık ölçüsü değildir. Makine/parti/ayar etkileri nedensel olarak ayrılmamıştır.

Asgarî adet: 3. Eşik altındaki ölçümler korunur, aday sırası verilmez. Eşit skorlarda adaylar birlikte gösterilir. Tek uygun seçenek varsa karşılaştırmalı kazanan sayılmaz.

Skor = 0.20 Q10 + 0.40 Q25 + 0.40 Medyan + 1 × [0.25(Q75−Medyan) + 0.15(P90−Medyan)]. Katsayı 1 iken medyan terimi sadeleşir. Tam hassasiyetle sıralanır; tabloda gösterim yuvarlanır.

İki ayrı makine sorusu: Her makinenin en iyi mevcut C’siyle karşılaştırma, ayar seçimine izin verir. Ortak-C tablosu ise bütün makinelerde adet eşiğini sağlayan aynı C kümesini eşit ağırlıkla kullanır. Bu ortalama skor, gözlenen ortak kapsamın betimsel özetidir; gerçek üretim karışımı değildir.

## Veri kalitesi

- Eksik hücre: 6; boş liste: 12.
- Liste içindeki açık eksik eleman: 0; korunmuş gerçek sıfır: 2.
- Bildirilen adet uyuşmazlığı: 1; geçersiz adet: 0.
Adetler kullanılabilir sayısal ölçümleri sayar. Kaynak adetleri değiştirilmez. Tam kayıt `veri_kalitesi.csv` dosyasındadır.

## Ürün başına en iyi ve en kötü (yalnız skor)

| urun | en_iyi_aday | en_iyi_skor | en_kotu_aday | en_kotu_skor | siralanan_aday |
|---|---|---|---|---|---|
| U01 | M01 / C2 | 39.858 | M02 / C4 | 95.720 | 12 |
| U02 | M01 / C2 | 66.250 | M03 / C4 | 114.165 | 15 |
| U03 | M07 / C2 | 31.060 | M02 / C4 | 85.200 | 8 |
| U04 | M01 / C2 | 85.950 | M01 / C3 | 125.188 | 10 |
| U05 | M08 / C2 | 61.590 | M04 / C4 | 108.210 | 14 |
| U06 | M07 / C2 | 77.725 | M07 / C4 | 119.660 | 9 |
| U07 | M06 / C2 | 51.170 | M06 / C4 | 91.940 | 10 |
| U08 | M07 / C2 | 62.853 | M05 / C3 | 99.000 | 11 |
| U09 | M03 / C2 | 33.795 | M05 / C3 | 84.570 | 10 |
| U10 | M08 / C2 | 81.373 | M04 / C4 | 113.665 | 11 |

## D ölçümü ve kategori performansı

| kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|
| C2 | 1 | 419 | 73.000 | 34.500 | 100.000 | 65.550 |
| C1 | 2 | 341 | 87.000 | 45.000 | 126.000 | 81.800 |
| C4 | 3 | 376 | 97.000 | 41.250 | 138.000 | 94.000 |
| C3 | 4 | 320 | 104.000 | 51.000 | 146.000 | 96.730 |

Medyan tipik D düzeyini, IQR ortadaki ölçümlerin yayılımını, P90 üst kuyruğu gösterir. Genel sırada çok ölçülen makine ve ürünlerin ağırlığı daha fazladır. Makine, ürün ve çift sıralamaları kategori_siralamasi.csv içindedir.

- C1, en az iki uygun kategori bulunan 32 çiftin 1 tanesinde ilk sırayı aldı (eşit birincilikler dahil).
- C2, en az iki uygun kategori bulunan 32 çiftin 30 tanesinde ilk sırayı aldı (eşit birincilikler dahil).
- C3, en az iki uygun kategori bulunan 32 çiftin 1 tanesinde ilk sırayı aldı (eşit birincilikler dahil).

## Ürün U01

**U01:** en düşük skorlu seçenek(ler) M01 / C2; skor 39.858. En yüksek skorlu seçenek(ler) M02 / C4; skor 95.720. İlk adayın medyanı 43.00, IQR'si 16.50, P90'ı 57.60, n=18. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M01 | C2 | 1 | 18 | 43.000 | 16.500 | 57.600 | 39.858 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M05 | C2 | 2 | 3 | 50.000 | 6.000 | 55.600 | 49.915 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M02 | C3 | 3 | 4 | 58.000 | 28.750 | 81.400 | 53.125 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C1 | 4 | 26 | 59.000 | 31.250 | 94.000 | 55.625 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C2 | 5 | 12 | 50.500 | 19.750 | 70.800 | 55.635 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C1 | 6 | 15 | 75.000 | 18.500 | 94.200 | 66.760 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C4 | 7 | 15 | 73.000 | 23.500 | 108.000 | 69.715 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C1 | 8 | 8 | 70.500 | 53.500 | 110.600 | 69.950 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C4 | 9 | 12 | 72.500 | 21.750 | 99.900 | 73.080 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C3 | 10 | 12 | 83.000 | 35.250 | 111.900 | 81.900 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C3 | 11 | 8 | 93.500 | 48.000 | 123.800 | 84.560 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C4 | 12 | 5 | 95.000 | 32.000 | 123.200 | 95.720 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M01 | 1 | 26 | 59.000 | 31.250 | 94.000 | 55.625 |
| C1 | M05 | 2 | 15 | 75.000 | 18.500 | 94.200 | 66.760 |
| C1 | M02 | 3 | 8 | 70.500 | 53.500 | 110.600 | 69.950 |
| C2 | M01 | 1 | 18 | 43.000 | 16.500 | 57.600 | 39.858 |
| C2 | M05 | 2 | 3 | 50.000 | 6.000 | 55.600 | 49.915 |
| C2 | M02 | 3 | 12 | 50.500 | 19.750 | 70.800 | 55.635 |
| C3 | M02 | 1 | 4 | 58.000 | 28.750 | 81.400 | 53.125 |
| C3 | M01 | 2 | 12 | 83.000 | 35.250 | 111.900 | 81.900 |
| C3 | M05 | 3 | 8 | 93.500 | 48.000 | 123.800 | 84.560 |
| C4 | M01 | 1 | 15 | 73.000 | 23.500 | 108.000 | 69.715 |
| C4 | M05 | 2 | 12 | 72.500 | 21.750 | 99.900 | 73.080 |
| C4 | M02 | 3 | 5 | 95.000 | 32.000 | 123.200 | 95.720 |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M01 | C1; C2; C3; C4 | 61.774 | 1 | Ortak C ile karşılaştırma |
| M05 | C1; C2; C3; C4 | 68.579 | 2 | Ortak C ile karşılaştırma |
| M02 | C1; C2; C3; C4 | 68.608 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U01, C1: M02, M01 ile karşılaştırıldığında medyan +11.50, IQR +22.25, P90 +16.60 değişiyor (B−A; n=8/26).
- U01, C1: M05, M01 ile karşılaştırıldığında medyan +16.00, IQR -12.75, P90 +0.20 değişiyor (B−A; n=15/26).
- U01, C1: M05, M02 ile karşılaştırıldığında medyan +4.50, IQR -35.00, P90 -16.40 değişiyor (B−A; n=15/8).
- U01, C2: M02, M01 ile karşılaştırıldığında medyan +7.50, IQR +3.25, P90 +13.20 değişiyor (B−A; n=12/18).
- U01, C2: M05, M01 ile karşılaştırıldığında medyan +7.00, IQR -10.50, P90 -2.00 değişiyor (B−A; n=3/18).
- U01, C2: M05, M02 ile karşılaştırıldığında medyan -0.50, IQR -13.75, P90 -15.20 değişiyor (B−A; n=3/12).
- U01, C3: M02, M01 ile karşılaştırıldığında medyan -25.00, IQR -6.50, P90 -30.50 değişiyor (B−A; n=4/12).
- U01, C3: M05, M01 ile karşılaştırıldığında medyan +10.50, IQR +12.75, P90 +11.90 değişiyor (B−A; n=8/12).
- U01, C3: M05, M02 ile karşılaştırıldığında medyan +35.50, IQR +19.25, P90 +42.40 değişiyor (B−A; n=8/4).
- U01, C4: M02, M01 ile karşılaştırıldığında medyan +22.00, IQR +8.50, P90 +15.20 değişiyor (B−A; n=5/15).
- U01, C4: M05, M01 ile karşılaştırıldığında medyan -0.50, IQR -1.75, P90 -8.10 değişiyor (B−A; n=12/15).
- U01, C4: M05, M02 ile karşılaştırıldığında medyan -22.50, IQR -10.25, P90 -23.30 değişiyor (B−A; n=12/5).

Açıklayıcı ölçüler: en düşük medyan M01 / C2; en dar IQR M05 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U01 makine ve C karşılaştırması](grafikler/urun_U01_206c951c.png)

## Ürün U02

**U02:** en düşük skorlu seçenek(ler) M01 / C2; skor 66.250. En yüksek skorlu seçenek(ler) M03 / C4; skor 114.165. İlk adayın medyanı 67.00, IQR'si 8.00, P90'ı 76.00, n=12. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M01 | C2 | 1 | 12 | 67.000 | 8.000 | 76.000 | 66.250 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M03 | C2 | 2 | 12 | 80.000 | 22.250 | 96.600 | 75.337 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C2 | 3 | 22 | 77.000 | 22.500 | 96.000 | 75.617 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C2 | 4 | 22 | 80.000 | 20.750 | 105.000 | 81.215 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C4 | 5 | 12 | 81.000 | 28.750 | 108.000 | 81.802 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C1 | 6 | 4 | 87.500 | 14.000 | 102.300 | 84.382 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C1 | 7 | 4 | 88.000 | 27.750 | 109.500 | 86.392 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C1 | 8 | 8 | 95.000 | 33.500 | 127.400 | 89.675 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C4 | 9 | 12 | 96.000 | 38.500 | 131.500 | 96.933 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C4 | 10 | 18 | 103.000 | 30.500 | 125.600 | 101.170 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C3 | 11 | 15 | 105.000 | 33.000 | 138.200 | 101.920 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C1 | 12 | 15 | 107.000 | 27.500 | 134.600 | 102.030 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C3 | 13 | 18 | 115.500 | 31.000 | 143.500 | 108.350 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C3 | 14 | 12 | 123.500 | 49.250 | 163.700 | 111.733 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C4 | 15 | 8 | 113.500 | 40.000 | 142.200 | 114.165 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M03 | 1 | 4 | 87.500 | 14.000 | 102.300 | 84.382 |
| C1 | M01 | 2 | 4 | 88.000 | 27.750 | 109.500 | 86.392 |
| C1 | M08 | 3 | 8 | 95.000 | 33.500 | 127.400 | 89.675 |
| C1 | M06 | 4 | 15 | 107.000 | 27.500 | 134.600 | 102.030 |
| C2 | M01 | 1 | 12 | 67.000 | 8.000 | 76.000 | 66.250 |
| C2 | M03 | 2 | 12 | 80.000 | 22.250 | 96.600 | 75.337 |
| C2 | M06 | 3 | 22 | 77.000 | 22.500 | 96.000 | 75.617 |
| C2 | M08 | 4 | 22 | 80.000 | 20.750 | 105.000 | 81.215 |
| C3 | M01 | 1 | 15 | 105.000 | 33.000 | 138.200 | 101.920 |
| C3 | M08 | 2 | 18 | 115.500 | 31.000 | 143.500 | 108.350 |
| C3 | M06 | 3 | 12 | 123.500 | 49.250 | 163.700 | 111.733 |
| C3 | M03 | — | 0 | — | — | — | — |
| C4 | M01 | 1 | 12 | 81.000 | 28.750 | 108.000 | 81.802 |
| C4 | M06 | 2 | 12 | 96.000 | 38.500 | 131.500 | 96.933 |
| C4 | M08 | 3 | 18 | 103.000 | 30.500 | 125.600 | 101.170 |
| C4 | M03 | 4 | 8 | 113.500 | 40.000 | 142.200 | 114.165 |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M01 | C1; C2; C4 | 78.148 | 1 | Ortak C ile karşılaştırma |
| M08 | C1; C2; C4 | 90.687 | 2 | Ortak C ile karşılaştırma |
| M03 | C1; C2; C4 | 91.295 | 3 | Ortak C ile karşılaştırma |
| M06 | C1; C2; C4 | 91.527 | 4 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U02, C1: M03, M01 ile karşılaştırıldığında medyan -0.50, IQR -13.75, P90 -7.20 değişiyor (B−A; n=4/4).
- U02, C1: M06, M01 ile karşılaştırıldığında medyan +19.00, IQR -0.25, P90 +25.10 değişiyor (B−A; n=15/4).
- U02, C1: M08, M01 ile karşılaştırıldığında medyan +7.00, IQR +5.75, P90 +17.90 değişiyor (B−A; n=8/4).
- U02, C1: M06, M03 ile karşılaştırıldığında medyan +19.50, IQR +13.50, P90 +32.30 değişiyor (B−A; n=15/4).
- U02, C1: M08, M03 ile karşılaştırıldığında medyan +7.50, IQR +19.50, P90 +25.10 değişiyor (B−A; n=8/4).
- U02, C1: M08, M06 ile karşılaştırıldığında medyan -12.00, IQR +6.00, P90 -7.20 değişiyor (B−A; n=8/15).
- U02, C2: M03, M01 ile karşılaştırıldığında medyan +13.00, IQR +14.25, P90 +20.60 değişiyor (B−A; n=12/12).
- U02, C2: M06, M01 ile karşılaştırıldığında medyan +10.00, IQR +14.50, P90 +20.00 değişiyor (B−A; n=22/12).
- U02, C2: M08, M01 ile karşılaştırıldığında medyan +13.00, IQR +12.75, P90 +29.00 değişiyor (B−A; n=22/12).
- U02, C2: M06, M03 ile karşılaştırıldığında medyan -3.00, IQR +0.25, P90 -0.60 değişiyor (B−A; n=22/12).
- U02, C2: M08, M03 ile karşılaştırıldığında medyan +0.00, IQR -1.50, P90 +8.40 değişiyor (B−A; n=22/12).
- U02, C2: M08, M06 ile karşılaştırıldığında medyan +3.00, IQR -1.75, P90 +9.00 değişiyor (B−A; n=22/22).
- U02, C3: M06, M01 ile karşılaştırıldığında medyan +18.50, IQR +16.25, P90 +25.50 değişiyor (B−A; n=12/15).
- U02, C3: M08, M01 ile karşılaştırıldığında medyan +10.50, IQR -2.00, P90 +5.30 değişiyor (B−A; n=18/15).
- U02, C3: M08, M06 ile karşılaştırıldığında medyan -8.00, IQR -18.25, P90 -20.20 değişiyor (B−A; n=18/12).
- U02, C4: M03, M01 ile karşılaştırıldığında medyan +32.50, IQR +11.25, P90 +34.20 değişiyor (B−A; n=8/12).
- U02, C4: M06, M01 ile karşılaştırıldığında medyan +15.00, IQR +9.75, P90 +23.50 değişiyor (B−A; n=12/12).
- U02, C4: M08, M01 ile karşılaştırıldığında medyan +22.00, IQR +1.75, P90 +17.60 değişiyor (B−A; n=18/12).
- U02, C4: M06, M03 ile karşılaştırıldığında medyan -17.50, IQR -1.50, P90 -10.70 değişiyor (B−A; n=12/8).
- U02, C4: M08, M03 ile karşılaştırıldığında medyan -10.50, IQR -9.50, P90 -16.60 değişiyor (B−A; n=18/8).
- U02, C4: M08, M06 ile karşılaştırıldığında medyan +7.00, IQR -8.00, P90 -5.90 değişiyor (B−A; n=18/12).

Açıklayıcı ölçüler: en düşük medyan M01 / C2; en dar IQR M01 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U02 makine ve C karşılaştırması](grafikler/urun_U02_bb3383ce.png)

## Ürün U03

**U03:** en düşük skorlu seçenek(ler) M07 / C2; skor 31.060. En yüksek skorlu seçenek(ler) M02 / C4; skor 85.200. İlk adayın medyanı 31.00, IQR'si 14.75, P90'ı 54.40, n=12. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M07 | C2 | 1 | 12 | 31.000 | 14.750 | 54.400 | 31.060 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M03 | C2 | 2 | 22 | 34.500 | 20.000 | 47.900 | 31.798 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M02 | C2 | 3 | 12 | 43.500 | 24.000 | 62.900 | 45.980 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C1 | 4 | 12 | 51.000 | 32.500 | 80.100 | 52.328 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C1 | 5 | 18 | 54.000 | 34.500 | 85.500 | 57.208 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C4 | 6 | 18 | 64.500 | 27.250 | 89.000 | 59.938 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C3 | 7 | 18 | 76.500 | 46.500 | 114.800 | 71.503 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C4 | 8 | 8 | 80.000 | 32.000 | 123.600 | 85.200 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C1 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M02 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M03 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M07 | C4 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M03 | 1 | 12 | 51.000 | 32.500 | 80.100 | 52.328 |
| C1 | M07 | 2 | 18 | 54.000 | 34.500 | 85.500 | 57.208 |
| C1 | M02 | — | 0 | — | — | — | — |
| C2 | M07 | 1 | 12 | 31.000 | 14.750 | 54.400 | 31.060 |
| C2 | M03 | 2 | 22 | 34.500 | 20.000 | 47.900 | 31.798 |
| C2 | M02 | 3 | 12 | 43.500 | 24.000 | 62.900 | 45.980 |
| C3 | M07 | 1 | 18 | 76.500 | 46.500 | 114.800 | 71.503 |
| C3 | M02 | — | 0 | — | — | — | — |
| C3 | M03 | — | 0 | — | — | — | — |
| C4 | M03 | 1 | 18 | 64.500 | 27.250 | 89.000 | 59.938 |
| C4 | M02 | 2 | 8 | 80.000 | 32.000 | 123.600 | 85.200 |
| C4 | M07 | — | 0 | — | — | — | — |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M07 | C2 | 31.060 | 1 | Ortak C ile karşılaştırma |
| M03 | C2 | 31.798 | 2 | Ortak C ile karşılaştırma |
| M02 | C2 | 45.980 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U03, C1: M07, M03 ile karşılaştırıldığında medyan +3.00, IQR +2.00, P90 +5.40 değişiyor (B−A; n=18/12).
- U03, C2: M03, M02 ile karşılaştırıldığında medyan -9.00, IQR -4.00, P90 -15.00 değişiyor (B−A; n=22/12).
- U03, C2: M07, M02 ile karşılaştırıldığında medyan -12.50, IQR -9.25, P90 -8.50 değişiyor (B−A; n=12/12).
- U03, C2: M07, M03 ile karşılaştırıldığında medyan -3.50, IQR -5.25, P90 +6.50 değişiyor (B−A; n=12/22).
- U03, C4: M03, M02 ile karşılaştırıldığında medyan -15.50, IQR -4.75, P90 -34.60 değişiyor (B−A; n=18/8).

Açıklayıcı ölçüler: en düşük medyan M07 / C2; en dar IQR M07 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U03 makine ve C karşılaştırması](grafikler/urun_U03_edf79713.png)

## Ürün U04

**U04:** en düşük skorlu seçenek(ler) M01 / C2; skor 85.950. En yüksek skorlu seçenek(ler) M01 / C3; skor 125.188. İlk adayın medyanı 95.00, IQR'si 24.75, P90'ı 104.70, n=12. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M01 | C2 | 1 | 12 | 95.000 | 24.750 | 104.700 | 85.950 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M06 | C2 | 2 | 18 | 99.500 | 13.250 | 108.500 | 96.868 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M04 | C2 | 3 | 15 | 98.000 | 20.000 | 122.400 | 96.935 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M01 | C1 | 4 | 15 | 112.000 | 15.000 | 122.600 | 100.525 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C1 | 5 | 5 | 118.000 | 30.000 | 145.200 | 103.740 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C1 | 6 | 18 | 103.000 | 37.000 | 152.700 | 107.120 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C4 | 7 | 22 | 117.000 | 37.750 | 147.300 | 112.093 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C4 | 8 | 15 | 127.000 | 35.500 | 158.200 | 112.270 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C4 | 9 | 22 | 126.500 | 43.250 | 165.400 | 115.020 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C3 | 10 | 26 | 125.000 | 31.750 | 157.000 | 125.188 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M06 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M01 | 1 | 15 | 112.000 | 15.000 | 122.600 | 100.525 |
| C1 | M06 | 2 | 5 | 118.000 | 30.000 | 145.200 | 103.740 |
| C1 | M04 | 3 | 18 | 103.000 | 37.000 | 152.700 | 107.120 |
| C2 | M01 | 1 | 12 | 95.000 | 24.750 | 104.700 | 85.950 |
| C2 | M06 | 2 | 18 | 99.500 | 13.250 | 108.500 | 96.868 |
| C2 | M04 | 3 | 15 | 98.000 | 20.000 | 122.400 | 96.935 |
| C3 | M01 | 1 | 26 | 125.000 | 31.750 | 157.000 | 125.188 |
| C3 | M04 | — | 0 | — | — | — | — |
| C3 | M06 | — | 0 | — | — | — | — |
| C4 | M01 | 1 | 22 | 117.000 | 37.750 | 147.300 | 112.093 |
| C4 | M06 | 2 | 15 | 127.000 | 35.500 | 158.200 | 112.270 |
| C4 | M04 | 3 | 22 | 126.500 | 43.250 | 165.400 | 115.020 |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M01 | C1; C2; C4 | 99.523 | 1 | Ortak C ile karşılaştırma |
| M06 | C1; C2; C4 | 104.293 | 2 | Ortak C ile karşılaştırma |
| M04 | C1; C2; C4 | 106.358 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U04, C1: M04, M01 ile karşılaştırıldığında medyan -9.00, IQR +22.00, P90 +30.10 değişiyor (B−A; n=18/15).
- U04, C1: M06, M01 ile karşılaştırıldığında medyan +6.00, IQR +15.00, P90 +22.60 değişiyor (B−A; n=5/15).
- U04, C1: M06, M04 ile karşılaştırıldığında medyan +15.00, IQR -7.00, P90 -7.50 değişiyor (B−A; n=5/18).
- U04, C2: M04, M01 ile karşılaştırıldığında medyan +3.00, IQR -4.75, P90 +17.70 değişiyor (B−A; n=15/12).
- U04, C2: M06, M01 ile karşılaştırıldığında medyan +4.50, IQR -11.50, P90 +3.80 değişiyor (B−A; n=18/12).
- U04, C2: M06, M04 ile karşılaştırıldığında medyan +1.50, IQR -6.75, P90 -13.90 değişiyor (B−A; n=18/15).
- U04, C4: M04, M01 ile karşılaştırıldığında medyan +9.50, IQR +5.50, P90 +18.10 değişiyor (B−A; n=22/22).
- U04, C4: M06, M01 ile karşılaştırıldığında medyan +10.00, IQR -2.25, P90 +10.90 değişiyor (B−A; n=15/22).
- U04, C4: M06, M04 ile karşılaştırıldığında medyan +0.50, IQR -7.75, P90 -7.20 değişiyor (B−A; n=15/22).

Açıklayıcı ölçüler: en düşük medyan M01 / C2; en dar IQR M06 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U04 makine ve C karşılaştırması](grafikler/urun_U04_cdac8e4a.png)

## Ürün U05

**U05:** en düşük skorlu seçenek(ler) M08 / C2; skor 61.590. En yüksek skorlu seçenek(ler) M04 / C4; skor 108.210. İlk adayın medyanı 61.00, IQR'si 32.00, P90'ı 85.20, n=5. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M08 | C2 | 1 | 5 | 61.000 | 32.000 | 85.200 | 61.590 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M07 | C2 | 2 | 12 | 62.500 | 18.750 | 76.800 | 62.055 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M02 | C2 | 3 | 15 | 74.000 | 11.500 | 81.800 | 70.700 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M04 | C2 | 4 | 12 | 78.500 | 15.750 | 88.000 | 73.390 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C1 | 5 | 3 | 84.000 | 31.500 | 106.400 | 78.260 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C4 | 6 | 18 | 95.000 | 33.500 | 115.600 | 83.350 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C1 | 7 | 15 | 91.000 | 19.000 | 112.200 | 86.475 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C1 | 8 | 26 | 91.500 | 23.250 | 123.500 | 88.800 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C4 | 9 | 22 | 95.500 | 24.500 | 113.800 | 91.338 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C4 | 10 | 12 | 98.000 | 38.250 | 134.000 | 100.828 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C3 | 11 | 15 | 116.000 | 53.000 | 143.200 | 101.885 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C3 | 12 | 15 | 117.000 | 44.500 | 144.000 | 103.665 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C3 | 13 | 12 | 112.000 | 26.000 | 150.500 | 105.418 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C4 | 14 | 5 | 110.000 | 19.000 | 125.400 | 108.210 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M07 | C1 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M02 | 1 | 3 | 84.000 | 31.500 | 106.400 | 78.260 |
| C1 | M04 | 2 | 15 | 91.000 | 19.000 | 112.200 | 86.475 |
| C1 | M08 | 3 | 26 | 91.500 | 23.250 | 123.500 | 88.800 |
| C1 | M07 | — | 0 | — | — | — | — |
| C2 | M08 | 1 | 5 | 61.000 | 32.000 | 85.200 | 61.590 |
| C2 | M07 | 2 | 12 | 62.500 | 18.750 | 76.800 | 62.055 |
| C2 | M02 | 3 | 15 | 74.000 | 11.500 | 81.800 | 70.700 |
| C2 | M04 | 4 | 12 | 78.500 | 15.750 | 88.000 | 73.390 |
| C3 | M08 | 1 | 15 | 116.000 | 53.000 | 143.200 | 101.885 |
| C3 | M07 | 2 | 15 | 117.000 | 44.500 | 144.000 | 103.665 |
| C3 | M02 | 3 | 12 | 112.000 | 26.000 | 150.500 | 105.418 |
| C3 | M04 | — | 0 | — | — | — | — |
| C4 | M08 | 1 | 18 | 95.000 | 33.500 | 115.600 | 83.350 |
| C4 | M07 | 2 | 22 | 95.500 | 24.500 | 113.800 | 91.338 |
| C4 | M02 | 3 | 12 | 98.000 | 38.250 | 134.000 | 100.828 |
| C4 | M04 | 4 | 5 | 110.000 | 19.000 | 125.400 | 108.210 |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M08 | C2; C4 | 72.470 | 1 | Ortak C ile karşılaştırma |
| M07 | C2; C4 | 76.696 | 2 | Ortak C ile karşılaştırma |
| M02 | C2; C4 | 85.764 | 3 | Ortak C ile karşılaştırma |
| M04 | C2; C4 | 90.800 | 4 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U05, C1: M04, M02 ile karşılaştırıldığında medyan +7.00, IQR -12.50, P90 +5.80 değişiyor (B−A; n=15/3).
- U05, C1: M08, M02 ile karşılaştırıldığında medyan +7.50, IQR -8.25, P90 +17.10 değişiyor (B−A; n=26/3).
- U05, C1: M08, M04 ile karşılaştırıldığında medyan +0.50, IQR +4.25, P90 +11.30 değişiyor (B−A; n=26/15).
- U05, C2: M04, M02 ile karşılaştırıldığında medyan +4.50, IQR +4.25, P90 +6.20 değişiyor (B−A; n=12/15).
- U05, C2: M07, M02 ile karşılaştırıldığında medyan -11.50, IQR +7.25, P90 -5.00 değişiyor (B−A; n=12/15).
- U05, C2: M08, M02 ile karşılaştırıldığında medyan -13.00, IQR +20.50, P90 +3.40 değişiyor (B−A; n=5/15).
- U05, C2: M07, M04 ile karşılaştırıldığında medyan -16.00, IQR +3.00, P90 -11.20 değişiyor (B−A; n=12/12).
- U05, C2: M08, M04 ile karşılaştırıldığında medyan -17.50, IQR +16.25, P90 -2.80 değişiyor (B−A; n=5/12).
- U05, C2: M08, M07 ile karşılaştırıldığında medyan -1.50, IQR +13.25, P90 +8.40 değişiyor (B−A; n=5/12).
- U05, C3: M07, M02 ile karşılaştırıldığında medyan +5.00, IQR +18.50, P90 -6.50 değişiyor (B−A; n=15/12).
- U05, C3: M08, M02 ile karşılaştırıldığında medyan +4.00, IQR +27.00, P90 -7.30 değişiyor (B−A; n=15/12).
- U05, C3: M08, M07 ile karşılaştırıldığında medyan -1.00, IQR +8.50, P90 -0.80 değişiyor (B−A; n=15/15).
- U05, C4: M04, M02 ile karşılaştırıldığında medyan +12.00, IQR -19.25, P90 -8.60 değişiyor (B−A; n=5/12).
- U05, C4: M07, M02 ile karşılaştırıldığında medyan -2.50, IQR -13.75, P90 -20.20 değişiyor (B−A; n=22/12).
- U05, C4: M08, M02 ile karşılaştırıldığında medyan -3.00, IQR -4.75, P90 -18.40 değişiyor (B−A; n=18/12).
- U05, C4: M07, M04 ile karşılaştırıldığında medyan -14.50, IQR +5.50, P90 -11.60 değişiyor (B−A; n=22/5).
- U05, C4: M08, M04 ile karşılaştırıldığında medyan -15.00, IQR +14.50, P90 -9.80 değişiyor (B−A; n=18/5).
- U05, C4: M08, M07 ile karşılaştırıldığında medyan -0.50, IQR +9.00, P90 +1.80 değişiyor (B−A; n=18/22).

Açıklayıcı ölçüler: en düşük medyan M08 / C2; en dar IQR M02 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U05 makine ve C karşılaştırması](grafikler/urun_U05_f411462a.png)

## Ürün U06

**U06:** en düşük skorlu seçenek(ler) M07 / C2; skor 77.725. En yüksek skorlu seçenek(ler) M07 / C4; skor 119.660. İlk adayın medyanı 78.00, IQR'si 20.00, P90'ı 100.20, n=15. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M07 | C2 | 1 | 15 | 78.000 | 20.000 | 100.200 | 77.725 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M03 | C2 | 2 | 15 | 85.000 | 13.500 | 98.400 | 82.910 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M05 | C2 | 3 | 15 | 87.000 | 12.000 | 107.600 | 87.760 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M03 | C1 | 4 | 12 | 93.500 | 27.250 | 132.200 | 94.415 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C1 | 5 | 18 | 98.500 | 29.250 | 123.300 | 96.340 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C1 | 6 | 15 | 115.000 | 29.500 | 144.400 | 109.825 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C3 | 7 | 18 | 121.500 | 52.000 | 162.500 | 111.548 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C4 | 8 | 15 | 121.000 | 32.000 | 140.200 | 114.490 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C4 | 9 | 18 | 130.000 | 41.500 | 161.300 | 119.660 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C4 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M05 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M07 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M03 | 1 | 12 | 93.500 | 27.250 | 132.200 | 94.415 |
| C1 | M05 | 2 | 18 | 98.500 | 29.250 | 123.300 | 96.340 |
| C1 | M07 | 3 | 15 | 115.000 | 29.500 | 144.400 | 109.825 |
| C2 | M07 | 1 | 15 | 78.000 | 20.000 | 100.200 | 77.725 |
| C2 | M03 | 2 | 15 | 85.000 | 13.500 | 98.400 | 82.910 |
| C2 | M05 | 3 | 15 | 87.000 | 12.000 | 107.600 | 87.760 |
| C3 | M03 | 1 | 18 | 121.500 | 52.000 | 162.500 | 111.548 |
| C3 | M05 | — | 0 | — | — | — | — |
| C3 | M07 | — | 0 | — | — | — | — |
| C4 | M05 | 1 | 15 | 121.000 | 32.000 | 140.200 | 114.490 |
| C4 | M07 | 2 | 18 | 130.000 | 41.500 | 161.300 | 119.660 |
| C4 | M03 | — | 0 | — | — | — | — |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M03 | C1; C2 | 88.662 | 1 | Ortak C ile karşılaştırma |
| M05 | C1; C2 | 92.050 | 2 | Ortak C ile karşılaştırma |
| M07 | C1; C2 | 93.775 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U06, C1: M05, M03 ile karşılaştırıldığında medyan +5.00, IQR +2.00, P90 -8.90 değişiyor (B−A; n=18/12).
- U06, C1: M07, M03 ile karşılaştırıldığında medyan +21.50, IQR +2.25, P90 +12.20 değişiyor (B−A; n=15/12).
- U06, C1: M07, M05 ile karşılaştırıldığında medyan +16.50, IQR +0.25, P90 +21.10 değişiyor (B−A; n=15/18).
- U06, C2: M05, M03 ile karşılaştırıldığında medyan +2.00, IQR -1.50, P90 +9.20 değişiyor (B−A; n=15/15).
- U06, C2: M07, M03 ile karşılaştırıldığında medyan -7.00, IQR +6.50, P90 +1.80 değişiyor (B−A; n=15/15).
- U06, C2: M07, M05 ile karşılaştırıldığında medyan -9.00, IQR +8.00, P90 -7.40 değişiyor (B−A; n=15/15).
- U06, C4: M07, M05 ile karşılaştırıldığında medyan +9.00, IQR +9.50, P90 +21.10 değişiyor (B−A; n=18/15).

Açıklayıcı ölçüler: en düşük medyan M07 / C2; en dar IQR M05 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U06 makine ve C karşılaştırması](grafikler/urun_U06_1f9d383e.png)

## Ürün U07

**U07:** en düşük skorlu seçenek(ler) M06 / C2; skor 51.170. En yüksek skorlu seçenek(ler) M06 / C4; skor 91.940. İlk adayın medyanı 51.00, IQR'si 3.00, P90'ı 56.00, n=5. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M06 | C2 | 1 | 5 | 51.000 | 3.000 | 56.000 | 51.170 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M01 | C1 | 2 | 3 | 56.000 | 7.000 | 60.000 | 53.985 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C2 | 3 | 15 | 56.000 | 22.500 | 76.800 | 55.730 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C1 | 4 | 5 | 65.000 | 50.000 | 91.200 | 56.670 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C2 | 5 | 8 | 66.000 | 12.750 | 75.900 | 61.830 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C1 | 6 | 3 | 79.000 | 25.000 | 91.000 | 70.075 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C4 | 7 | 12 | 79.000 | 24.500 | 100.400 | 76.018 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M01 | C3 | 8 | 26 | 84.000 | 55.250 | 142.000 | 81.450 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C3 | 9 | 22 | 96.500 | 48.750 | 149.600 | 89.885 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C4 | 10 | 4 | 97.000 | 12.250 | 104.600 | 91.940 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M04 | C4 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M01 | 1 | 3 | 56.000 | 7.000 | 60.000 | 53.985 |
| C1 | M06 | 2 | 5 | 65.000 | 50.000 | 91.200 | 56.670 |
| C1 | M04 | 3 | 3 | 79.000 | 25.000 | 91.000 | 70.075 |
| C2 | M06 | 1 | 5 | 51.000 | 3.000 | 56.000 | 51.170 |
| C2 | M01 | 2 | 15 | 56.000 | 22.500 | 76.800 | 55.730 |
| C2 | M04 | 3 | 8 | 66.000 | 12.750 | 75.900 | 61.830 |
| C3 | M01 | 1 | 26 | 84.000 | 55.250 | 142.000 | 81.450 |
| C3 | M06 | 2 | 22 | 96.500 | 48.750 | 149.600 | 89.885 |
| C3 | M04 | — | 0 | — | — | — | — |
| C4 | M01 | 1 | 12 | 79.000 | 24.500 | 100.400 | 76.018 |
| C4 | M06 | 2 | 4 | 97.000 | 12.250 | 104.600 | 91.940 |
| C4 | M04 | — | 0 | — | — | — | — |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M06 | C1; C2 | 53.920 | 1 | Ortak C ile karşılaştırma |
| M01 | C1; C2 | 54.858 | 2 | Ortak C ile karşılaştırma |
| M04 | C1; C2 | 65.953 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U07, C1: M04, M01 ile karşılaştırıldığında medyan +23.00, IQR +18.00, P90 +31.00 değişiyor (B−A; n=3/3).
- U07, C1: M06, M01 ile karşılaştırıldığında medyan +9.00, IQR +43.00, P90 +31.20 değişiyor (B−A; n=5/3).
- U07, C1: M06, M04 ile karşılaştırıldığında medyan -14.00, IQR +25.00, P90 +0.20 değişiyor (B−A; n=5/3).
- U07, C2: M04, M01 ile karşılaştırıldığında medyan +10.00, IQR -9.75, P90 -0.90 değişiyor (B−A; n=8/15).
- U07, C2: M06, M01 ile karşılaştırıldığında medyan -5.00, IQR -19.50, P90 -20.80 değişiyor (B−A; n=5/15).
- U07, C2: M06, M04 ile karşılaştırıldığında medyan -15.00, IQR -9.75, P90 -19.90 değişiyor (B−A; n=5/8).
- U07, C3: M06, M01 ile karşılaştırıldığında medyan +12.50, IQR -6.50, P90 +7.60 değişiyor (B−A; n=22/26).
- U07, C4: M06, M01 ile karşılaştırıldığında medyan +18.00, IQR -12.25, P90 +4.20 değişiyor (B−A; n=4/12).

Açıklayıcı ölçüler: en düşük medyan M06 / C2; en dar IQR M06 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U07 makine ve C karşılaştırması](grafikler/urun_U07_0ee38a8f.png)

## Ürün U08

**U08:** en düşük skorlu seçenek(ler) M07 / C2; skor 62.853. En yüksek skorlu seçenek(ler) M05 / C3; skor 99.000. İlk adayın medyanı 67.00, IQR'si 21.75, P90'ı 84.90, n=18. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M07 | C2 | 1 | 18 | 67.000 | 21.750 | 84.900 | 62.853 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C2 | 2 | 5 | 67.000 | 18.000 | 81.400 | 68.320 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M02 | C1 | 3 | 15 | 90.000 | 41.000 | 123.000 | 74.270 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C2 | 4 | 8 | 77.500 | 16.750 | 87.300 | 74.430 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M07 | C1 | 5 | 8 | 88.500 | 36.250 | 112.900 | 79.442 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C4 | 6 | 12 | 92.500 | 23.000 | 100.600 | 81.400 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C3 | 7 | 5 | 90.000 | 8.000 | 99.400 | 86.500 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M05 | C1 | 8 | 4 | 91.000 | 37.750 | 118.600 | 87.895 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C4 | 9 | 18 | 98.500 | 30.500 | 130.300 | 95.470 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M07 | C3 | 10 | 12 | 111.500 | 32.250 | 127.800 | 95.985 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C3 | 11 | 26 | 113.000 | 44.000 | 145.000 | 99.000 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M02 | C4 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M02 | 1 | 15 | 90.000 | 41.000 | 123.000 | 74.270 |
| C1 | M07 | 2 | 8 | 88.500 | 36.250 | 112.900 | 79.442 |
| C1 | M05 | 3 | 4 | 91.000 | 37.750 | 118.600 | 87.895 |
| C2 | M07 | 1 | 18 | 67.000 | 21.750 | 84.900 | 62.853 |
| C2 | M02 | 2 | 5 | 67.000 | 18.000 | 81.400 | 68.320 |
| C2 | M05 | 3 | 8 | 77.500 | 16.750 | 87.300 | 74.430 |
| C3 | M02 | 1 | 5 | 90.000 | 8.000 | 99.400 | 86.500 |
| C3 | M07 | 2 | 12 | 111.500 | 32.250 | 127.800 | 95.985 |
| C3 | M05 | 3 | 26 | 113.000 | 44.000 | 145.000 | 99.000 |
| C4 | M07 | 1 | 12 | 92.500 | 23.000 | 100.600 | 81.400 |
| C4 | M05 | 2 | 18 | 98.500 | 30.500 | 130.300 | 95.470 |
| C4 | M02 | — | 0 | — | — | — | — |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M02 | C1; C2; C3 | 76.363 | 1 | Ortak C ile karşılaştırma |
| M07 | C1; C2; C3 | 79.427 | 2 | Ortak C ile karşılaştırma |
| M05 | C1; C2; C3 | 87.108 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U08, C1: M05, M02 ile karşılaştırıldığında medyan +1.00, IQR -3.25, P90 -4.40 değişiyor (B−A; n=4/15).
- U08, C1: M07, M02 ile karşılaştırıldığında medyan -1.50, IQR -4.75, P90 -10.10 değişiyor (B−A; n=8/15).
- U08, C1: M07, M05 ile karşılaştırıldığında medyan -2.50, IQR -1.50, P90 -5.70 değişiyor (B−A; n=8/4).
- U08, C2: M05, M02 ile karşılaştırıldığında medyan +10.50, IQR -1.25, P90 +5.90 değişiyor (B−A; n=8/5).
- U08, C2: M07, M02 ile karşılaştırıldığında medyan +0.00, IQR +3.75, P90 +3.50 değişiyor (B−A; n=18/5).
- U08, C2: M07, M05 ile karşılaştırıldığında medyan -10.50, IQR +5.00, P90 -2.40 değişiyor (B−A; n=18/8).
- U08, C3: M05, M02 ile karşılaştırıldığında medyan +23.00, IQR +36.00, P90 +45.60 değişiyor (B−A; n=26/5).
- U08, C3: M07, M02 ile karşılaştırıldığında medyan +21.50, IQR +24.25, P90 +28.40 değişiyor (B−A; n=12/5).
- U08, C3: M07, M05 ile karşılaştırıldığında medyan -1.50, IQR -11.75, P90 -17.20 değişiyor (B−A; n=12/26).
- U08, C4: M07, M05 ile karşılaştırıldığında medyan -6.00, IQR -7.50, P90 -29.70 değişiyor (B−A; n=12/18).

Açıklayıcı ölçüler: en düşük medyan M07 / C2; M02 / C2; en dar IQR M02 / C3. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U08 makine ve C karşılaştırması](grafikler/urun_U08_8df2b14b.png)

## Ürün U09

**U09:** en düşük skorlu seçenek(ler) M03 / C2; skor 33.795. En yüksek skorlu seçenek(ler) M05 / C3; skor 84.570. İlk adayın medyanı 39.50, IQR'si 16.00, P90'ı 54.90, n=12. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M03 | C2 | 1 | 12 | 39.500 | 16.000 | 54.900 | 33.795 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M08 | C2 | 2 | 4 | 36.500 | 18.250 | 45.700 | 34.008 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M05 | C2 | 3 | 3 | 45.000 | 9.500 | 50.600 | 42.395 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M03 | C4 | 4 | 12 | 58.000 | 59.500 | 103.900 | 60.288 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C4 | 5 | 5 | 79.000 | 36.000 | 96.200 | 67.520 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C1 | 6 | 15 | 68.000 | 40.000 | 102.600 | 67.765 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M03 | C3 | 7 | 15 | 76.000 | 18.000 | 82.800 | 67.970 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C1 | 8 | 3 | 85.000 | 18.500 | 89.800 | 75.310 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C4 | 9 | 15 | 84.000 | 20.000 | 103.800 | 81.245 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M05 | C3 | 10 | 3 | 85.000 | 9.000 | 93.000 | 84.570 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M05 | C1 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |
| M08 | C3 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M03 | 1 | 15 | 68.000 | 40.000 | 102.600 | 67.765 |
| C1 | M08 | 2 | 3 | 85.000 | 18.500 | 89.800 | 75.310 |
| C1 | M05 | — | 0 | — | — | — | — |
| C2 | M03 | 1 | 12 | 39.500 | 16.000 | 54.900 | 33.795 |
| C2 | M08 | 2 | 4 | 36.500 | 18.250 | 45.700 | 34.008 |
| C2 | M05 | 3 | 3 | 45.000 | 9.500 | 50.600 | 42.395 |
| C3 | M03 | 1 | 15 | 76.000 | 18.000 | 82.800 | 67.970 |
| C3 | M05 | 2 | 3 | 85.000 | 9.000 | 93.000 | 84.570 |
| C3 | M08 | — | 0 | — | — | — | — |
| C4 | M03 | 1 | 12 | 58.000 | 59.500 | 103.900 | 60.288 |
| C4 | M05 | 2 | 5 | 79.000 | 36.000 | 96.200 | 67.520 |
| C4 | M08 | 3 | 15 | 84.000 | 20.000 | 103.800 | 81.245 |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M03 | C2; C4 | 47.041 | 1 | Ortak C ile karşılaştırma |
| M05 | C2; C4 | 54.958 | 2 | Ortak C ile karşılaştırma |
| M08 | C2; C4 | 57.626 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U09, C1: M08, M03 ile karşılaştırıldığında medyan +17.00, IQR -21.50, P90 -12.80 değişiyor (B−A; n=3/15).
- U09, C2: M05, M03 ile karşılaştırıldığında medyan +5.50, IQR -6.50, P90 -4.30 değişiyor (B−A; n=3/12).
- U09, C2: M08, M03 ile karşılaştırıldığında medyan -3.00, IQR +2.25, P90 -9.20 değişiyor (B−A; n=4/12).
- U09, C2: M08, M05 ile karşılaştırıldığında medyan -8.50, IQR +8.75, P90 -4.90 değişiyor (B−A; n=4/3).
- U09, C3: M05, M03 ile karşılaştırıldığında medyan +9.00, IQR -9.00, P90 +10.20 değişiyor (B−A; n=3/15).
- U09, C4: M05, M03 ile karşılaştırıldığında medyan +21.00, IQR -23.50, P90 -7.70 değişiyor (B−A; n=5/12).
- U09, C4: M08, M03 ile karşılaştırıldığında medyan +26.00, IQR -39.50, P90 -0.10 değişiyor (B−A; n=15/12).
- U09, C4: M08, M05 ile karşılaştırıldığında medyan +5.00, IQR -16.00, P90 +7.60 değişiyor (B−A; n=15/5).

Açıklayıcı ölçüler: en düşük medyan M08 / C2; en dar IQR M05 / C3. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U09 makine ve C karşılaştırması](grafikler/urun_U09_e6c4680c.png)

## Ürün U10

**U10:** en düşük skorlu seçenek(ler) M08 / C2; skor 81.373. En yüksek skorlu seçenek(ler) M04 / C4; skor 113.665. İlk adayın medyanı 82.00, IQR'si 16.25, P90'ı 99.20, n=12. En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.

### Mevcut makine–C seçenekleri

| makine | kategori | sira | adet | medyan | iqr | p90 | istikrar_skoru | veri_durumu | pareto_durumu |
|---|---|---|---|---|---|---|---|---|---|
| M08 | C2 | 1 | 12 | 82.000 | 16.250 | 99.200 | 81.373 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M06 | C2 | 2 | 26 | 83.000 | 13.500 | 98.000 | 83.688 | Adet eşiği sağlandı | Pareto adayı / ödünleşim |
| M04 | C2 | 3 | 22 | 84.500 | 19.000 | 103.900 | 87.088 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C1 | 4 | 22 | 86.500 | 32.750 | 129.700 | 90.545 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C3 | 5 | 4 | 106.500 | 42.750 | 126.200 | 94.565 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C1 | 6 | 8 | 102.000 | 34.750 | 133.400 | 99.148 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C4 | 7 | 26 | 102.000 | 42.250 | 142.500 | 103.113 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C3 | 8 | 12 | 107.500 | 26.500 | 132.600 | 107.648 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C3 | 9 | 22 | 123.500 | 49.500 | 156.300 | 107.910 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M08 | C1 | 10 | 18 | 111.500 | 34.750 | 151.000 | 110.258 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M04 | C4 | 11 | 15 | 124.000 | 26.500 | 138.400 | 113.665 | Adet eşiği sağlandı | Başka aday üç ölçütte baskın |
| M06 | C4 | — | 0 | — | — | — | — | Veri yok | Değerlendirme dışı |

### C sabitken makineler

| kategori | makine | ayni_c_makine_sirasi | adet | medyan | iqr | p90 | istikrar_skoru |
|---|---|---|---|---|---|---|---|
| C1 | M04 | 1 | 22 | 86.500 | 32.750 | 129.700 | 90.545 |
| C1 | M06 | 2 | 8 | 102.000 | 34.750 | 133.400 | 99.148 |
| C1 | M08 | 3 | 18 | 111.500 | 34.750 | 151.000 | 110.258 |
| C2 | M08 | 1 | 12 | 82.000 | 16.250 | 99.200 | 81.373 |
| C2 | M06 | 2 | 26 | 83.000 | 13.500 | 98.000 | 83.688 |
| C2 | M04 | 3 | 22 | 84.500 | 19.000 | 103.900 | 87.088 |
| C3 | M08 | 1 | 4 | 106.500 | 42.750 | 126.200 | 94.565 |
| C3 | M06 | 2 | 12 | 107.500 | 26.500 | 132.600 | 107.648 |
| C3 | M04 | 3 | 22 | 123.500 | 49.500 | 156.300 | 107.910 |
| C4 | M08 | 1 | 26 | 102.000 | 42.250 | 142.500 | 103.113 |
| C4 | M04 | 2 | 15 | 124.000 | 26.500 | 138.400 | 113.665 |
| C4 | M06 | — | 0 | — | — | — | — |

### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)

| makine | ortak_kategoriler | ortak_c_ortalama_skor | makine_sirasi | durum |
|---|---|---|---|---|
| M04 | C1; C2; C3 | 95.181 | 1 | Ortak C ile karşılaştırma |
| M08 | C1; C2; C3 | 95.398 | 2 | Ortak C ile karşılaştırma |
| M06 | C1; C2; C3 | 96.828 | 3 | Ortak C ile karşılaştırma |

### Aynı C için ölçülmüş makine farkları

- U10, C1: M06, M04 ile karşılaştırıldığında medyan +15.50, IQR +2.00, P90 +3.70 değişiyor (B−A; n=8/22).
- U10, C1: M08, M04 ile karşılaştırıldığında medyan +25.00, IQR +2.00, P90 +21.30 değişiyor (B−A; n=18/22).
- U10, C1: M08, M06 ile karşılaştırıldığında medyan +9.50, IQR +0.00, P90 +17.60 değişiyor (B−A; n=18/8).
- U10, C2: M06, M04 ile karşılaştırıldığında medyan -1.50, IQR -5.50, P90 -5.90 değişiyor (B−A; n=26/22).
- U10, C2: M08, M04 ile karşılaştırıldığında medyan -2.50, IQR -2.75, P90 -4.70 değişiyor (B−A; n=12/22).
- U10, C2: M08, M06 ile karşılaştırıldığında medyan -1.00, IQR +2.75, P90 +1.20 değişiyor (B−A; n=12/26).
- U10, C3: M06, M04 ile karşılaştırıldığında medyan -16.00, IQR -23.00, P90 -23.70 değişiyor (B−A; n=12/22).
- U10, C3: M08, M04 ile karşılaştırıldığında medyan -17.00, IQR -6.75, P90 -30.10 değişiyor (B−A; n=4/22).
- U10, C3: M08, M06 ile karşılaştırıldığında medyan -1.00, IQR +16.25, P90 -6.40 değişiyor (B−A; n=4/12).
- U10, C4: M08, M04 ile karşılaştırıldığında medyan -22.00, IQR +15.75, P90 +4.10 değişiyor (B−A; n=26/15).

Açıklayıcı ölçüler: en düşük medyan M08 / C2; en dar IQR M06 / C2. Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.

![U10 makine ve C karşılaştırması](grafikler/urun_U10_fc763b72.png)

## İzlenebilirlik

Ham ölçümlerde kaynak CSV kayıt numarası, liste konumu, makine, ürün ve kategori korunur. Liste konumu zaman değildir. Eksiklerin yerine sıfır konmaz, uç ölçümler silinmez. Kaynak kopyası ve SHA-256, ayarlar ve sürümler `calisma_kaydi.json` içindedir. Dosya adındaki benzersiz çalışma kimliği eski sonuçların üzerine yazılmasını önler.