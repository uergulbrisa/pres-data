# Deney 001 — Makine–ürün dağılım atlası

Soru: Her adet hücresinin arkasında hangi ölçümler var, nasıl dağılıyorlar ve kategoriler nerede ayrışıyor?

Tüm 32 gözlenen makine–ürün çifti kapsanır. Ölçümlerin birimi bilinmiyor. Grafikler betimseldir; zaman içi kararlılık veya nedensel etki göstermez.

## Okuma rehberi

- Nokta grafiğinde bütün ölçümler gösterilir. Tekrar eden değerler dikey istiflenir. Kalın çizgi Q25–Q75, elmas medyandır.
- ECDF, yatay eksendeki değere eşit veya daha düşük ölçümlerin oranıdır. Küçük n nedeniyle büyük basamaklar oluşabilir.
- Histogramda her kategorinin kendi ölçümleri yüzdeye çevrilir. Bütün çiftlerde aynı 15 aralık kullanılır; uçlar dahil tüm veri gösterilir.
- Bütün grafiklerde ölçüm ekseni aynı aralıktadır. Kategoriler örnekleme sayısına göre ağırlıklandırılıp tek sonuca indirilmez.
- Küçük örneklemde dar dağılım ve kuyruk özetleri oynaktır. IQR ve MAD dağılım genişliğidir; belirsizlik aralığı değildir.
- Tukey işareti otomatik silme veya veri hatası anlamına gelmez. Sıfırlar korunmuştur.

## Makineye göre erişim

- M01: [U01](#m01-u01), [U02](#m01-u02), [U04](#m01-u04), [U07](#m01-u07)
- M02: [U01](#m02-u01), [U03](#m02-u03), [U05](#m02-u05), [U08](#m02-u08)
- M03: [U02](#m03-u02), [U03](#m03-u03), [U06](#m03-u06), [U09](#m03-u09)
- M04: [U04](#m04-u04), [U05](#m04-u05), [U07](#m04-u07), [U10](#m04-u10)
- M05: [U01](#m05-u01), [U06](#m05-u06), [U08](#m05-u08), [U09](#m05-u09)
- M06: [U02](#m06-u02), [U04](#m06-u04), [U07](#m06-u07), [U10](#m06-u10)
- M07: [U03](#m07-u03), [U05](#m07-u05), [U06](#m07-u06), [U08](#m07-u08)
- M08: [U02](#m08-u02), [U05](#m08-u05), [U09](#m08-u09), [U10](#m08-u10)

## Ürüne göre erişim

- U01: [M01](#m01-u01), [M02](#m02-u01), [M05](#m05-u01)
- U02: [M01](#m01-u02), [M03](#m03-u02), [M06](#m06-u02), [M08](#m08-u02)
- U03: [M02](#m02-u03), [M03](#m03-u03), [M07](#m07-u03)
- U04: [M01](#m01-u04), [M04](#m04-u04), [M06](#m06-u04)
- U05: [M02](#m02-u05), [M04](#m04-u05), [M07](#m07-u05), [M08](#m08-u05)
- U06: [M03](#m03-u06), [M05](#m05-u06), [M07](#m07-u06)
- U07: [M01](#m01-u07), [M04](#m04-u07), [M06](#m06-u07)
- U08: [M02](#m02-u08), [M05](#m05-u08), [M07](#m07-u08)
- U09: [M03](#m03-u09), [M05](#m05-u09), [M08](#m08-u09)
- U10: [M04](#m04-u10), [M06](#m06-u10), [M08](#m08-u10)

## Ölçüm sayısı tablosu

| Makine | Ürün | C1 | C2 | C3 | C4 |
|---|---|---:|---:|---:|---:|
| M01 | U01 | [26](#m01-u01) | [18](#m01-u01) | [12](#m01-u01) | [15](#m01-u01) |
| M01 | U02 | [4](#m01-u02) | [12](#m01-u02) | [15](#m01-u02) | [12](#m01-u02) |
| M01 | U04 | [15](#m01-u04) | [12](#m01-u04) | [26](#m01-u04) | [22](#m01-u04) |
| M01 | U07 | [3](#m01-u07) | [15](#m01-u07) | [26](#m01-u07) | [12](#m01-u07) |
| M02 | U01 | [8](#m02-u01) | [12](#m02-u01) | [4](#m02-u01) | [5](#m02-u01) |
| M02 | U03 | [0](#m02-u03) | [12](#m02-u03) | [0](#m02-u03) | [8](#m02-u03) |
| M02 | U05 | [3](#m02-u05) | [15](#m02-u05) | [12](#m02-u05) | [12](#m02-u05) |
| M02 | U08 | [15](#m02-u08) | [5](#m02-u08) | [5](#m02-u08) | [0](#m02-u08) |
| M03 | U02 | [4](#m03-u02) | [12](#m03-u02) | [0](#m03-u02) | [8](#m03-u02) |
| M03 | U03 | [12](#m03-u03) | [22](#m03-u03) | [0](#m03-u03) | [18](#m03-u03) |
| M03 | U06 | [12](#m03-u06) | [15](#m03-u06) | [18](#m03-u06) | [0](#m03-u06) |
| M03 | U09 | [15](#m03-u09) | [12](#m03-u09) | [15](#m03-u09) | [12](#m03-u09) |
| M04 | U04 | [18](#m04-u04) | [15](#m04-u04) | [0](#m04-u04) | [22](#m04-u04) |
| M04 | U05 | [15](#m04-u05) | [12](#m04-u05) | [0](#m04-u05) | [5](#m04-u05) |
| M04 | U07 | [3](#m04-u07) | [8](#m04-u07) | [0](#m04-u07) | [0](#m04-u07) |
| M04 | U10 | [22](#m04-u10) | [22](#m04-u10) | [22](#m04-u10) | [15](#m04-u10) |
| M05 | U01 | [15](#m05-u01) | [3](#m05-u01) | [8](#m05-u01) | [12](#m05-u01) |
| M05 | U06 | [18](#m05-u06) | [15](#m05-u06) | [0](#m05-u06) | [15](#m05-u06) |
| M05 | U08 | [4](#m05-u08) | [8](#m05-u08) | [26](#m05-u08) | [18](#m05-u08) |
| M05 | U09 | [0](#m05-u09) | [3](#m05-u09) | [3](#m05-u09) | [5](#m05-u09) |
| M06 | U02 | [15](#m06-u02) | [22](#m06-u02) | [12](#m06-u02) | [12](#m06-u02) |
| M06 | U04 | [5](#m06-u04) | [18](#m06-u04) | [0](#m06-u04) | [15](#m06-u04) |
| M06 | U07 | [5](#m06-u07) | [5](#m06-u07) | [22](#m06-u07) | [4](#m06-u07) |
| M06 | U10 | [8](#m06-u10) | [26](#m06-u10) | [12](#m06-u10) | [0](#m06-u10) |
| M07 | U03 | [18](#m07-u03) | [12](#m07-u03) | [18](#m07-u03) | [0](#m07-u03) |
| M07 | U05 | [0](#m07-u05) | [12](#m07-u05) | [15](#m07-u05) | [22](#m07-u05) |
| M07 | U06 | [15](#m07-u06) | [15](#m07-u06) | [0](#m07-u06) | [18](#m07-u06) |
| M07 | U08 | [8](#m07-u08) | [18](#m07-u08) | [12](#m07-u08) | [12](#m07-u08) |
| M08 | U02 | [8](#m08-u02) | [22](#m08-u02) | [18](#m08-u02) | [18](#m08-u02) |
| M08 | U05 | [26](#m08-u05) | [5](#m08-u05) | [15](#m08-u05) | [18](#m08-u05) |
| M08 | U09 | [3](#m08-u09) | [4](#m08-u09) | [0](#m08-u09) | [15](#m08-u09) |
| M08 | U10 | [18](#m08-u10) | [12](#m08-u10) | [4](#m08-u10) | [26](#m08-u10) |

## M01 U01

![M01 U01 dağılımları](grafikler/M01_U01.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 26 | 26.0 | Dolu liste | 15,00 | 28,00 | 43,25 | 59,00 | 74,50 | 94,00 | 106,00 | 59,88 | 24,91 | 31,25 | 17,00 | 0 |
| C2 | 18 | 18 | Dolu liste | 20,00 | 27,40 | 33,25 | 43,00 | 49,75 | 57,60 | 73,00 | 42,61 | 13,07 | 16,50 | 7,00 | 0 |
| C3 | 12 | 12.0 | Dolu liste | 54,00 | 59,70 | 68,25 | 83,00 | 103,50 | 111,90 | 114,00 | 84,58 | 21,61 | 35,25 | 17,50 | 0 |
| C4 | 15 | 15.0 | Dolu liste | 0,00 | 30,20 | 64,00 | 73,00 | 87,50 | 108,00 | 115,00 | 71,07 | 31,53 | 23,50 | 10,00 | 2 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 82, 105, 59, 59, 106, 85, 53, 79, 53, 53, 71, 15, 20, 50, 39, 73, 41, 28, 103, 59, 67, 28, 51, 68, 35, 75.
  Değer × frekans: 15 × 1, 20 × 1, 28 × 2, 35 × 1, 39 × 1, 41 × 1, 50 × 1, 51 × 1, 53 × 3, 59 × 3, 67 × 1, 68 × 1, 71 × 1, 73 × 1, 75 × 1, 79 × 1, 82 × 1, 85 × 1, 103 × 1, 105 × 1, 106 × 1.
- **C2**, kaynak liste sırası: 39, 43, 39, 73, 47, 32, 59, 30, 50, 20, 28, 50, 57, 49, 45, 43, 26, 37.
  Değer × frekans: 20 × 1, 26 × 1, 28 × 1, 30 × 1, 32 × 1, 37 × 1, 39 × 2, 43 × 2, 45 × 1, 47 × 1, 49 × 1, 50 × 2, 57 × 1, 59 × 1, 73 × 1.
- **C3**, kaynak liste sırası: 91, 69, 59, 101, 114, 111, 54, 71, 92, 112, 66, 75.
  Değer × frekans: 54 × 1, 59 × 1, 66 × 1, 69 × 1, 71 × 1, 75 × 1, 91 × 1, 92 × 1, 101 × 1, 111 × 1, 112 × 1, 114 × 1.
- **C4**, kaynak liste sırası: 69, 99, 81, 53, 81, 114, 70, 115, 0, 94, 73, 63, 74, 15, 65.
  Değer × frekans: 0 × 1, 15 × 1, 53 × 1, 63 × 1, 65 × 1, 69 × 1, 70 × 1, 73 × 1, 74 × 1, 81 × 2, 94 × 1, 99 × 1, 114 × 1, 115 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M01 U02

![M01 U02 dağılımları](grafikler/M01_U02.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 4 | 4.0 | Dolu liste | 69,00 | 71,40 | 75,00 | 88,00 | 102,75 | 109,50 | 114,00 | 89,75 | 20,55 | 27,75 | 15,00 | 0 |
| C2 | 12 | 12 | Dolu liste | 52,00 | 53,00 | 65,00 | 67,00 | 73,00 | 76,00 | 77,00 | 66,92 | 8,35 | 8,00 | 5,00 | 2 |
| C3 | 15 | 15.0 | Dolu liste | 45,00 | 72,20 | 90,00 | 105,00 | 123,00 | 138,20 | 185,00 | 107,47 | 33,38 | 33,00 | 25,00 | 1 |
| C4 | 12 | 12.0 | Dolu liste | 53,00 | 66,20 | 69,50 | 81,00 | 98,25 | 108,00 | 139,00 | 85,42 | 23,18 | 28,75 | 14,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 99, 69, 77, 114.
  Değer × frekans: 69 × 1, 77 × 1, 99 × 1, 114 × 1.
- **C2**, kaynak liste sırası: 77, 62, 67, 67, 52, 76, 76, 72, 69, 52, 66, 67.
  Değer × frekans: 52 × 2, 62 × 1, 66 × 1, 67 × 3, 69 × 1, 72 × 1, 76 × 2, 77 × 1.
- **C3**, kaynak liste sırası: 80, 114, 104, 45, 105, 108, 185, 100, 116, 105, 69, 143, 130, 131, 77.
  Değer × frekans: 45 × 1, 69 × 1, 77 × 1, 80 × 1, 100 × 1, 104 × 1, 105 × 2, 108 × 1, 114 × 1, 116 × 1, 130 × 1, 131 × 1, 143 × 1, 185 × 1.
- **C4**, kaynak liste sırası: 68, 80, 99, 82, 53, 98, 66, 109, 70, 139, 74, 87.
  Değer × frekans: 53 × 1, 66 × 1, 68 × 1, 70 × 1, 74 × 1, 80 × 1, 82 × 1, 87 × 1, 98 × 1, 99 × 1, 109 × 1, 139 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M01 U04

![M01 U04 dağılımları](grafikler/M01_U04.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | Eksik | Dolu liste | 63,00 | 71,80 | 98,50 | 112,00 | 113,50 | 122,60 | 139,00 | 104,87 | 21,42 | 15,00 | 2,00 | 4 |
| C2 | 12 | 12 | Dolu liste | 71,00 | 74,10 | 75,75 | 95,00 | 100,50 | 104,70 | 106,00 | 89,50 | 13,65 | 24,75 | 10,50 | 0 |
| C3 | 26 | 26.0 | Dolu liste | 76,00 | 98,00 | 114,00 | 125,00 | 145,75 | 157,00 | 190,00 | 129,46 | 26,43 | 31,75 | 18,50 | 0 |
| C4 | 22 | 22.0 | Dolu liste | 69,00 | 84,30 | 98,00 | 117,00 | 135,75 | 147,30 | 151,00 | 116,23 | 24,39 | 37,75 | 20,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C1. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 111, 139, 63, 110, 112, 125, 73, 71, 119, 113, 112, 114, 87, 111, 113.
  Değer × frekans: 63 × 1, 71 × 1, 73 × 1, 87 × 1, 110 × 1, 111 × 2, 112 × 2, 113 × 2, 114 × 1, 119 × 1, 125 × 1, 139 × 1.
- **C2**, kaynak liste sırası: 77, 102, 106, 97, 74, 76, 71, 98, 105, 93, 100, 75.
  Değer × frekans: 71 × 1, 74 × 1, 75 × 1, 76 × 1, 77 × 1, 93 × 1, 97 × 1, 98 × 1, 100 × 1, 102 × 1, 105 × 1, 106 × 1.
- **C3**, kaynak liste sırası: 126, 149, 113, 160, 138, 190, 124, 76, 120, 90, 152, 122, 117, 117, 145, 107, 146, 154, 110, 91, 105, 144, 124, 141, 177, 128.
  Değer × frekans: 76 × 1, 90 × 1, 91 × 1, 105 × 1, 107 × 1, 110 × 1, 113 × 1, 117 × 2, 120 × 1, 122 × 1, 124 × 2, 126 × 1, 128 × 1, 138 × 1, 141 × 1, 144 × 1, 145 × 1, 146 × 1, 149 × 1, 152 × 1, 154 × 1, 160 × 1, 177 × 1, 190 × 1.
- **C4**, kaynak liste sırası: 88, 135, 141, 84, 150, 136, 94, 120, 118, 112, 135, 151, 111, 148, 139, 118, 116, 79, 69, 116, 87, 110.
  Değer × frekans: 69 × 1, 79 × 1, 84 × 1, 87 × 1, 88 × 1, 94 × 1, 110 × 1, 111 × 1, 112 × 1, 116 × 2, 118 × 2, 120 × 1, 135 × 2, 136 × 1, 139 × 1, 141 × 1, 148 × 1, 150 × 1, 151 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M01 U07

![M01 U07 dağılımları](grafikler/M01_U07.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 3 | 3.0 | Dolu liste | 47,00 | 48,80 | 51,50 | 56,00 | 58,50 | 60,00 | 61,00 | 54,67 | 7,09 | 7,00 | 5,00 | 0 |
| C2 | 15 | 15 | Dolu liste | 29,00 | 41,80 | 46,50 | 56,00 | 69,00 | 76,80 | 85,00 | 57,33 | 15,71 | 22,50 | 11,00 | 0 |
| C3 | 26 | 26.0 | Dolu liste | 22,00 | 44,00 | 57,75 | 84,00 | 113,00 | 142,00 | 161,00 | 87,73 | 38,30 | 55,25 | 29,50 | 0 |
| C4 | 12 | 12.0 | Dolu liste | 59,00 | 62,10 | 65,25 | 79,00 | 89,75 | 100,40 | 103,00 | 79,17 | 15,25 | 24,50 | 14,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C1, C2; en küçük IQR: C1. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 56, 47, 61.
  Değer × frekans: 47 × 1, 56 × 1, 61 × 1.
- **C2**, kaynak liste sırası: 85, 78, 71, 64, 52, 58, 67, 43, 46, 29, 41, 75, 47, 48, 56.
  Değer × frekans: 29 × 1, 41 × 1, 43 × 1, 46 × 1, 47 × 1, 48 × 1, 52 × 1, 56 × 1, 58 × 1, 64 × 1, 67 × 1, 71 × 1, 75 × 1, 78 × 1, 85 × 1.
- **C3**, kaynak liste sırası: 34, 98, 139, 44, 145, 63, 45, 78, 146, 85, 56, 45, 83, 22, 44, 135, 128, 82, 71, 88, 161, 99, 115, 80, 88, 107.
  Değer × frekans: 22 × 1, 34 × 1, 44 × 2, 45 × 2, 56 × 1, 63 × 1, 71 × 1, 78 × 1, 80 × 1, 82 × 1, 83 × 1, 85 × 1, 88 × 2, 98 × 1, 99 × 1, 107 × 1, 115 × 1, 128 × 1, 135 × 1, 139 × 1, 145 × 1, 146 × 1, 161 × 1.
- **C4**, kaynak liste sırası: 80, 95, 78, 88, 73, 62, 82, 101, 63, 59, 66, 103.
  Değer × frekans: 59 × 1, 62 × 1, 63 × 1, 66 × 1, 73 × 1, 78 × 1, 80 × 1, 82 × 1, 88 × 1, 95 × 1, 101 × 1, 103 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M02 U01

![M02 U01 dağılımları](grafikler/M02_U01.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 8 | 8.0 | Dolu liste | 26,00 | 35,80 | 50,50 | 70,50 | 104,00 | 110,60 | 112,00 | 73,12 | 33,56 | 53,50 | 31,00 | 0 |
| C2 | 12 | 12 | Dolu liste | 29,00 | 45,20 | 47,75 | 50,50 | 67,50 | 70,80 | 81,00 | 56,00 | 14,65 | 19,75 | 10,50 | 0 |
| C3 | 4 | 4.0 | Dolu liste | 21,00 | 29,70 | 42,75 | 58,00 | 71,50 | 81,40 | 88,00 | 56,25 | 28,19 | 28,75 | 19,00 | 0 |
| C4 | 5 | 5.0 | Dolu liste | 66,00 | 73,20 | 84,00 | 95,00 | 116,00 | 123,20 | 128,00 | 97,80 | 24,76 | 32,00 | 21,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 110, 86, 54, 26, 40, 55, 102, 112.
  Değer × frekans: 26 × 1, 40 × 1, 54 × 1, 55 × 1, 86 × 1, 102 × 1, 110 × 1, 112 × 1.
- **C2**, kaynak liste sırası: 48, 47, 67, 51, 66, 50, 45, 81, 69, 29, 48, 71.
  Değer × frekans: 29 × 1, 45 × 1, 47 × 1, 48 × 2, 50 × 1, 51 × 1, 66 × 1, 67 × 1, 69 × 1, 71 × 1, 81 × 1.
- **C3**, kaynak liste sırası: 50, 66, 88, 21.
  Değer × frekans: 21 × 1, 50 × 1, 66 × 1, 88 × 1.
- **C4**, kaynak liste sırası: 128, 95, 116, 66, 84.
  Değer × frekans: 66 × 1, 84 × 1, 95 × 1, 116 × 1, 128 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M02 U03

![M02 U03 dağılımları](grafikler/M02_U03.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 0 | Eksik | Eksik hücre | — | — | — | — | — | — | — | — | — | — | — | — |
| C2 | 12 | 12 | Dolu liste | 15,00 | 34,10 | 36,50 | 43,50 | 60,50 | 62,90 | 66,00 | 46,17 | 15,31 | 24,00 | 10,50 | 0 |
| C3 | 0 | Eksik | Eksik hücre | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 8 | 8.0 | Dolu liste | 56,00 | 65,80 | 70,00 | 80,00 | 102,00 | 123,60 | 132,00 | 88,00 | 26,26 | 32,00 | 13,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: Eksik hücre.
  Değer × frekans: Yok.
- **C2**, kaynak liste sırası: 60, 37, 35, 63, 15, 66, 40, 44, 34, 43, 62, 55.
  Değer × frekans: 15 × 1, 34 × 1, 35 × 1, 37 × 1, 40 × 1, 43 × 1, 44 × 1, 55 × 1, 60 × 1, 62 × 1, 63 × 1, 66 × 1.
- **C3**, kaynak liste sırası: Eksik hücre.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 70, 96, 81, 70, 132, 79, 56, 120.
  Değer × frekans: 56 × 1, 70 × 2, 79 × 1, 81 × 1, 96 × 1, 120 × 1, 132 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M02 U05

![M02 U05 dağılımları](grafikler/M02_U05.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 3 | 3.0 | Dolu liste | 49,00 | 56,00 | 66,50 | 84,00 | 98,00 | 106,40 | 112,00 | 81,67 | 31,56 | 31,50 | 28,00 | 0 |
| C2 | 15 | 15 | Dolu liste | 42,00 | 58,40 | 67,50 | 74,00 | 79,00 | 81,80 | 90,00 | 71,53 | 11,86 | 11,50 | 6,00 | 1 |
| C3 | 12 | 12.0 | Dolu liste | 52,00 | 62,40 | 98,25 | 112,00 | 124,25 | 150,50 | 152,00 | 108,58 | 31,31 | 26,00 | 15,50 | 2 |
| C4 | 12 | Eksik | Dolu liste | 64,00 | 81,20 | 84,50 | 98,00 | 122,75 | 134,00 | 136,00 | 103,42 | 23,37 | 38,25 | 18,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 84, 112, 49.
  Değer × frekans: 49 × 1, 84 × 1, 112 × 1.
- **C2**, kaynak liste sırası: 80, 42, 74, 77, 83, 79, 90, 79, 67, 68, 65, 73, 54, 74, 68.
  Değer × frekans: 42 × 1, 54 × 1, 65 × 1, 67 × 1, 68 × 2, 73 × 1, 74 × 2, 77 × 1, 79 × 2, 80 × 1, 83 × 1, 90 × 1.
- **C3**, kaynak liste sırası: 100, 101, 111, 113, 152, 113, 93, 52, 59, 120, 137, 152.
  Değer × frekans: 52 × 1, 59 × 1, 93 × 1, 100 × 1, 101 × 1, 111 × 1, 113 × 2, 120 × 1, 137 × 1, 152 × 2.
- **C4**, kaynak liste sırası: 96, 136, 98, 125, 122, 98, 64, 85, 135, 118, 81, 83.
  Değer × frekans: 64 × 1, 81 × 1, 83 × 1, 85 × 1, 96 × 1, 98 × 2, 118 × 1, 122 × 1, 125 × 1, 135 × 1, 136 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M02 U08

![M02 U08 dağılımları](grafikler/M02_U08.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | 15.0 | Dolu liste | 38,00 | 42,60 | 57,00 | 90,00 | 98,00 | 123,00 | 134,00 | 81,93 | 30,89 | 41,00 | 29,00 | 0 |
| C2 | 5 | 5 | Dolu liste | 59,00 | 59,80 | 61,00 | 67,00 | 79,00 | 81,40 | 83,00 | 69,80 | 10,73 | 18,00 | 8,00 | 0 |
| C3 | 5 | 5.0 | Dolu liste | 75,00 | 78,20 | 83,00 | 90,00 | 91,00 | 99,40 | 105,00 | 88,80 | 11,10 | 8,00 | 7,00 | 1 |
| C4 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C3. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 61, 39, 85, 111, 131, 94, 134, 56, 48, 91, 102, 91, 38, 90, 58.
  Değer × frekans: 38 × 1, 39 × 1, 48 × 1, 56 × 1, 58 × 1, 61 × 1, 85 × 1, 90 × 1, 91 × 2, 94 × 1, 102 × 1, 111 × 1, 131 × 1, 134 × 1.
- **C2**, kaynak liste sırası: 83, 79, 61, 67, 59.
  Değer × frekans: 59 × 1, 61 × 1, 67 × 1, 79 × 1, 83 × 1.
- **C3**, kaynak liste sırası: 91, 83, 105, 75, 90.
  Değer × frekans: 75 × 1, 83 × 1, 90 × 1, 91 × 1, 105 × 1.
- **C4**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M03 U02

![M03 U02 dağılımları](grafikler/M03_U02.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 4 | 4.0 | Dolu liste | 61,00 | 68,50 | 79,75 | 87,50 | 93,75 | 102,30 | 108,00 | 86,00 | 19,30 | 14,00 | 11,00 | 0 |
| C2 | 12 | 12 | Dolu liste | 52,00 | 53,80 | 68,50 | 80,00 | 90,75 | 96,60 | 117,00 | 79,25 | 19,00 | 22,25 | 11,50 | 0 |
| C3 | 0 | Eksik | Eksik hücre | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 8 | 8.0 | Dolu liste | 74,00 | 90,80 | 99,50 | 113,50 | 139,50 | 142,20 | 145,00 | 115,50 | 25,44 | 40,00 | 20,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C1. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 61, 89, 86, 108.
  Değer × frekans: 61 × 1, 86 × 1, 89 × 1, 108 × 1.
- **C2**, kaynak liste sırası: 85, 53, 93, 97, 71, 82, 78, 117, 90, 72, 61, 52.
  Değer × frekans: 52 × 1, 53 × 1, 61 × 1, 71 × 1, 72 × 1, 78 × 1, 82 × 1, 85 × 1, 90 × 1, 93 × 1, 97 × 1, 117 × 1.
- **C3**, kaynak liste sırası: Eksik hücre.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 104, 145, 123, 98, 139, 100, 74, 141.
  Değer × frekans: 74 × 1, 98 × 1, 100 × 1, 104 × 1, 123 × 1, 139 × 1, 141 × 1, 145 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M03 U03

![M03 U03 dağılımları](grafikler/M03_U03.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 12 | 12.0 | Dolu liste | 21,00 | 35,00 | 38,75 | 51,00 | 71,25 | 80,10 | 107,00 | 55,83 | 24,27 | 32,50 | 16,00 | 0 |
| C2 | 22 | 22 | Dolu liste | 14,00 | 16,00 | 25,25 | 34,50 | 45,25 | 47,90 | 50,00 | 33,68 | 12,17 | 20,00 | 10,50 | 0 |
| C3 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 18 | 18.0 | Dolu liste | 0,00 | 38,00 | 49,50 | 64,50 | 76,75 | 89,00 | 103,00 | 62,22 | 24,35 | 27,25 | 14,00 | 1 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 71, 81, 107, 21, 72, 40, 44, 42, 35, 58, 35, 64.
  Değer × frekans: 21 × 1, 35 × 2, 40 × 1, 42 × 1, 44 × 1, 58 × 1, 64 × 1, 71 × 1, 72 × 1, 81 × 1, 107 × 1.
- **C2**, kaynak liste sırası: 38, 31, 50, 46, 25, 40, 50, 16, 47, 30, 47, 28, 14, 16, 40, 43, 26, 48, 16, 38, 22, 30.
  Değer × frekans: 14 × 1, 16 × 3, 22 × 1, 25 × 1, 26 × 1, 28 × 1, 30 × 2, 31 × 1, 38 × 2, 40 × 2, 43 × 1, 46 × 1, 47 × 2, 48 × 1, 50 × 2.
- **C3**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 64, 86, 31, 78, 103, 0, 41, 79, 57, 73, 46, 65, 59, 96, 70, 72, 51, 49.
  Değer × frekans: 0 × 1, 31 × 1, 41 × 1, 46 × 1, 49 × 1, 51 × 1, 57 × 1, 59 × 1, 64 × 1, 65 × 1, 70 × 1, 72 × 1, 73 × 1, 78 × 1, 79 × 1, 86 × 1, 96 × 1, 103 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M03 U06

![M03 U06 dağılımları](grafikler/M03_U06.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 12 | 12.0 | Dolu liste | 49,00 | 55,30 | 87,25 | 93,50 | 114,50 | 132,20 | 146,00 | 97,00 | 29,36 | 27,25 | 17,50 | 0 |
| C2 | 15 | 15 | Dolu liste | 63,00 | 72,00 | 77,50 | 85,00 | 91,00 | 98,40 | 116,00 | 84,93 | 13,08 | 13,50 | 8,00 | 1 |
| C3 | 18 | 18.0 | Dolu liste | 61,00 | 80,80 | 89,25 | 121,50 | 141,25 | 162,50 | 178,00 | 118,78 | 33,30 | 52,00 | 26,50 | 0 |
| C4 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 91, 125, 94, 133, 91, 49, 76, 53, 93, 102, 146, 111.
  Değer × frekans: 49 × 1, 53 × 1, 76 × 1, 91 × 2, 93 × 1, 94 × 1, 102 × 1, 111 × 1, 125 × 1, 133 × 1, 146 × 1.
- **C2**, kaynak liste sırası: 81, 63, 100, 89, 78, 93, 116, 87, 87, 78, 72, 96, 72, 85, 77.
  Değer × frekans: 63 × 1, 72 × 2, 77 × 1, 78 × 2, 81 × 1, 85 × 1, 87 × 2, 89 × 1, 93 × 1, 96 × 1, 100 × 1, 116 × 1.
- **C3**, kaynak liste sırası: 109, 87, 104, 130, 142, 88, 146, 161, 131, 178, 93, 78, 61, 166, 139, 116, 127, 82.
  Değer × frekans: 61 × 1, 78 × 1, 82 × 1, 87 × 1, 88 × 1, 93 × 1, 104 × 1, 109 × 1, 116 × 1, 127 × 1, 130 × 1, 131 × 1, 139 × 1, 142 × 1, 146 × 1, 161 × 1, 166 × 1, 178 × 1.
- **C4**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M03 U09

![M03 U09 dağılımları](grafikler/M03_U09.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | 14.0 | Dolu liste / adet uyuşmazlığı | 18,00 | 38,00 | 53,50 | 68,00 | 93,50 | 102,60 | 111,00 | 69,60 | 27,28 | 40,00 | 22,00 | 0 |
| C2 | 12 | 12 | Dolu liste | 6,00 | 23,30 | 26,00 | 39,50 | 42,00 | 54,90 | 67,00 | 37,25 | 15,85 | 16,00 | 9,50 | 1 |
| C3 | 15 | 15.0 | Dolu liste | 43,00 | 57,00 | 61,00 | 76,00 | 79,00 | 82,80 | 160,00 | 75,67 | 25,99 | 18,00 | 7,00 | 1 |
| C4 | 12 | Eksik | Dolu liste | 10,00 | 29,70 | 36,75 | 58,00 | 96,25 | 103,90 | 117,00 | 65,00 | 34,96 | 59,50 | 29,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 75, 68, 41, 74, 111, 97, 103, 49, 36, 59, 63, 90, 18, 102, 58.
  Değer × frekans: 18 × 1, 36 × 1, 41 × 1, 49 × 1, 58 × 1, 59 × 1, 63 × 1, 68 × 1, 74 × 1, 75 × 1, 90 × 1, 97 × 1, 102 × 1, 103 × 1, 111 × 1.
- **C2**, kaynak liste sırası: 38, 56, 45, 26, 26, 39, 67, 40, 23, 41, 40, 6.
  Değer × frekans: 6 × 1, 23 × 1, 26 × 2, 38 × 1, 39 × 1, 40 × 2, 41 × 1, 45 × 1, 56 × 1, 67 × 1.
- **C3**, kaynak liste sırası: 76, 69, 43, 160, 80, 78, 77, 84, 73, 60, 61, 77, 61, 55, 81.
  Değer × frekans: 43 × 1, 55 × 1, 60 × 1, 61 × 2, 69 × 1, 73 × 1, 76 × 1, 77 × 2, 78 × 1, 80 × 1, 81 × 1, 84 × 1, 160 × 1.
- **C4**, kaynak liste sırası: 103, 10, 58, 58, 29, 46, 37, 117, 94, 104, 88, 36.
  Değer × frekans: 10 × 1, 29 × 1, 36 × 1, 37 × 1, 46 × 1, 58 × 2, 88 × 1, 94 × 1, 103 × 1, 104 × 1, 117 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M04 U04

![M04 U04 dağılımları](grafikler/M04_U04.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 18 | 18.0 | Dolu liste | 70,00 | 80,70 | 90,50 | 103,00 | 127,50 | 152,70 | 162,00 | 110,17 | 28,28 | 37,00 | 19,00 | 0 |
| C2 | 15 | 15 | Dolu liste | 73,00 | 77,00 | 89,50 | 98,00 | 109,50 | 122,40 | 128,00 | 99,00 | 17,02 | 20,00 | 9,00 | 0 |
| C3 | 0 | Eksik | Eksik hücre | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 22 | 22.0 | Dolu liste | 56,00 | 79,30 | 97,75 | 126,50 | 141,00 | 165,40 | 180,00 | 121,91 | 33,00 | 43,25 | 22,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 129, 89, 107, 110, 137, 92, 122, 123, 159, 90, 99, 92, 73, 162, 84, 95, 150, 70.
  Değer × frekans: 70 × 1, 73 × 1, 84 × 1, 89 × 1, 90 × 1, 92 × 2, 95 × 1, 99 × 1, 107 × 1, 110 × 1, 122 × 1, 123 × 1, 129 × 1, 137 × 1, 150 × 1, 159 × 1, 162 × 1.
- **C2**, kaynak liste sırası: 73, 90, 112, 98, 93, 117, 128, 107, 89, 92, 80, 99, 75, 106, 126.
  Değer × frekans: 73 × 1, 75 × 1, 80 × 1, 89 × 1, 90 × 1, 92 × 1, 93 × 1, 98 × 1, 99 × 1, 106 × 1, 107 × 1, 112 × 1, 117 × 1, 126 × 1, 128 × 1.
- **C3**, kaynak liste sırası: Eksik hücre.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 142, 167, 166, 94, 136, 118, 145, 133, 56, 112, 128, 82, 138, 79, 100, 160, 97, 138, 73, 180, 113, 125.
  Değer × frekans: 56 × 1, 73 × 1, 79 × 1, 82 × 1, 94 × 1, 97 × 1, 100 × 1, 112 × 1, 113 × 1, 118 × 1, 125 × 1, 128 × 1, 133 × 1, 136 × 1, 138 × 2, 142 × 1, 145 × 1, 160 × 1, 166 × 1, 167 × 1, 180 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M04 U05

![M04 U05 dağılımları](grafikler/M04_U05.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | 15.0 | Dolu liste | 47,00 | 59,60 | 81,50 | 91,00 | 100,50 | 112,20 | 142,00 | 90,27 | 23,74 | 19,00 | 10,00 | 3 |
| C2 | 12 | 12 | Dolu liste | 52,00 | 56,20 | 69,25 | 78,50 | 85,00 | 88,00 | 91,00 | 75,50 | 12,78 | 15,75 | 9,00 | 0 |
| C3 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 5 | 5.0 | Dolu liste | 91,00 | 95,00 | 101,00 | 110,00 | 120,00 | 125,40 | 129,00 | 110,20 | 15,02 | 19,00 | 10,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 96, 91, 74, 47, 117, 82, 97, 96, 82, 142, 90, 50, 81, 104, 105.
  Değer × frekans: 47 × 1, 50 × 1, 74 × 1, 81 × 1, 82 × 2, 90 × 1, 91 × 1, 96 × 2, 97 × 1, 104 × 1, 105 × 1, 117 × 1, 142 × 1.
- **C2**, kaynak liste sırası: 55, 70, 88, 75, 84, 82, 91, 88, 67, 82, 52, 72.
  Değer × frekans: 52 × 1, 55 × 1, 67 × 1, 70 × 1, 72 × 1, 75 × 1, 82 × 2, 84 × 1, 88 × 2, 91 × 1.
- **C3**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 120, 101, 110, 91, 129.
  Değer × frekans: 91 × 1, 101 × 1, 110 × 1, 120 × 1, 129 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M04 U07

![M04 U07 dağılımları](grafikler/M04_U07.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 3 | 3.0 | Dolu liste | 44,00 | 51,00 | 61,50 | 79,00 | 86,50 | 91,00 | 94,00 | 72,33 | 25,66 | 25,00 | 15,00 | 0 |
| C2 | 8 | 8 | Dolu liste | 36,00 | 48,60 | 57,75 | 66,00 | 70,50 | 75,90 | 78,00 | 62,88 | 13,37 | 12,75 | 8,00 | 1 |
| C3 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 79, 44, 94.
  Değer × frekans: 44 × 1, 79 × 1, 94 × 1.
- **C2**, kaynak liste sırası: 59, 65, 69, 36, 54, 78, 75, 67.
  Değer × frekans: 36 × 1, 54 × 1, 59 × 1, 65 × 1, 67 × 1, 69 × 1, 75 × 1, 78 × 1.
- **C3**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M04 U10

![M04 U10 dağılımları](grafikler/M04_U10.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 22 | 22.0 | Dolu liste | 41,00 | 60,20 | 78,25 | 86,50 | 111,00 | 129,70 | 166,00 | 93,32 | 29,83 | 32,75 | 13,50 | 1 |
| C2 | 22 | 22 | Dolu liste | 66,00 | 76,20 | 79,25 | 84,50 | 98,25 | 103,90 | 121,00 | 88,64 | 13,55 | 19,00 | 7,50 | 0 |
| C3 | 22 | 22.0 | Dolu liste | 11,00 | 71,20 | 89,00 | 123,50 | 138,50 | 156,30 | 164,00 | 112,41 | 37,74 | 49,50 | 29,00 | 1 |
| C4 | 15 | 15.0 | Dolu liste | 89,00 | 93,40 | 104,00 | 124,00 | 130,50 | 138,40 | 155,00 | 119,07 | 19,21 | 26,50 | 12,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 138, 88, 93, 41, 130, 114, 62, 60, 83, 127, 98, 85, 80, 79, 56, 75, 78, 124, 102, 85, 166, 89.
  Değer × frekans: 41 × 1, 56 × 1, 60 × 1, 62 × 1, 75 × 1, 78 × 1, 79 × 1, 80 × 1, 83 × 1, 85 × 2, 88 × 1, 89 × 1, 93 × 1, 98 × 1, 102 × 1, 114 × 1, 124 × 1, 127 × 1, 130 × 1, 138 × 1, 166 × 1.
- **C2**, kaynak liste sırası: 104, 111, 66, 89, 81, 80, 96, 79, 81, 86, 83, 72, 99, 103, 93, 83, 78, 78, 121, 101, 76, 90.
  Değer × frekans: 66 × 1, 72 × 1, 76 × 1, 78 × 2, 79 × 1, 80 × 1, 81 × 2, 83 × 2, 86 × 1, 89 × 1, 90 × 1, 93 × 1, 96 × 1, 99 × 1, 101 × 1, 103 × 1, 104 × 1, 111 × 1, 121 × 1.
- **C3**, kaynak liste sırası: 139, 157, 95, 125, 66, 82, 150, 92, 95, 122, 144, 88, 11, 94, 161, 133, 164, 86, 70, 137, 130, 132.
  Değer × frekans: 11 × 1, 66 × 1, 70 × 1, 82 × 1, 86 × 1, 88 × 1, 92 × 1, 94 × 1, 95 × 2, 122 × 1, 125 × 1, 130 × 1, 132 × 1, 133 × 1, 137 × 1, 139 × 1, 144 × 1, 150 × 1, 157 × 1, 161 × 1, 164 × 1.
- **C4**, kaynak liste sırası: 126, 136, 140, 155, 94, 125, 102, 89, 93, 126, 124, 123, 106, 112, 135.
  Değer × frekans: 89 × 1, 93 × 1, 94 × 1, 102 × 1, 106 × 1, 112 × 1, 123 × 1, 124 × 1, 125 × 1, 126 × 2, 135 × 1, 136 × 1, 140 × 1, 155 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M05 U01

![M05 U01 dağılımları](grafikler/M05_U01.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | 15.0 | Dolu liste | 31,00 | 43,40 | 60,50 | 75,00 | 79,00 | 94,20 | 109,00 | 70,53 | 20,96 | 18,50 | 10,00 | 2 |
| C2 | 3 | 3 | Dolu liste | 45,00 | 46,00 | 47,50 | 50,00 | 53,50 | 55,60 | 57,00 | 50,67 | 6,03 | 6,00 | 5,00 | 0 |
| C3 | 8 | 8.0 | Dolu liste | 21,00 | 39,20 | 71,00 | 93,50 | 119,00 | 123,80 | 128,00 | 87,75 | 38,42 | 48,00 | 26,50 | 0 |
| C4 | 12 | 12.0 | Dolu liste | 44,00 | 56,10 | 63,75 | 72,50 | 85,50 | 99,90 | 103,00 | 74,50 | 17,96 | 21,75 | 13,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 31, 109, 76, 77, 60, 84, 71, 101, 33, 75, 81, 65, 59, 61, 75.
  Değer × frekans: 31 × 1, 33 × 1, 59 × 1, 60 × 1, 61 × 1, 65 × 1, 71 × 1, 75 × 2, 76 × 1, 77 × 1, 81 × 1, 84 × 1, 101 × 1, 109 × 1.
- **C2**, kaynak liste sırası: 57, 45, 50.
  Değer × frekans: 45 × 1, 50 × 1, 57 × 1.
- **C3**, kaynak liste sırası: 21, 47, 80, 107, 118, 122, 128, 79.
  Değer × frekans: 21 × 1, 47 × 1, 79 × 1, 80 × 1, 107 × 1, 118 × 1, 122 × 1, 128 × 1.
- **C4**, kaynak liste sırası: 44, 101, 70, 56, 57, 78, 70, 103, 66, 90, 75, 84.
  Değer × frekans: 44 × 1, 56 × 1, 57 × 1, 66 × 1, 70 × 2, 75 × 1, 78 × 1, 84 × 1, 90 × 1, 101 × 1, 103 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M05 U06

![M05 U06 dağılımları](grafikler/M05_U06.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 18 | 18.0 | Dolu liste | 64,00 | 75,60 | 85,25 | 98,50 | 114,50 | 123,30 | 137,00 | 99,39 | 20,46 | 29,25 | 15,50 | 0 |
| C2 | 15 | 15 | Dolu liste | 72,00 | 76,60 | 82,00 | 87,00 | 94,00 | 107,60 | 121,00 | 90,20 | 13,18 | 12,00 | 7,00 | 1 |
| C3 | 0 | Eksik | Eksik hücre | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 15 | 15.0 | Dolu liste | 89,00 | 95,80 | 102,00 | 121,00 | 134,00 | 140,20 | 162,00 | 119,93 | 20,49 | 32,00 | 17,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 99, 80, 113, 137, 118, 78, 104, 115, 85, 70, 97, 86, 105, 64, 120, 89, 131, 98.
  Değer × frekans: 64 × 1, 70 × 1, 78 × 1, 80 × 1, 85 × 1, 86 × 1, 89 × 1, 97 × 1, 98 × 1, 99 × 1, 104 × 1, 105 × 1, 113 × 1, 115 × 1, 118 × 1, 120 × 1, 131 × 1, 137 × 1.
- **C2**, kaynak liste sırası: 87, 101, 72, 92, 94, 87, 79, 83, 81, 121, 87, 94, 112, 75, 88.
  Değer × frekans: 72 × 1, 75 × 1, 79 × 1, 81 × 1, 83 × 1, 87 × 3, 88 × 1, 92 × 1, 94 × 2, 101 × 1, 112 × 1, 121 × 1.
- **C3**, kaynak liste sırası: Eksik hücre.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 139, 128, 97, 99, 119, 89, 162, 121, 122, 130, 95, 141, 114, 138, 105.
  Değer × frekans: 89 × 1, 95 × 1, 97 × 1, 99 × 1, 105 × 1, 114 × 1, 119 × 1, 121 × 1, 122 × 1, 128 × 1, 130 × 1, 138 × 1, 139 × 1, 141 × 1, 162 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M05 U08

![M05 U08 dağılımları](grafikler/M05_U08.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 4 | 4.0 | Dolu liste | 63,00 | 66,90 | 72,75 | 91,00 | 110,50 | 118,60 | 124,00 | 92,25 | 27,79 | 37,75 | 21,50 | 0 |
| C2 | 8 | 8 | Dolu liste | 56,00 | 62,30 | 68,75 | 77,50 | 85,50 | 87,30 | 88,00 | 75,75 | 11,46 | 16,75 | 8,50 | 0 |
| C3 | 26 | 26.0 | Dolu liste | 34,00 | 55,00 | 85,00 | 113,00 | 129,00 | 145,00 | 170,00 | 105,65 | 34,94 | 44,00 | 20,00 | 0 |
| C4 | 18 | 18.0 | Dolu liste | 37,00 | 55,50 | 88,00 | 98,50 | 118,50 | 130,30 | 132,00 | 97,11 | 28,43 | 30,50 | 18,50 | 1 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 124, 63, 76, 106.
  Değer × frekans: 63 × 1, 76 × 1, 106 × 1, 124 × 1.
- **C2**, kaynak liste sırası: 88, 56, 80, 65, 75, 87, 70, 85.
  Değer × frekans: 56 × 1, 65 × 1, 70 × 1, 75 × 1, 80 × 1, 85 × 1, 87 × 1, 88 × 1.
- **C3**, kaynak liste sırası: 134, 56, 170, 103, 163, 54, 88, 132, 112, 123, 66, 150, 131, 119, 84, 116, 97, 53, 104, 101, 140, 34, 114, 69, 116, 118.
  Değer × frekans: 34 × 1, 53 × 1, 54 × 1, 56 × 1, 66 × 1, 69 × 1, 84 × 1, 88 × 1, 97 × 1, 101 × 1, 103 × 1, 104 × 1, 112 × 1, 114 × 1, 116 × 2, 118 × 1, 119 × 1, 123 × 1, 131 × 1, 132 × 1, 134 × 1, 140 × 1, 150 × 1, 163 × 1, 170 × 1.
- **C4**, kaynak liste sırası: 94, 52, 88, 37, 103, 89, 131, 114, 57, 73, 111, 120, 130, 130, 93, 106, 132, 88.
  Değer × frekans: 37 × 1, 52 × 1, 57 × 1, 73 × 1, 88 × 2, 89 × 1, 93 × 1, 94 × 1, 103 × 1, 106 × 1, 111 × 1, 114 × 1, 120 × 1, 130 × 2, 131 × 1, 132 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M05 U09

![M05 U09 dağılımları](grafikler/M05_U09.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C2 | 3 | 3 | Dolu liste | 33,00 | 35,40 | 39,00 | 45,00 | 48,50 | 50,60 | 52,00 | 43,33 | 9,61 | 9,50 | 7,00 | 0 |
| C3 | 3 | 3.0 | Dolu liste | 77,00 | 78,60 | 81,00 | 85,00 | 90,00 | 93,00 | 95,00 | 85,67 | 9,02 | 9,00 | 8,00 | 0 |
| C4 | 5 | 5.0 | Dolu liste | 45,00 | 48,20 | 53,00 | 79,00 | 89,00 | 96,20 | 101,00 | 73,40 | 23,77 | 36,00 | 22,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C3. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C2**, kaynak liste sırası: 52, 45, 33.
  Değer × frekans: 33 × 1, 45 × 1, 52 × 1.
- **C3**, kaynak liste sırası: 85, 95, 77.
  Değer × frekans: 77 × 1, 85 × 1, 95 × 1.
- **C4**, kaynak liste sırası: 101, 45, 89, 79, 53.
  Değer × frekans: 45 × 1, 53 × 1, 79 × 1, 89 × 1, 101 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M06 U02

![M06 U02 dağılımları](grafikler/M06_U02.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | 15.0 | Dolu liste | 71,00 | 74,20 | 92,50 | 107,00 | 120,00 | 134,60 | 151,00 | 106,20 | 23,44 | 27,50 | 17,00 | 0 |
| C2 | 22 | 22 | Dolu liste | 57,00 | 59,40 | 67,25 | 77,00 | 89,75 | 96,00 | 103,00 | 77,68 | 14,19 | 22,50 | 12,50 | 0 |
| C3 | 12 | 12.0 | Dolu liste | 57,00 | 67,20 | 94,50 | 123,50 | 143,75 | 163,70 | 190,00 | 120,42 | 41,07 | 49,25 | 30,50 | 0 |
| C4 | 12 | 12.0 | Dolu liste | 51,00 | 77,10 | 80,25 | 96,00 | 118,75 | 131,50 | 147,00 | 100,42 | 27,88 | 38,50 | 19,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 98, 151, 124, 107, 87, 101, 104, 111, 71, 116, 71, 141, 79, 107, 125.
  Değer × frekans: 71 × 2, 79 × 1, 87 × 1, 98 × 1, 101 × 1, 104 × 1, 107 × 2, 111 × 1, 116 × 1, 124 × 1, 125 × 1, 141 × 1, 151 × 1.
- **C2**, kaynak liste sırası: 77, 57, 68, 96, 89, 91, 90, 99, 77, 83, 67, 63, 58, 69, 103, 59, 77, 63, 73, 83, 71, 96.
  Değer × frekans: 57 × 1, 58 × 1, 59 × 1, 63 × 2, 67 × 1, 68 × 1, 69 × 1, 71 × 1, 73 × 1, 77 × 3, 83 × 2, 89 × 1, 90 × 1, 91 × 1, 96 × 2, 99 × 1, 103 × 1.
- **C3**, kaynak liste sırası: 164, 100, 114, 78, 66, 161, 57, 190, 138, 137, 133, 107.
  Değer × frekans: 57 × 1, 66 × 1, 78 × 1, 100 × 1, 107 × 1, 114 × 1, 133 × 1, 137 × 1, 138 × 1, 161 × 1, 164 × 1, 190 × 1.
- **C4**, kaynak liste sırası: 116, 104, 78, 81, 77, 132, 88, 51, 116, 147, 127, 88.
  Değer × frekans: 51 × 1, 77 × 1, 78 × 1, 81 × 1, 88 × 2, 104 × 1, 116 × 2, 127 × 1, 132 × 1, 147 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M06 U04

![M06 U04 dağılımları](grafikler/M06_U04.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 5 | 5.0 | Dolu liste | 73,00 | 79,80 | 90,00 | 118,00 | 120,00 | 145,20 | 162,00 | 112,60 | 33,92 | 30,00 | 28,00 | 0 |
| C2 | 18 | 18 | Dolu liste | 78,00 | 87,40 | 92,00 | 99,50 | 105,25 | 108,50 | 113,00 | 98,06 | 9,63 | 13,25 | 7,50 | 0 |
| C3 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 15 | 15.0 | Dolu liste | 73,00 | 78,20 | 98,50 | 127,00 | 134,00 | 158,20 | 165,00 | 119,53 | 29,53 | 35,50 | 27,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 73, 162, 120, 118, 90.
  Değer × frekans: 73 × 1, 90 × 1, 118 × 1, 120 × 1, 162 × 1.
- **C2**, kaynak liste sırası: 88, 97, 103, 98, 113, 101, 92, 102, 103, 78, 112, 92, 92, 107, 106, 86, 107, 88.
  Değer × frekans: 78 × 1, 86 × 1, 88 × 2, 92 × 3, 97 × 1, 98 × 1, 101 × 1, 102 × 1, 103 × 2, 106 × 1, 107 × 2, 112 × 1, 113 × 1.
- **C3**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 135, 99, 110, 133, 154, 165, 77, 127, 161, 73, 129, 120, 132, 98, 80.
  Değer × frekans: 73 × 1, 77 × 1, 80 × 1, 98 × 1, 99 × 1, 110 × 1, 120 × 1, 127 × 1, 129 × 1, 132 × 1, 133 × 1, 135 × 1, 154 × 1, 161 × 1, 165 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M06 U07

![M06 U07 dağılımları](grafikler/M06_U07.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 5 | 5.0 | Dolu liste | 29,00 | 32,20 | 37,00 | 65,00 | 87,00 | 91,20 | 94,00 | 62,40 | 29,03 | 50,00 | 28,00 | 0 |
| C2 | 5 | 5 | Dolu liste | 46,00 | 47,60 | 50,00 | 51,00 | 53,00 | 56,00 | 58,00 | 51,60 | 4,39 | 3,00 | 2,00 | 1 |
| C3 | 22 | 22.0 | Dolu liste | 50,00 | 56,10 | 67,75 | 96,50 | 116,50 | 149,60 | 163,00 | 97,95 | 35,26 | 48,75 | 27,00 | 0 |
| C4 | 4 | 4.0 | Dolu liste | 70,00 | 77,50 | 88,75 | 97,00 | 101,00 | 104,60 | 107,00 | 92,75 | 15,97 | 12,25 | 6,00 | 1 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 29, 87, 65, 37, 94.
  Değer × frekans: 29 × 1, 37 × 1, 65 × 1, 87 × 1, 94 × 1.
- **C2**, kaynak liste sırası: 46, 51, 53, 58, 50.
  Değer × frekans: 46 × 1, 50 × 1, 51 × 1, 53 × 1, 58 × 1.
- **C3**, kaynak liste sırası: 96, 110, 163, 57, 56, 117, 157, 87, 150, 98, 73, 63, 115, 66, 98, 146, 85, 137, 56, 78, 50, 97.
  Değer × frekans: 50 × 1, 56 × 2, 57 × 1, 63 × 1, 66 × 1, 73 × 1, 78 × 1, 85 × 1, 87 × 1, 96 × 1, 97 × 1, 98 × 2, 110 × 1, 115 × 1, 117 × 1, 137 × 1, 146 × 1, 150 × 1, 157 × 1, 163 × 1.
- **C4**, kaynak liste sırası: 107, 70, 95, 99.
  Değer × frekans: 70 × 1, 95 × 1, 99 × 1, 107 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M06 U10

![M06 U10 dağılımları](grafikler/M06_U10.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 8 | 8.0 | Dolu liste | 62,00 | 76,00 | 85,00 | 102,00 | 119,75 | 133,40 | 160,00 | 104,38 | 29,99 | 34,75 | 18,50 | 0 |
| C2 | 26 | 26 | Dolu liste | 51,00 | 70,50 | 79,25 | 83,00 | 92,75 | 98,00 | 121,00 | 84,77 | 13,43 | 13,50 | 7,50 | 2 |
| C3 | 12 | 12.0 | Dolu liste | 79,00 | 89,60 | 97,25 | 107,50 | 123,75 | 132,60 | 137,00 | 109,75 | 18,28 | 26,50 | 13,50 | 0 |
| C4 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 119, 86, 98, 106, 122, 82, 62, 160.
  Değer × frekans: 62 × 1, 82 × 1, 86 × 1, 98 × 1, 106 × 1, 119 × 1, 122 × 1, 160 × 1.
- **C2**, kaynak liste sırası: 70, 81, 92, 80, 102, 94, 94, 79, 83, 69, 81, 71, 104, 87, 88, 83, 89, 121, 82, 77, 93, 51, 87, 81, 72, 93.
  Değer × frekans: 51 × 1, 69 × 1, 70 × 1, 71 × 1, 72 × 1, 77 × 1, 79 × 1, 80 × 1, 81 × 3, 82 × 1, 83 × 2, 87 × 2, 88 × 1, 89 × 1, 92 × 1, 93 × 2, 94 × 2, 102 × 1, 104 × 1, 121 × 1.
- **C3**, kaynak liste sırası: 122, 129, 95, 137, 79, 89, 133, 98, 118, 102, 107, 108.
  Değer × frekans: 79 × 1, 89 × 1, 95 × 1, 98 × 1, 102 × 1, 107 × 1, 108 × 1, 118 × 1, 122 × 1, 129 × 1, 133 × 1, 137 × 1.
- **C4**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M07 U03

![M07 U03 dağılımları](grafikler/M07_U03.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 18 | 18.0 | Dolu liste | 18,00 | 30,10 | 45,75 | 54,00 | 80,25 | 85,50 | 118,00 | 60,06 | 25,18 | 34,50 | 20,00 | 0 |
| C2 | 12 | 12 | Dolu liste | 8,00 | 14,00 | 25,25 | 31,00 | 40,00 | 54,40 | 69,00 | 33,67 | 17,00 | 14,75 | 8,50 | 1 |
| C3 | 18 | 18.0 | Dolu liste | 1,00 | 32,10 | 55,75 | 76,50 | 102,25 | 114,80 | 129,00 | 74,50 | 35,04 | 46,50 | 25,00 | 0 |
| C4 | 0 | Eksik | Eksik hücre | — | — | — | — | — | — | — | — | — | — | — | — |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 40, 18, 82, 71, 118, 31, 53, 55, 84, 45, 28, 89, 50, 81, 78, 57, 53, 48.
  Değer × frekans: 18 × 1, 28 × 1, 31 × 1, 40 × 1, 45 × 1, 48 × 1, 50 × 1, 53 × 2, 55 × 1, 57 × 1, 71 × 1, 78 × 1, 81 × 1, 82 × 1, 84 × 1, 89 × 1, 118 × 1.
- **C2**, kaynak liste sırası: 40, 26, 40, 13, 69, 23, 39, 56, 28, 8, 34, 28.
  Değer × frekans: 8 × 1, 13 × 1, 23 × 1, 26 × 1, 28 × 2, 34 × 1, 39 × 1, 40 × 2, 56 × 1, 69 × 1.
- **C3**, kaynak liste sırası: 1, 111, 38, 23, 61, 71, 103, 119, 113, 83, 100, 54, 79, 36, 76, 77, 129, 67.
  Değer × frekans: 1 × 1, 23 × 1, 36 × 1, 38 × 1, 54 × 1, 61 × 1, 67 × 1, 71 × 1, 76 × 1, 77 × 1, 79 × 1, 83 × 1, 100 × 1, 103 × 1, 111 × 1, 113 × 1, 119 × 1, 129 × 1.
- **C4**, kaynak liste sırası: Eksik hücre.
  Değer × frekans: Yok.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M07 U05

![M07 U05 dağılımları](grafikler/M07_U05.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C2 | 12 | 12 | Dolu liste | 46,00 | 51,30 | 54,75 | 62,50 | 73,50 | 76,80 | 81,00 | 63,75 | 11,33 | 18,75 | 9,50 | 0 |
| C3 | 15 | 15.0 | Dolu liste | 58,00 | 75,20 | 86,00 | 117,00 | 130,50 | 144,00 | 157,00 | 110,13 | 29,28 | 44,50 | 24,00 | 0 |
| C4 | 22 | 22.0 | Dolu liste | 51,00 | 66,90 | 84,25 | 95,50 | 108,75 | 113,80 | 123,00 | 92,95 | 18,84 | 24,50 | 13,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C2**, kaynak liste sırası: 66, 51, 46, 75, 81, 59, 59, 69, 55, 54, 77, 73.
  Değer × frekans: 46 × 1, 51 × 1, 54 × 1, 55 × 1, 59 × 2, 66 × 1, 69 × 1, 73 × 1, 75 × 1, 77 × 1, 81 × 1.
- **C3**, kaynak liste sırası: 141, 120, 138, 80, 100, 146, 157, 123, 118, 72, 110, 117, 92, 80, 58.
  Değer × frekans: 58 × 1, 72 × 1, 80 × 2, 92 × 1, 100 × 1, 110 × 1, 117 × 1, 118 × 1, 120 × 1, 123 × 1, 138 × 1, 141 × 1, 146 × 1, 157 × 1.
- **C4**, kaynak liste sırası: 75, 80, 95, 84, 51, 115, 98, 96, 112, 66, 123, 85, 114, 110, 60, 103, 98, 90, 86, 87, 112, 105.
  Değer × frekans: 51 × 1, 60 × 1, 66 × 1, 75 × 1, 80 × 1, 84 × 1, 85 × 1, 86 × 1, 87 × 1, 90 × 1, 95 × 1, 96 × 1, 98 × 2, 103 × 1, 105 × 1, 110 × 1, 112 × 2, 114 × 1, 115 × 1, 123 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M07 U06

![M07 U06 dağılımları](grafikler/M07_U06.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 15 | 15.0 | Dolu liste | 54,00 | 82,20 | 99,00 | 115,00 | 128,50 | 144,40 | 163,00 | 113,33 | 27,85 | 29,50 | 16,00 | 1 |
| C2 | 15 | 15 | Dolu liste | 56,00 | 62,60 | 69,50 | 78,00 | 89,50 | 100,20 | 105,00 | 79,13 | 14,76 | 20,00 | 11,00 | 0 |
| C3 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 18 | 18.0 | Dolu liste | 86,00 | 90,70 | 103,00 | 130,00 | 144,50 | 161,30 | 171,00 | 125,72 | 27,36 | 41,50 | 23,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 163, 131, 54, 105, 150, 119, 112, 126, 87, 115, 96, 102, 125, 79, 136.
  Değer × frekans: 54 × 1, 79 × 1, 87 × 1, 96 × 1, 102 × 1, 105 × 1, 112 × 1, 115 × 1, 119 × 1, 125 × 1, 126 × 1, 131 × 1, 136 × 1, 150 × 1, 163 × 1.
- **C2**, kaynak liste sırası: 79, 78, 69, 89, 105, 65, 70, 79, 74, 74, 56, 93, 90, 61, 105.
  Değer × frekans: 56 × 1, 61 × 1, 65 × 1, 69 × 1, 70 × 1, 74 × 2, 78 × 1, 79 × 2, 89 × 1, 90 × 1, 93 × 1, 105 × 2.
- **C3**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 114, 86, 171, 101, 113, 90, 161, 162, 155, 136, 92, 132, 109, 146, 140, 91, 136, 128.
  Değer × frekans: 86 × 1, 90 × 1, 91 × 1, 92 × 1, 101 × 1, 109 × 1, 113 × 1, 114 × 1, 128 × 1, 132 × 1, 136 × 2, 140 × 1, 146 × 1, 155 × 1, 161 × 1, 162 × 1, 171 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M07 U08

![M07 U08 dağılımları](grafikler/M07_U08.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 8 | 8.0 | Dolu liste | 52,00 | 57,60 | 64,50 | 88,50 | 100,75 | 112,90 | 136,00 | 86,75 | 27,43 | 36,25 | 18,50 | 0 |
| C2 | 18 | 18 | Dolu liste | 43,00 | 47,90 | 54,00 | 67,00 | 75,75 | 84,90 | 89,00 | 66,17 | 14,46 | 21,75 | 13,00 | 0 |
| C3 | 12 | 12.0 | Dolu liste | 69,00 | 73,20 | 83,25 | 111,50 | 115,50 | 127,80 | 133,00 | 102,67 | 22,14 | 32,25 | 16,00 | 0 |
| C4 | 12 | 12.0 | Dolu liste | 45,00 | 62,30 | 74,00 | 92,50 | 97,00 | 100,60 | 114,00 | 84,83 | 19,66 | 23,00 | 11,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 66, 84, 100, 52, 93, 103, 136, 60.
  Değer × frekans: 52 × 1, 60 × 1, 66 × 1, 84 × 1, 93 × 1, 100 × 1, 103 × 1, 136 × 1.
- **C2**, kaynak liste sırası: 87, 43, 52, 75, 50, 54, 63, 81, 43, 72, 84, 67, 65, 76, 67, 89, 54, 69.
  Değer × frekans: 43 × 2, 50 × 1, 52 × 1, 54 × 2, 63 × 1, 65 × 1, 67 × 2, 69 × 1, 72 × 1, 75 × 1, 76 × 1, 81 × 1, 84 × 1, 87 × 1, 89 × 1.
- **C3**, kaynak liste sırası: 133, 129, 115, 69, 117, 86, 115, 108, 73, 75, 115, 97.
  Değer × frekans: 69 × 1, 73 × 1, 75 × 1, 86 × 1, 97 × 1, 108 × 1, 115 × 3, 117 × 1, 129 × 1, 133 × 1.
- **C4**, kaynak liste sırası: 79, 94, 97, 62, 45, 65, 101, 96, 114, 97, 91, 77.
  Değer × frekans: 45 × 1, 62 × 1, 65 × 1, 77 × 1, 79 × 1, 91 × 1, 94 × 1, 96 × 1, 97 × 2, 101 × 1, 114 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M08 U02

![M08 U02 dağılımları](grafikler/M08_U02.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 8 | 8.0 | Dolu liste | 63,00 | 67,20 | 75,00 | 95,00 | 108,50 | 127,40 | 161,00 | 97,50 | 31,28 | 33,50 | 18,00 | 1 |
| C2 | 22 | 22 | Dolu liste | 62,00 | 68,20 | 71,75 | 80,00 | 92,50 | 105,00 | 117,00 | 83,68 | 15,08 | 20,75 | 9,00 | 0 |
| C3 | 18 | 18.0 | Dolu liste | 55,00 | 78,50 | 97,50 | 115,50 | 128,50 | 143,50 | 156,00 | 112,00 | 26,39 | 31,00 | 14,50 | 0 |
| C4 | 18 | 18.0 | Dolu liste | 70,00 | 79,40 | 90,50 | 103,00 | 121,00 | 125,60 | 132,00 | 103,72 | 19,07 | 30,50 | 14,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 69, 113, 63, 161, 100, 107, 77, 90.
  Değer × frekans: 63 × 1, 69 × 1, 77 × 1, 90 × 1, 100 × 1, 107 × 1, 113 × 1, 161 × 1.
- **C2**, kaynak liste sırası: 94, 117, 76, 82, 85, 105, 79, 68, 62, 79, 74, 108, 105, 66, 70, 81, 100, 81, 71, 79, 71, 88.
  Değer × frekans: 62 × 1, 66 × 1, 68 × 1, 70 × 1, 71 × 2, 74 × 1, 76 × 1, 79 × 3, 81 × 2, 82 × 1, 85 × 1, 88 × 1, 94 × 1, 100 × 1, 105 × 2, 108 × 1, 117 × 1.
- **C3**, kaynak liste sırası: 68, 117, 102, 130, 124, 113, 112, 90, 117, 142, 83, 114, 147, 130, 156, 96, 55, 120.
  Değer × frekans: 55 × 1, 68 × 1, 83 × 1, 90 × 1, 96 × 1, 102 × 1, 112 × 1, 113 × 1, 114 × 1, 117 × 2, 120 × 1, 124 × 1, 130 × 2, 142 × 1, 147 × 1, 156 × 1.
- **C4**, kaynak liste sırası: 125, 99, 70, 107, 132, 122, 127, 92, 97, 118, 89, 90, 112, 125, 98, 71, 83, 110.
  Değer × frekans: 70 × 1, 71 × 1, 83 × 1, 89 × 1, 90 × 1, 92 × 1, 97 × 1, 98 × 1, 99 × 1, 107 × 1, 110 × 1, 112 × 1, 118 × 1, 122 × 1, 125 × 2, 127 × 1, 132 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M08 U05

![M08 U05 dağılımları](grafikler/M08_U05.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 26 | 26.0 | Dolu liste | 30,00 | 61,50 | 80,25 | 91,50 | 103,50 | 123,50 | 135,00 | 90,46 | 26,30 | 23,25 | 12,00 | 2 |
| C2 | 5 | 5 | Dolu liste | 42,00 | 44,80 | 49,00 | 61,00 | 81,00 | 85,20 | 88,00 | 64,20 | 19,89 | 32,00 | 19,00 | 0 |
| C3 | 15 | 15.0 | Dolu liste | 42,00 | 64,40 | 83,50 | 116,00 | 136,50 | 143,20 | 148,00 | 107,40 | 33,75 | 53,00 | 26,00 | 0 |
| C4 | 18 | 18.0 | Dolu liste | 30,00 | 55,80 | 71,50 | 95,00 | 105,00 | 115,60 | 125,00 | 88,67 | 25,67 | 33,50 | 15,00 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C1. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 95, 87, 118, 125, 57, 81, 89, 81, 135, 94, 67, 104, 95, 96, 135, 97, 80, 37, 84, 122, 86, 30, 75, 114, 102, 66.
  Değer × frekans: 30 × 1, 37 × 1, 57 × 1, 66 × 1, 67 × 1, 75 × 1, 80 × 1, 81 × 2, 84 × 1, 86 × 1, 87 × 1, 89 × 1, 94 × 1, 95 × 2, 96 × 1, 97 × 1, 102 × 1, 104 × 1, 114 × 1, 118 × 1, 122 × 1, 125 × 1, 135 × 2.
- **C2**, kaynak liste sırası: 61, 42, 81, 88, 49.
  Değer × frekans: 42 × 1, 49 × 1, 61 × 1, 81 × 1, 88 × 1.
- **C3**, kaynak liste sırası: 144, 116, 79, 142, 68, 91, 121, 88, 129, 148, 136, 42, 108, 137, 62.
  Değer × frekans: 42 × 1, 62 × 1, 68 × 1, 79 × 1, 88 × 1, 91 × 1, 108 × 1, 116 × 1, 121 × 1, 129 × 1, 136 × 1, 137 × 1, 142 × 1, 144 × 1, 148 × 1.
- **C4**, kaynak liste sırası: 60, 117, 102, 112, 67, 98, 46, 30, 98, 125, 101, 92, 89, 68, 88, 106, 82, 115.
  Değer × frekans: 30 × 1, 46 × 1, 60 × 1, 67 × 1, 68 × 1, 82 × 1, 88 × 1, 89 × 1, 92 × 1, 98 × 2, 101 × 1, 102 × 1, 106 × 1, 112 × 1, 115 × 1, 117 × 1, 125 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M08 U09

![M08 U09 dağılımları](grafikler/M08_U09.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 3 | 3.0 | Dolu liste | 54,00 | 60,20 | 69,50 | 85,00 | 88,00 | 89,80 | 91,00 | 76,67 | 19,86 | 18,50 | 6,00 | 0 |
| C2 | 4 | 4 | Dolu liste | 24,00 | 25,20 | 27,00 | 36,50 | 45,25 | 45,70 | 46,00 | 35,75 | 11,38 | 18,25 | 9,00 | 0 |
| C3 | 0 | Eksik | Boş liste | — | — | — | — | — | — | — | — | — | — | — | — |
| C4 | 15 | 15.0 | Dolu liste | 53,00 | 58,00 | 75,50 | 84,00 | 95,50 | 103,80 | 149,00 | 86,40 | 23,50 | 20,00 | 11,00 | 1 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 91, 54, 85.
  Değer × frekans: 54 × 1, 85 × 1, 91 × 1.
- **C2**, kaynak liste sırası: 45, 24, 46, 28.
  Değer × frekans: 24 × 1, 28 × 1, 45 × 1, 46 × 1.
- **C3**, kaynak liste sırası: Boş liste.
  Değer × frekans: Yok.
- **C4**, kaynak liste sırası: 96, 99, 80, 95, 56, 76, 61, 53, 75, 84, 107, 81, 92, 92, 149.
  Değer × frekans: 53 × 1, 56 × 1, 61 × 1, 75 × 1, 76 × 1, 80 × 1, 81 × 1, 84 × 1, 92 × 2, 95 × 1, 96 × 1, 99 × 1, 107 × 1, 149 × 1.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.


## M08 U10

![M08 U10 dağılımları](grafikler/M08_U10.png)

| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 18 | 18.0 | Dolu liste | 41,00 | 76,10 | 98,00 | 111,50 | 132,75 | 151,00 | 163,00 | 112,17 | 31,63 | 34,75 | 19,50 | 1 |
| C2 | 12 | 12 | Dolu liste | 56,00 | 68,40 | 75,00 | 82,00 | 91,25 | 99,20 | 123,00 | 83,67 | 17,04 | 16,25 | 9,50 | 1 |
| C3 | 4 | 4.0 | Dolu liste | 50,00 | 62,30 | 80,75 | 106,50 | 123,50 | 126,20 | 128,00 | 97,75 | 35,72 | 42,75 | 18,50 | 0 |
| C4 | 26 | Eksik | Dolu liste | 47,00 | 65,00 | 89,50 | 102,00 | 131,75 | 142,50 | 152,00 | 105,92 | 29,69 | 42,25 | 19,50 | 0 |

Betimsel karşılaştırma: En düşük medyan: C2; en küçük IQR: C2. Bu özet tek başına bir kategori önerisi oluşturmaz.

**Gerçek ölçümler ve frekanslar**

- **C1**, kaynak liste sırası: 126, 109, 158, 74, 135, 148, 77, 123, 78, 104, 96, 41, 114, 107, 141, 119, 163, 106.
  Değer × frekans: 41 × 1, 74 × 1, 77 × 1, 78 × 1, 96 × 1, 104 × 1, 106 × 1, 107 × 1, 109 × 1, 114 × 1, 119 × 1, 123 × 1, 126 × 1, 135 × 1, 141 × 1, 148 × 1, 158 × 1, 163 × 1.
- **C2**, kaynak liste sırası: 82, 56, 91, 68, 72, 76, 82, 85, 100, 77, 92, 123.
  Değer × frekans: 56 × 1, 68 × 1, 72 × 1, 76 × 1, 77 × 1, 82 × 2, 85 × 1, 91 × 1, 92 × 1, 100 × 1, 123 × 1.
- **C3**, kaynak liste sırası: 91, 128, 122, 50.
  Değer × frekans: 50 × 1, 91 × 1, 122 × 1, 128 × 1.
- **C4**, kaynak liste sırası: 98, 91, 70, 57, 132, 104, 131, 152, 135, 94, 113, 92, 89, 119, 86, 47, 84, 100, 152, 95, 123, 104, 143, 141, 142, 60.
  Değer × frekans: 47 × 1, 57 × 1, 60 × 1, 70 × 1, 84 × 1, 86 × 1, 89 × 1, 91 × 1, 92 × 1, 94 × 1, 95 × 1, 98 × 1, 100 × 1, 104 × 2, 113 × 1, 119 × 1, 123 × 1, 131 × 1, 132 × 1, 135 × 1, 141 × 1, 142 × 1, 143 × 1, 152 × 2.

Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.

## Bulguların ardından araştırılacaklar

Aynı üründe kategori farkı makineye göre değişiyor mu? Aynı makinede hangi ürünlerin dağılımı genişliyor? Düşük medyanı olan kategori üst kuyrukta da avantajlı mı? Görülen boşluklar ve tepeler bağımsız partilerde tekrarlanıyor mu?

Bu atlas örüntüleri görünür kılar. Görsel çok tepelilik veya küçük örneklemdeki boşluklar, tek başına ayrı üretim mekanizmaları kanıtı sayılmaz. Sonraki deneyler bu sorulardan seçilerek kaydedilmeli.