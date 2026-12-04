# Ürün, makine ve çift analizleri birlikte ne anlatıyor?

31 Ekim 2026

En iyi = en düşük skor; en kötü = en yüksek skor. Medyan ve dağılım, bu skorun neden değiştiğini açıklar; ayrı karar kuralı değildir.

## Önce veri mutabakatı

Üç uzun tablo da aynı 1.456 ölçümü içeriyor. Çift tablosunu ürün veya makineye indirgeyince değer ve tekrar sayıları birebir eşleşiyor. Gerçek sıfırlar: 2. Çift skorları ham değerlerden yeniden hesaplandı; kaydedilmiş üç basamaklı skorlarla uyuşuyor. Grafikler ve yorumlar bu yeni dosyalara dayanır.

## Genel desen ve istisnalar

**Ana ilişki:** C2 avantajı yalnız genel ortalamaların oluşturduğu bir görüntü değil; 32 makine–ürün çiftinin 30'unda aynı skor kuralıyla korunuyor. Ancak “C2 her koşulda en iyidir” sonucu doğru değil. İki yerel istisna, kategorinin dağılım şeklinin makine ve ürünle birlikte değiştiğini gösteriyor. En kötü kategori de koşula bağlı: genel olarak C3/C4, bazı çiftlerde C1.

### Genel sıralama neden tek başına yeterli değil?

M03'ün havuzlanmış C2 skoru 53,250, M01'inki 58,340. Buna bakarak M03'ü daha iyi makine ilan edersek, ortak ürün U02'de tersini görüyoruz: **M01–C2 66,250; M03–C2 75,3375**. Bu, aynı kapsamı kıyaslamayan makine sıralamasının ürün karışımından etkilenebildiğinin somut örneği. M03'ün C2 ölçümlerinin 34/61'i düşük seviyeli U03 ve U09'dan gelir. M01'de bu ürünler yoktur. Dolayısıyla gözlenen ters yön gerçek bir bulgudur; bunun tamamını makine kalitesine veya tamamını ürün karışımına nedensel olarak paylaştıramayız.

Ürün skoru da kendi başına makine seçmez. U10 için havuzlanmış C2 skoru 84,095; alt hücreler M04=87,0875, M06=83,6875, M08=81,3725. Havuzlanmış yüzdelikler, bu üç skorun ortalaması değildir. Liste uzunlukları ve dağılımların karışımı sonucu belirler.

### İki istisnanın açıklaması

**M02–U01: C3 en iyi skor, C2 daha düşük medyan.** C3'ün dört ölçümü 21, 50, 66, 88. C3 skoru 53,125; C2 skoru 55,635. C3'ün düşük Q10/Q25 değerleri skorunu aşağı çekiyor; medyanı 58 ve P90'ı 81,4, C2'nin 50,5 ve 70,8 değerlerinden yüksek. C3−C2 skor farkının yüzdelik katkıları: Q10 **−3,10**, Q25 **−2,00**, Q75 **+1,00**, P90 **+1,59**; toplam **−2,51**. Yani **C3, mevcut skor tanımına göre en iyi**, fakat bütün dağılımı daha aşağıda olduğu için değil, düşük taraftaki avantajı üst taraftaki dezavantajını skorda aştığı için. Dört ölçüm içinde 21'in etkisi büyüktür; kaynak hatası varsayılmadı. Bağımsız partilerle doğrulama önceliği yüksek bir istisnadır.

**M01–U07: medyan eşit, C1 skoru daha düşük.** İki medyan da 56. C1 skoru 53,985; C2 skoru 55,730. C1'in üst yüzdelikleri daha düşüktür: Q75 58,5 yerine 69, P90 60 yerine 76,8. C1−C2 skoruna düşük taraftan +1,40 ve +2,00; üst taraftan −2,625 ve −2,52 gelir; toplam **−1,745**. C1'in üst taraftaki dar profili skoru kazandırıyor. Ancak C1'de n=3, C2'de n=15; “daha çok veriyle de aynı kalır” henüz gösterilmiş değil. Karar kuralına göre C1 ilk sırada kalır, veri desteği ayrıca belirtilir.

### En kötü kategorilerdeki desen

C2−C4 karşılaştırılabilen 27 çiftin tamamında hem skor hem medyan hem de P90 düşüktür. C2−C3 için 22 çiftin tamamında medyan ve P90 düşük, fakat skor 21'inde düşüktür; tek istisna yukarıdaki M02–U01'dir. Bu nedenle C3/C4'ün birçok koşulda yüksek skor alması yalnız nadir bir uç ölçümle açıklanmıyor; merkez ve yüksek yüzdelikler de genellikle yukarıda. Bununla birlikte P90'ın üzerinde kalan en uç ölçümler skorda doğrudan ayrı bir ceza almaz; en kötü skorlu kategori zorunlu olarak en büyük maksimum değere sahip kategori değildir.

### U10: aynı C'nin makineye göre değişimi

C1 skoru M04'ten M08'e **90,5450 → 110,2575** artarken C2 skoru **87,0875 → 81,3725** düşüyor. C2−C1 farkı M04'te **−3,4575**, M08'de **−28,8850**. Farkların farkı **−25,4275**: C2 avantajının büyüklüğü makineye göre değişiyor. Bu, skor ölçeğinde betimsel makine×kategori etkileşimidir; fiziksel nedeninin ne olduğunu tek başına kanıtlamaz.

M04'te C2−C1 yüzdelik farkı P10'da +16, medyanda −2, P90'da −25,8. C2'nin avantajı yüksek tarafı daraltmakta yoğunlaşıyor. M08'de aynı farklar −7,7, −29,5 ve −51,8: burada düşük seviye avantajı seçilen dağılım bölgelerine daha geniş yayılıyor. **U10–M08–C2, mevcut skorla en iyi; U10–M04–C4 en kötü.** Böylece aynı kazanan etiketinin altında bile avantajın biçiminin değişebildiğini görüyoruz.

- makine: en düşük skorlu kategori sayıları {'C2': 8}; en yüksek skorlu kategori sayıları {'C3': 4, 'C4': 4}.
- urun: en düşük skorlu kategori sayıları {'C2': 10}; en yüksek skorlu kategori sayıları {'C3': 8, 'C4': 2}.
- cift: en düşük skorlu kategori sayıları {'C2': 30, 'C1': 1, 'C3': 1}; en yüksek skorlu kategori sayıları {'C3': 18, 'C4': 12, 'C1': 2}.

C2 dışındaki en iyi kategori durumları:

| MAKINE_KODU_URUN_KODU   | SECILEN_KATEGORI   |   SECILEN_SKOR | IKINCI_ALTERNATIF   |   BIRINCI_IKINCI_SKOR_FARKI |
|:------------------------|:-------------------|---------------:|:--------------------|----------------------------:|
| M01 / U07 | C1                 |         53.985 | C2                  |                       1.745 |
| M02 / U01 | C3                 |         53.125 | C2                  |                       2.510 |

## Urun görünümü

| URUN_KODU   | SECILEN_KATEGORI   |   SECILEN_SKOR | EN_KOTU_KATEGORI   |   EN_YUKSEK_SKOR |   BIRINCI_IKINCI_SKOR_FARKI |
|:------------|:-------------------|---------------:|:-------------------|-----------------:|----------------------------:|
| U01         | C2                 |         45.980 | C3                 |           79.800 |                      16.260 |
| U02         | C2                 |         75.838 | C3                 |          107.690 |                      15.912 |
| U03         | C2                 |         34.188 | C3                 |           71.503 |                      19.952 |
| U04         | C2                 |         93.580 | C3                 |          125.188 |                       8.740 |
| U05         | C2                 |         66.942 | C3                 |          104.078 |                      19.898 |
| U06         | C2                 |         82.640 | C4                 |          117.360 |                      16.860 |
| U07         | C2                 |         55.840 | C3                 |           84.975 |                       4.610 |
| U08         | C2                 |         67.575 | C3                 |           96.415 |                      11.350 |
| U09         | C2                 |         34.730 | C3                 |           70.288 |                      33.203 |
| U10         | C2                 |         84.095 | C4                 |          108.300 |                      12.483 |

## Makine görünümü

| MAKINE_KODU   | SECILEN_KATEGORI   |   SECILEN_SKOR | EN_KOTU_KATEGORI   |   EN_YUKSEK_SKOR |   BIRINCI_IKINCI_SKOR_FARKI |
|:--------------|:-------------------|---------------:|:-------------------|-----------------:|----------------------------:|
| M01           | C2                 |         58.340 | C3                 |           96.960 |                      14.165 |
| M02           | C2                 |         56.948 | C4                 |           95.480 |                      14.952 |
| M03           | C2                 |         53.250 | C3                 |           98.680 |                      14.945 |
| M04           | C2                 |         83.410 | C4                 |          115.040 |                       9.815 |
| M05           | C2                 |         72.110 | C3                 |           93.280 |                      12.480 |
| M06           | C2                 |         79.400 | C4                 |          103.875 |                      17.060 |
| M07           | C2                 |         58.890 | C4                 |           97.220 |                      19.360 |
| M08           | C2                 |         74.120 | C3                 |          103.040 |                      19.570 |

## C2 farkı dağılımın tamamında aynı mı?

Aşağıdaki sayımlar aynı makine–ürün içindeki karşılaştırmalardır. Beş yüzdeliğin düşük olması bütün dağılım boyunca stokastik üstünlük kanıtı değildir.

- C2−C1: 29 ortak çiftte, skor 28 çiftte daha düşük, medyan 28 çiftte daha düşük; beş seçili yüzdelik birden 17 çiftte düşük/eşit. Medyan farklarının medyanı -17.00, P90 farklarının medyanı -33.50.
- C2−C3: 22 ortak çiftte, skor 21 çiftte daha düşük, medyan 22 çiftte daha düşük; beş seçili yüzdelik birden 17 çiftte düşük/eşit. Medyan farklarının medyanı -38.00, P90 farklarının medyanı -56.00.
- C2−C4: 27 ortak çiftte, skor 27 çiftte daha düşük, medyan 27 çiftte daha düşük; beş seçili yüzdelik birden 24 çiftte düşük/eşit. Medyan farklarının medyanı -30.00, P90 farklarının medyanı -43.00.

## Her ürünün makine ve C örüntüsü

### U01

En iyi gözlenen seçenek **M01–C2 (39.858)**; en kötü **M02–C4 (95.720)**.

| makine   |   n |   skor |   medyan |    iqr |    p90 |
|:---------|----:|-------:|---------:|-------:|-------:|
| M01      |  18 | 39.858 |   43.000 | 16.500 | 57.600 |
| M05      |   3 | 49.915 |   50.000 |  6.000 | 55.600 |
| M02      |  12 | 55.635 |   50.500 | 19.750 | 70.800 |

C2 skorunun makineler arası aralığı 15.777 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M01: en iyi C2 (39.858), en kötü C3 (81.900); skor farkı 42.043. En iyi seçenekte n=18, medyan=43.00, IQR=16.50, P90=57.60.
- M02: en iyi C3 (53.125), en kötü C4 (95.720); skor farkı 42.595. En iyi seçenekte n=4, medyan=58.00, IQR=28.75, P90=81.40.
- M05: en iyi C2 (49.915), en kötü C3 (84.560); skor farkı 34.645. En iyi seçenekte n=3, medyan=50.00, IQR=6.00, P90=55.60.

### U02

En iyi gözlenen seçenek **M01–C2 (66.250)**; en kötü **M03–C4 (114.165)**.

| makine   |   n |   skor |   medyan |    iqr |     p90 |
|:---------|----:|-------:|---------:|-------:|--------:|
| M01      |  12 | 66.250 |   67.000 |  8.000 |  76.000 |
| M03      |  12 | 75.338 |   80.000 | 22.250 |  96.600 |
| M06      |  22 | 75.618 |   77.000 | 22.500 |  96.000 |
| M08      |  22 | 81.215 |   80.000 | 20.750 | 105.000 |

C2 skorunun makineler arası aralığı 14.965 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M01: en iyi C2 (66.250), en kötü C3 (101.920); skor farkı 35.670. En iyi seçenekte n=12, medyan=67.00, IQR=8.00, P90=76.00.
- M03: en iyi C2 (75.338), en kötü C4 (114.165); skor farkı 38.828. En iyi seçenekte n=12, medyan=80.00, IQR=22.25, P90=96.60.
- M06: en iyi C2 (75.618), en kötü C3 (111.733); skor farkı 36.115. En iyi seçenekte n=22, medyan=77.00, IQR=22.50, P90=96.00.
- M08: en iyi C2 (81.215), en kötü C3 (108.350); skor farkı 27.135. En iyi seçenekte n=22, medyan=80.00, IQR=20.75, P90=105.00.

### U03

En iyi gözlenen seçenek **M07–C2 (31.060)**; en kötü **M02–C4 (85.200)**.

| makine   |   n |   skor |   medyan |    iqr |    p90 |
|:---------|----:|-------:|---------:|-------:|-------:|
| M07      |  12 | 31.060 |   31.000 | 14.750 | 54.400 |
| M03      |  22 | 31.797 |   34.500 | 20.000 | 47.900 |
| M02      |  12 | 45.980 |   43.500 | 24.000 | 62.900 |

C2 skorunun makineler arası aralığı 14.920 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M02: en iyi C2 (45.980), en kötü C4 (85.200); skor farkı 39.220. En iyi seçenekte n=12, medyan=43.50, IQR=24.00, P90=62.90.
- M03: en iyi C2 (31.797), en kötü C4 (59.938); skor farkı 28.140. En iyi seçenekte n=22, medyan=34.50, IQR=20.00, P90=47.90.
- M07: en iyi C2 (31.060), en kötü C3 (71.502); skor farkı 40.442. En iyi seçenekte n=12, medyan=31.00, IQR=14.75, P90=54.40.

### U04

En iyi gözlenen seçenek **M01–C2 (85.950)**; en kötü **M01–C3 (125.188)**.

| makine   |   n |   skor |   medyan |    iqr |     p90 |
|:---------|----:|-------:|---------:|-------:|--------:|
| M01      |  12 | 85.950 |   95.000 | 24.750 | 104.700 |
| M06      |  18 | 96.868 |   99.500 | 13.250 | 108.500 |
| M04      |  15 | 96.935 |   98.000 | 20.000 | 122.400 |

C2 skorunun makineler arası aralığı 10.985 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M01: en iyi C2 (85.950), en kötü C3 (125.188); skor farkı 39.237. En iyi seçenekte n=12, medyan=95.00, IQR=24.75, P90=104.70.
- M04: en iyi C2 (96.935), en kötü C4 (115.020); skor farkı 18.085. En iyi seçenekte n=15, medyan=98.00, IQR=20.00, P90=122.40.
- M06: en iyi C2 (96.868), en kötü C4 (112.270); skor farkı 15.403. En iyi seçenekte n=18, medyan=99.50, IQR=13.25, P90=108.50.

### U05

En iyi gözlenen seçenek **M08–C2 (61.590)**; en kötü **M04–C4 (108.210)**.

| makine   |   n |   skor |   medyan |    iqr |    p90 |
|:---------|----:|-------:|---------:|-------:|-------:|
| M08      |   5 | 61.590 |   61.000 | 32.000 | 85.200 |
| M07      |  12 | 62.055 |   62.500 | 18.750 | 76.800 |
| M02      |  15 | 70.700 |   74.000 | 11.500 | 81.800 |
| M04      |  12 | 73.390 |   78.500 | 15.750 | 88.000 |

C2 skorunun makineler arası aralığı 11.800 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M02: en iyi C2 (70.700), en kötü C3 (105.418); skor farkı 34.718. En iyi seçenekte n=15, medyan=74.00, IQR=11.50, P90=81.80.
- M04: en iyi C2 (73.390), en kötü C4 (108.210); skor farkı 34.820. En iyi seçenekte n=12, medyan=78.50, IQR=15.75, P90=88.00.
- M07: en iyi C2 (62.055), en kötü C3 (103.665); skor farkı 41.610. En iyi seçenekte n=12, medyan=62.50, IQR=18.75, P90=76.80.
- M08: en iyi C2 (61.590), en kötü C3 (101.885); skor farkı 40.295. En iyi seçenekte n=5, medyan=61.00, IQR=32.00, P90=85.20.

### U06

En iyi gözlenen seçenek **M07–C2 (77.725)**; en kötü **M07–C4 (119.660)**.

| makine   |   n |   skor |   medyan |    iqr |     p90 |
|:---------|----:|-------:|---------:|-------:|--------:|
| M07      |  15 | 77.725 |   78.000 | 20.000 | 100.200 |
| M03      |  15 | 82.910 |   85.000 | 13.500 |  98.400 |
| M05      |  15 | 87.760 |   87.000 | 12.000 | 107.600 |

C2 skorunun makineler arası aralığı 10.035 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M03: en iyi C2 (82.910), en kötü C3 (111.547); skor farkı 28.637. En iyi seçenekte n=15, medyan=85.00, IQR=13.50, P90=98.40.
- M05: en iyi C2 (87.760), en kötü C4 (114.490); skor farkı 26.730. En iyi seçenekte n=15, medyan=87.00, IQR=12.00, P90=107.60.
- M07: en iyi C2 (77.725), en kötü C4 (119.660); skor farkı 41.935. En iyi seçenekte n=15, medyan=78.00, IQR=20.00, P90=100.20.

### U07

En iyi gözlenen seçenek **M06–C2 (51.170)**; en kötü **M06–C4 (91.940)**.

| makine   |   n |   skor |   medyan |    iqr |    p90 |
|:---------|----:|-------:|---------:|-------:|-------:|
| M06      |   5 | 51.170 |   51.000 |  3.000 | 56.000 |
| M01      |  15 | 55.730 |   56.000 | 22.500 | 76.800 |
| M04      |   8 | 61.830 |   66.000 | 12.750 | 75.900 |

C2 skorunun makineler arası aralığı 10.660 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M01: en iyi C1 (53.985), en kötü C3 (81.450); skor farkı 27.465. En iyi seçenekte n=3, medyan=56.00, IQR=7.00, P90=60.00.
- M04: en iyi C2 (61.830), en kötü C1 (70.075); skor farkı 8.245. En iyi seçenekte n=8, medyan=66.00, IQR=12.75, P90=75.90.
- M06: en iyi C2 (51.170), en kötü C4 (91.940); skor farkı 40.770. En iyi seçenekte n=5, medyan=51.00, IQR=3.00, P90=56.00.

### U08

En iyi gözlenen seçenek **M07–C2 (62.852)**; en kötü **M05–C3 (99.000)**.

| makine   |   n |   skor |   medyan |    iqr |    p90 |
|:---------|----:|-------:|---------:|-------:|-------:|
| M07      |  18 | 62.852 |   67.000 | 21.750 | 84.900 |
| M02      |   5 | 68.320 |   67.000 | 18.000 | 81.400 |
| M05      |   8 | 74.430 |   77.500 | 16.750 | 87.300 |

C2 skorunun makineler arası aralığı 11.578 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M02: en iyi C2 (68.320), en kötü C3 (86.500); skor farkı 18.180. En iyi seçenekte n=5, medyan=67.00, IQR=18.00, P90=81.40.
- M05: en iyi C2 (74.430), en kötü C3 (99.000); skor farkı 24.570. En iyi seçenekte n=8, medyan=77.50, IQR=16.75, P90=87.30.
- M07: en iyi C2 (62.852), en kötü C3 (95.985); skor farkı 33.133. En iyi seçenekte n=18, medyan=67.00, IQR=21.75, P90=84.90.

### U09

En iyi gözlenen seçenek **M03–C2 (33.795)**; en kötü **M05–C3 (84.570)**.

| makine   |   n |   skor |   medyan |    iqr |    p90 |
|:---------|----:|-------:|---------:|-------:|-------:|
| M03      |  12 | 33.795 |   39.500 | 16.000 | 54.900 |
| M08      |   4 | 34.008 |   36.500 | 18.250 | 45.700 |
| M05      |   3 | 42.395 |   45.000 |  9.500 | 50.600 |

C2 skorunun makineler arası aralığı 8.600 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M03: en iyi C2 (33.795), en kötü C3 (67.970); skor farkı 34.175. En iyi seçenekte n=12, medyan=39.50, IQR=16.00, P90=54.90.
- M05: en iyi C2 (42.395), en kötü C3 (84.570); skor farkı 42.175. En iyi seçenekte n=3, medyan=45.00, IQR=9.50, P90=50.60.
- M08: en iyi C2 (34.008), en kötü C4 (81.245); skor farkı 47.238. En iyi seçenekte n=4, medyan=36.50, IQR=18.25, P90=45.70.

### U10

En iyi gözlenen seçenek **M08–C2 (81.373)**; en kötü **M04–C4 (113.665)**.

| makine   |   n |   skor |   medyan |    iqr |     p90 |
|:---------|----:|-------:|---------:|-------:|--------:|
| M08      |  12 | 81.373 |   82.000 | 16.250 |  99.200 |
| M06      |  26 | 83.688 |   83.000 | 13.500 |  98.000 |
| M04      |  22 | 87.088 |   84.500 | 19.000 | 103.900 |

C2 skorunun makineler arası aralığı 5.715 puan. Bu ürünün bütün makinelerde tek bir C2 profili olduğu varsayılamaz.
- M04: en iyi C2 (87.088), en kötü C4 (113.665); skor farkı 26.578. En iyi seçenekte n=22, medyan=84.50, IQR=19.00, P90=103.90.
- M06: en iyi C2 (83.688), en kötü C3 (107.648); skor farkı 23.960. En iyi seçenekte n=26, medyan=83.00, IQR=13.50, P90=98.00.
- M08: en iyi C2 (81.373), en kötü C1 (110.257); skor farkı 28.885. En iyi seçenekte n=12, medyan=82.00, IQR=16.25, P90=99.20.

## Açıklanabilir özel durumlar

### M02–U01

| kategori   |   n |    q10 |    q25 |   medyan |     q75 |     p90 |    iqr |   skor |
|:-----------|----:|-------:|-------:|---------:|--------:|--------:|-------:|-------:|
| C1         |   8 | 35.800 | 50.500 |   70.500 | 104.000 | 110.600 | 53.500 | 69.950 |
| C2         |  12 | 45.200 | 47.750 |   50.500 |  67.500 |  70.800 | 19.750 | 55.635 |
| C3         |   4 | 29.700 | 42.750 |   58.000 |  71.500 |  81.400 | 28.750 | 53.125 |
| C4         |   5 | 73.200 | 84.000 |   95.000 | 116.000 | 123.200 | 32.000 | 95.720 |

C2−C1: q10 +9.40, medyan -20.00, p90 -39.80, skor -14.32. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %65.6.
C2−C3: q10 +15.50, medyan -7.50, p90 -10.60, skor +2.51. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %52.1.

### M01–U07

| kategori   |   n |    q10 |    q25 |   medyan |     q75 |     p90 |    iqr |   skor |
|:-----------|----:|-------:|-------:|---------:|--------:|--------:|-------:|-------:|
| C1         |   3 | 48.800 | 51.500 |   56.000 |  58.500 |  60.000 |  7.000 | 53.985 |
| C2         |  15 | 41.800 | 46.500 |   56.000 |  69.000 |  76.800 | 22.500 | 55.730 |
| C3         |  26 | 44.000 | 57.750 |   84.000 | 113.000 | 142.000 | 55.250 | 81.450 |
| C4         |  12 | 62.100 | 65.250 |   79.000 |  89.750 | 100.400 | 24.500 | 76.017 |

C2−C1: q10 -7.00, medyan +0.00, p90 +16.80, skor +1.75. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %46.7.
C2−C3: q10 -2.20, medyan -28.00, p90 -65.20, skor -25.72. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %74.6.

### M04–U10

| kategori   |   n |    q10 |     q25 |   medyan |     q75 |     p90 |    iqr |    skor |
|:-----------|----:|-------:|--------:|---------:|--------:|--------:|-------:|--------:|
| C1         |  22 | 60.200 |  78.250 |   86.500 | 111.000 | 129.700 | 32.750 |  90.545 |
| C2         |  22 | 76.200 |  79.250 |   84.500 |  98.250 | 103.900 | 19.000 |  87.088 |
| C3         |  22 | 71.200 |  89.000 |  123.500 | 138.500 | 156.300 | 49.500 | 107.910 |
| C4         |  15 | 93.400 | 104.000 |  124.000 | 130.500 | 138.400 | 26.500 | 113.665 |

C2−C1: q10 +16.00, medyan -2.00, p90 -25.80, skor -3.46. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %52.5.
C2−C3: q10 +5.00, medyan -39.00, p90 -52.40, skor -20.82. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %73.8.

### M08–U10

| kategori   |   n |    q10 |    q25 |   medyan |     q75 |     p90 |    iqr |    skor |
|:-----------|----:|-------:|-------:|---------:|--------:|--------:|-------:|--------:|
| C1         |  18 | 76.100 | 98.000 |  111.500 | 132.750 | 151.000 | 34.750 | 110.257 |
| C2         |  12 | 68.400 | 75.000 |   82.000 |  91.250 |  99.200 | 16.250 |  81.373 |
| C3         |   4 | 62.300 | 80.750 |  106.500 | 123.500 | 126.200 | 42.750 |  94.565 |
| C4         |  26 | 65.000 | 89.500 |  102.000 | 131.750 | 142.500 | 42.250 | 103.113 |

C2−C1: q10 -7.70, medyan -29.50, p90 -51.80, skor -28.88. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %79.6.
C2−C3: q10 +6.10, medyan -24.50, p90 -27.00, skor -13.19. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %65.6.

### M01–U04

| kategori   |   n |    q10 |     q25 |   medyan |     q75 |     p90 |    iqr |    skor |
|:-----------|----:|-------:|--------:|---------:|--------:|--------:|-------:|--------:|
| C1         |  15 | 71.800 |  98.500 |  112.000 | 113.500 | 122.600 | 15.000 | 100.525 |
| C2         |  12 | 74.100 |  75.750 |   95.000 | 100.500 | 104.700 | 24.750 |  85.950 |
| C3         |  26 | 98.000 | 114.000 |  125.000 | 145.750 | 157.000 | 31.750 | 125.188 |
| C4         |  22 | 84.300 |  98.000 |  117.000 | 135.750 | 147.300 | 37.750 | 112.093 |

C2−C1: q10 +2.30, medyan -17.00, p90 -17.90, skor -14.58. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %76.9.
C2−C3: q10 -23.90, medyan -30.00, p90 -52.30, skor -39.24. Çapraz ölçüm çiftlerinde C2'nin düşük olma payı (eşitlikler yarım): %92.3.

## Aynı C ve ortak ürünlerde makine karşılaştırması

C2 sabit tutuldu. Yalnız en az iki ortak ürünü olan makine çiftleri gösterilir. Ürünlere eşit ağırlık verilir; farklı karşılaştırmaların kapsamı değiştiği için bunlar tek küresel lig tablosu değildir.

| makine_A   | makine_B   |   ortak_urun |   esit_urun_ortalama_skor_farki_B_A |   B_daha_dusuk_urun |
|:-----------|:-----------|-------------:|------------------------------------:|--------------------:|
| M01        | M04        |            2 |                               8.542 |                   0 |
| M01        | M06        |            3 |                               5.242 |                   1 |
| M02        | M05        |            2 |                               0.195 |                   1 |
| M02        | M07        |            3 |                              -9.677 |                   3 |
| M03        | M05        |            2 |                               6.725 |                   0 |
| M03        | M07        |            2 |                              -2.961 |                   2 |
| M03        | M08        |            2 |                               3.045 |                   0 |
| M04        | M06        |            3 |                              -4.709 |                   3 |
| M04        | M08        |            2 |                              -8.758 |                   2 |
| M05        | M07        |            2 |                             -10.806 |                   2 |
| M06        | M08        |            2 |                               1.641 |                   1 |

## İlişki haritası

![İlişki haritası](iliski_haritasi.png)

## Yorum sınırı

Çıktılar betimseldir. Ham ölçümler kendi grup büyüklükleriyle havuzlanmıştır. Havuzun yüzdelik skoru, alt grupların skor ortalaması değildir. Eksik kategori kapsamı ve farklı ürün/makine karışımları genel sıralamayı değiştirebilir. Düşük skor kuralı korunur; fiziksel neden, zaman içi kararlılık ve gelecekteki sonuç garanti edilmez. Parti, zaman ve kategori ataması bilgisi olmadan bu nedenler ayırt edilemez. Bütün çapraz ölçüm çiftleri bağımsız deney tekrarı sayılmaz.


## Son hesap doğrulaması

Makine düzeyinde 32, ürün düzeyinde 40 ve çift düzeyinde 110 dolu grup–kategori hücresinin skoru ham ölçümlerden yeniden hesaplandı ve kayıtlı üç basamaklı sonuçlarla uyuştu. Adetler de eşleşti. Yeni ilişki grafiği görsel olarak incelendi. Kaynak notebook ve kullanıcı çıktıları değiştirilmedi.
