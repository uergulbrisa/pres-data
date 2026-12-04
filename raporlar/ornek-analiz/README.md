# Pres sonuçlarını kendi verinde yorumlama

Bu örnekte 8 makine, 10 ürün ve 32 gözlenen makine–ürün çifti için 1.456 D ölçümü var. İlk bakılacak iki soru, hangi karşılaştırmanın üretim kararına karşılık geldiği ve o karşılaştırmanın kaç ölçüme dayandığıdır. [Örnek girdi](../../veri/temiz_ara_tablo.csv) · [Tam rapor](Rapor.md) · [Excel çalışma kitabı](analiz_tablolari.xlsx)

## Genel görünüm

| Sıra | C | Ölçüm | Medyan D | IQR | P90 | Skor |
|---:|---|---:|---:|---:|---:|---:|
| 1 | C2 | 419 | 73 | 34,50 | 100 | 65,55 |
| 2 | C1 | 341 | 87 | 45,00 | 126 | 81,80 |
| 3 | C4 | 376 | 97 | 41,25 | 138 | 94,00 |
| 4 | C3 | 320 | 104 | 51,00 | 146 | 96,73 |

C2 bu örnekte en düşük skora, en düşük medyana ve en dar orta %50 aralığına sahip. P90'ın 100 olması C2 ölçümlerinin yaklaşık %90'ının 100 veya altında olduğunu anlatır. Genel sıralamada gözlem sayısı yüksek ürün ve makineler daha fazla ağırlık taşır. [Dört düzeyde kategori sıralamaları](kategori_siralamasi.csv)

![Makine ve ürün çiftlerinde kategorilere göre ölçüm sayısı, medyan D ve skor](grafikler/02_kapsam_medyan_skor.png)

## Üretim sorusuna göre tablo seçimi

| Soru | Uygulama |
|---|---|
| Belli bir ürün ve makine için hangi C denenmeli? | [Kategori sıralamasında](kategori_siralamasi.csv) önce `duzey=makine_urun`, sonra makine ve ürünü filtrele. Sıra 1 olan adayların ölçüm adedini, medyanını, IQR ve P90 değerlerini birlikte oku. |
| Aynı ürünü başka bir makinede üretmek fark yaratıyor mu? | [Makine farklarında](makineler_arasi_farklar.csv) ürünü ve C'yi sabitle. B−A yönünde negatif medyan farkı, B makinesinde daha düşük tipik D demektir. Pozitif IQR farkı B'de ölçümlerin daha geniş yayıldığını gösterir. |
| Hangi makine ve ayar birlikte en iyi sonucu vermiş? | [Ürün karar özetinden](urun_karar_ozeti.csv) en iyi ve en kötü adayı bul. [Aday listesinden](urun_makine_c_siralamasi.csv) skor farkını, örnek sayısını ve üst kuyruğu kontrol et. |
| Farklı CSV'lerde aynı koşul değişmiş mi? | Güncel dosyayı önce, önceki dosyayı `--referans` ile ver. Üretilen `kaynak_farklari.csv` içinde güncel eksi referans farklarını oku. Aynı birim ve kod tanımları kullanılmalı. |

**Yerel istisna örneği.** C2, 32 çiftin 30'unda ilk sırada. M01–U07 için C1, M02–U01 için C3 ilk sırayı alıyor. M02–U01'de C3 yalnız dört ölçüme dayanıyor. C3'ün skoru 53,125 ve C2'nin skoru 55,635 olmasına rağmen C3'ün medyanı ve P90'ı daha yüksek. Skor tercihi ile üst kuyruk arasındaki bu fark, sahada yeniden ölçülmeye değer. [Çift düzeyinde kararlar](grup_karar_tablosu.csv)

![C kategorilerinin birikimli D dağılımları](grafikler/06_genel_ecdf.png)

Grafikte yatay eksenden süreç için anlamlı bir D sınırı seç. O noktadaki eğri yüksekliği, gözlemlerin ne kadarının bu sınırda veya altında kaldığını gösterir. Bu karşılaştırmayı belirli bir makine ve ürün için yapmak üzere [çift grafiklerini](grafikler/) kullan.

## Kendi CSV'ne uygulama

[Kurulum ve veri şemasını](../../README.md) izleyip depo kökünde çalıştır.

```sh
python -m pres_analiz "veri/vardiya_02.csv"
python -m pres_analiz "veri/vardiya_02.csv" --referans "veri/vardiya_01.csv"
```

Yeni çalışmanın klasörü komut sonunda yazdırılır. Önce veri kalitesi ve ölçüm kapsamını, ardından ilgili çiftin sıralamasını incele. Bu örnekte M03–U09/C1 için bildirilen adet 14, ölçüm listesinde 15 değer var. Analiz 15 ölçümü kullanıyor ve farkı kayda geçiriyor. Üç ölçümün altındaki adayların sırası boş kalır. Zaman veya parti bilgisi olmadan IQR yalnız gözlenen yayılımı özetler. [Kalite tablosu](veri_kalitesi.csv) · [Çalıştırma ayarları ve kaynak özeti](calisma_kaydi.json)
