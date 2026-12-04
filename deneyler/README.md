# Birikimli analiz deneyleri

Çalışma ilkeleri ve kullanıcı beklentileri: [Proje notları](../belgeler/ANALIZ_PROJE_NOTLARI.md).

| Deney | Soru | Çıktı | Yöntem |
|---|---|---|---|
| 001 | Her makine–ürün–kategori hücresindeki gerçek ölçümler nasıl dağılıyor? | [Dağılım atlası](001_dagilim_atlasi/Atlas.md) | Ham noktalar, ECDF, ortak aralıklı histogram, çeyrekler, yayılım ve frekanslar |
| 002 | Kategori farkı makine ve ürüne göre nasıl değişiyor? | [Açıklanabilir etkileşim incelemesi](002_makine_urun_etkilesimi/Rapor.md) | U10 ve U02 makine profilleri; M01 ürün profili; yüzdelik karşıtlıkları, ampirik üstünlük ve tek kayıt duyarlılığı |
| 003 | Kullanıcının üç düzeyde ürettiği çıktılar hangi ortak ve yerel örüntüleri gösteriyor? | [Üç düzeyin birlikte incelemesi](003_uc_duzey_oruntuler/Rapor.md) | 31 Ekim ürün/makine/çift çıktılarının mutabakatı, kategori istisnaları, yüzdelik katkıları ve ürün karışımı etkisi |

Deney 001 bütün 32 gözlenen çifti kapsar. Her sayı, deneyin kaynak CSV kopyasına ve uzun ölçüm tablosundaki satır/liste konumuna kadar izlenebilir. Kaynak dosyanın SHA-256 özeti ve yazılım sürümleri `deney.json` içinde tutulur. Gelecekteki deneyler ayrı numaralar alır; bu deneyin sonuçları üzerine yazılmaz.

Bir sonraki ortam katmanı için hedef, adet tablosundaki hücreyi seçerek ilgili kategori ve çiftin ayrıntısına ulaşmak, makine/ürün filtrelerini birlikte kullanmak ve inceleme notlarını hipotezlerle ilişkilendirmektir. Mevcut atlas, bu ayrıntı katmanının tüm verisini ve grafiklerini sağlar.

Önerilen takip deneyleri:

1. Aynı ürünün farklı makinelerdeki kategori dağılımlarını karşılaştırma.
2. Aynı makinede ürünler arasında seviye ve yayılımın değişimini inceleme.
3. Medyan–IQR–üst kuyruk arasındaki ödünleşimleri ve C2'nin en dar dağılıma sahip olmadığı çiftleri inceleme.
4. Zaman/parti kimlikleri sağlandığında bağımsızlık ve zaman içi kararlılığı araştırma.

Her yeni deneyde soru, kaynak özeti, dahil edilen kapsam, yöntem, parametreler, bulgular, sınırlılıklar ve sonraki sorular kaydedilmeli. Parametre veya kaynak değişirse sonuçlar yeni deney olarak üretilmeli.
