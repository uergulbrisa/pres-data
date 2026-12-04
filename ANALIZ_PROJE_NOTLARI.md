# Analiz projesinin kalıcı çalışma çerçevesi

## Kullanıcının amacı — 25 Ekim 2026

Profesyonel, deneylerin ve bulguların birikimli ilerlediği bir veri keşif ortamı kuruyoruz. Her yeni aşama önceki çıktılarla ilişkilendirilmeli; veri, yöntem, deney ve yorum geçmişi korunmalı.

Öncelikli giriş görünümü, satırlarda makine–ürün çiftleri ve sütunlarda C kategorileri bulunan ölçüm adedi tablosudur. Her hücrenin arkasındaki gerçek ölçümler ve dağılım ayrıntılı incelenebilir olmalı.

Her makine–ürün için dört kategorinin ham değerleri, frekansları, dağılım şekli, yayılımı, kuyrukları, uç değerleri, eksikliği ve birbirleriyle örtüşmesi görünür olmalı. Yalnız yoğun ilk 10 çift seçilmemeli; bütün gözlenen çiftler kapsanmalı. Makine üzerinden ürünler ve ürün üzerinden makineler gezilebilmeli.

En düşük ve istikrarlı kategoriyi bulmak hedeflerden biridir. Keşif yalnız bu hedefe veya tek bir skora indirgenmemeli. Ürün/makineye göre değişen örüntüler ve aykırı durumlar da araştırılmalı. Ham gözlem, betimsel bulgu, hipotez ve doğrulanmış sonuç ayrılmalı.

Makine–ürün ilişkisi çoktan çoğa ve çaprazdır. NaN normal olabilir; eksiklik, boş liste, gerçek sıfır ve ayrıştırma hatası ayrı tutulmalı. Zaman bilgisi olmadan dar dağılım zaman içi kararlılık diye sunulmamalı.

## Birikimli deney düzeni

- Kaynak veri korunur. Her deneyde kaynak özeti, SHA-256, parametreler ve kullanılan sürümler kaydedilir.
- Her deney ayrı numaralı klasöre yazılır. Önceki deneylerin çıktıları yeni sonuçlarla ezilmez.
- Her deney bir soruyla başlar; bulguları, sınırlılıkları ve sonraki soruları kaydeder.
- Ortak kategori renkleri, karşılaştırılabilir eksenler ve tanımlar korunur.
- İnceleme katmanları: kapsam tablosu → makine–ürün detayı → kategori ham ölçümleri → karşılaştırma → hipotez/deney.
- Doğrulama değişen davranışa göre dar kapsamlı yapılır. Geçerli önceki kanıt gereksiz yere yeniden üretilmez.

## Birikim

1. 24 Ekim 2026: Yöntem ve ön inceleme raporu; genel dağılım ve kapsam grafiği.
2. 25 Ekim 2026: Deney 001; tüm makine–ürün çiftleri için ham değerleri ve dağılımları gösteren atlas. İleride etkileşimli ortamın ayrıntı katmanına temel olacak.
3. 25 Ekim 2026: Kullanıcı daha derin, açıklanabilir koşul yorumları istiyor: “Bu ürün bu makinede bu C altında şöyle davranıyor.” Histogram/ECDF ve temel özetlerin ötesinde ürün×makine×kategori etkileşimi, dağılımın farklı bölgelerindeki farklar ve ölçüt çatışmaları incelenmeli. Öncelik en çok ölçülen makine ve en çok makinede üretilen ürün; U10 ayrıca açık örnek olarak istendi.
4. Deney 002: M01 (245 ölçüm), U02 (4 makine, 194 ölçüm) ve U10 (M04/M06/M08) odakları. Medyan/IQR/P90 profilleri, yüzdelik farkları, ampirik üstünlük ve tek ölçüm çıkarma duyarlılığı. Sonuçlar kesin nedensel açıklamadan ayrılır.
5. 30 Ekim 2026: Kullanıcı güncel temel kodun `best.ipynb` olduğunu belirtti (`new.ipynb` ifadesini düzeltti). Önce kodu ayrıntılı anlamamızı, geliştirmeleri sonraki aşamada değerlendirmemizi istiyor. İnceleme: `BEST_NOTEBOOK_INCELEME.md`. Tasarım: ayarlanabilir tek/çoklu gruplama, kategori liste sütunlarını keşfetme, grup içinde havuzlama, yüzdelik tabanlı asimetrik skor, karar tabloları ve altı panelli karneler. Kaydedilmiş sürüm girinti/sözdizimi sorunları içeriyor; regex kuralında veri kaybı doğrulandı. Kaynak değiştirilmedi veya notebook çalıştırılmadı. Bu haliyle başarıyla çalışan sürüm olduğu varsayılmamalı.
6. 30 Ekim 2026, sonraki talep: Kullanıcı geliştirme yetkisi verdi. Tek çalışma referansı `best.ipynb`; sessiz veri kaybı kabul edilmiyor. İlk aşamada ürün için anlaşılır en iyi/en kötü makine–C sıralaması ve aynı C altında makineler arası fark açıklamaları isteniyor. Notebook v2 bu kapsamda güncellendi; önceki kod arşivde. Sıralama mevcut yüzdelik skoruyla, az veri dışlanarak ve eşitlikler korunarak yapılıyor. Ortak-C makine karşılaştırması ayrı. Kullanım ve kapsam: `BEST_GUNCELLEME_NOTLARI.md`.
7. Kullanıcı skor yönünü açıkça kesinleştirdi: En düşük skor en iyi, en yüksek skor en kötü. Medyan/IQR gibi açıklayıcı ölçüler alternatif kazanan gibi sunulmamalı. Notebook çalıştırıldığında grafikler otomatik oluşmalı. Karar grafiği yalnız skora göre artan sıralama ve EN İYİ/EN KÖTÜ etiketleri gösterir. Skor formülü ve asgarî adet filtresi korunur.
8. 31 Ekim 2026: Kullanıcı ürün, makine ve çift düzeylerinde ürettiği üç güncel çıktı klasörünün birlikte yorumlanmasını istedi. Deney 003'te ölçümler üç düzeyde mutabık; C2 genel düzeylerde hep ilk ama çiftlerde 30/32. İstisnalar M01–U07 (C1) ve M02–U01 (C3). Skorun yüzdelik katkıları, genel/koşullu makine sırasındaki ters yön ve U10'da makine×kategori değişimi raporlandı. Kaynak notebook ve kullanıcı çıktıları değiştirilmedi.
