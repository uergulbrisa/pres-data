# Sıralama ve veri bütünlüğü güncellemesi

**Güncel karar kuralı: En düşük skor EN İYİ, en yüksek skor EN KÖTÜ; sıra 1 en düşük skordur.** Skor formülü değiştirilmedi. Medyan/IQR/P90 yalnız açıklayıcı ölçülerdir ve ayrı kazanan seçmez. Ürün grafiğinde skor sıralaması küçükten büyüğe, en iyi yeşil ve en kötü kırmızı gösterilir. Grafik üretimi varsayılan olarak açıktır; bütün hücreleri çalıştırmak çıktıları otomatik oluşturur.

30 Ekim 2026

Bu notlar 30 Ekim'deki güncellemeyi ve bugün [best.py](../best.py) üzerinden çalıştırılan analiz akışını anlatır. [best.ipynb](../best.ipynb) kategori ve grup grafikleri için ayrı bir akıştır.

## Kullanım

Depo kökünden `python best.py` komutunu çalıştırın. Örnek CSV için dosya yolu hazırdır. Farklı sütun adları kullanıyorsanız `MAKINE_SUTUNU` ve `URUN_SUTUNU` alanlarını doldurun. `HEDEF_SUTUN` ek grup karnelerinin düzeyini belirler. Ürün–makine–C karşılaştırmaları her durumda ayrı kimliklerle korunur.

Bağımlılıklar [requirements.txt](../requirements.txt) dosyasında listelenir. `openpyxl` kuruluysa Excel çıktısı da üretilir. Paket eksikse CSV, rapor ve grafikler oluşturulur ve çalışma kaydına Excel uyarısı yazılır.

## Ölçümler nasıl korunuyor?

- Metin içinden eşleşen sayıları ayıklamak yerine hücre baştan sona doğrulanır. 0, tek basamaklı sayılar, negatifler, tekrarlar, ondalıklar ve bilimsel gösterim desteklenir.
- Sayısal hesaplar float64 ile yapılır; ham hücre ve kaynak CSV kopyası korunur. Güvenli aralık dışındaki tam sayılar, sonsuzluk ve sıfıra taşabilecek aşırı küçük sayılar sessiz dönüşüm yerine hata üretir.
- Liste içindeki `None`, `null`, `NaN` eksik eleman olarak sayılır. Bunlar gerçek sıfırdan ve `[]` boş listeden ayrıdır. Her hücrede `giriş elemanı = sayısal ölçüm + açık eksik eleman` mutabakatı kontrol edilir.
- Geçersiz bir ölçüm hücresinde kaynak kayıt numarası, kategori ve ham hücre hata dosyasına yazılır. **Sıralama durur**; hatalı liste sessizce boş kabul edilmez.
- Ondalık ayracı noktadır. Virgül eleman ayırır. Virgüllü ondalık metinlere tahminen anlam verilmez.
- Bildirilen `adet` ile sayısal liste uzunluğu karşılaştırılır. Uyuşmazlıklar düzeltilmiş gibi gösterilmez.

## İlk sıralama

Mevcut yüzdelik skoru korundu. Varsayılan katsayıda:

`S = 0,20×Q10 + 0,40×Q25 + 0,25×Q75 + 0,15×P90`

Düşük ölçümün tercih edildiği varsayılır. Tam hassasiyetle sıralama yapılır. Eşit skorlar aynı sırayı paylaşır. Az ölçümlü seçenekler tabloda kalır fakat aday sırası almaz. Hiç yeterli seçenek yoksa kazanan seçilmez; tek seçenek varsa karşılaştırmalı kazanan denmez. Varsayılan üç ölçüm eşiği bir güven garantisi değildir.

| Çıktı | Yanıtladığı soru |
|---|---|
| `urun_karar_ozeti.csv` | Her ürün için mevcut skorda ilk ve son makine–C adayı hangisi? |
| `urun_makine_c_siralamasi.csv` | Bütün makine–C seçeneklerinin sırası, adedi, medyanı, IQR'si ve P90'ı ne? |
| `ayni_c_makine_siralamasi.csv` | C sabitken bu ürün hangi makinede nasıl davranıyor? |
| `makine_en_iyi_c.csv` | Her makinede, bu ürün için en düşük skorlu C hangisi? |
| `ortak_c_makine_siralamasi.csv` | Makineler aynı ortak C kümesiyle karşılaştırılınca sıralama ne? |
| `makineler_arasi_farklar.csv` | Aynı ürün ve C için iki makinenin medyan/IQR/P90/skor farkları ne? |
| `grup_karar_tablosu.csv` | Önceki tarzda, seçilen HEDEF_SUTUN gruplamasının geniş karar tablosu. |
| `grup_analizi.csv` | Seçilen gruplamadaki kategori istatistiklerinin uzun özeti. |
| `ham_olcumler.csv` | Her ölçümün makinesi, ürünü, kategorisi, kaynak kaydı ve liste konumu. |
| `veri_kalitesi.csv` | Eksiklik, açık eksik eleman, bildirilen adet ve okunan adet mutabakatı. |

**İki makine sıralaması farklı sorulara cevap verir.** Makinenin en iyi mevcut C'sini seçmek ayar optimizasyonuna izin verir. Ortak-C karşılaştırması ise bütün makinelerde adet eşiğini sağlayan aynı kategori kümesinin skorlarını eşit ağırlıkla ortalar. Makineleri farklı kategori karışımlarıyla kıyaslamayı önler; gerçek üretim karışımını veya nedensel makine etkisini temsil etmez.

Medyan/IQR/P90 açısından başka bir adayın baskın olduğu seçenekler ayrıca işaretlenir. Skor bir ödünleşimi seçebilir; “en düşük skor”, “en düşük medyan” ve “en dar IQR” zorunlu olarak aynı değildir.

## Rapor ve grafikler

`Rapor.md`, ürün başına sıralamayı, aynı-C karşılaştırmalarını, ortak-C makine sırasını ve ölçülmüş fark cümlelerini içerir. Örneğin “U10, C2: M08'in M04'e göre medyanı −2,50, IQR'si −2,75, P90'ı −4,70 değişiyor.” Bu bir gözlem açıklamasıdır; makinenin fiziksel olarak bu farkın nedeni olduğunu söylemez.

Altı genel grafik, ürün başına makine×C karnesi ve seçilen gruplama için altı panelli detaylar üretilir. Skor farkı paneli ile karar tablosu aynı aday kapsamını kullanır. Gerçek noktalar, sıfırlar ve uç değerler görünür kalır. Q25–Q75 aralıkları güven aralığı olarak etiketlenmez.

Her çalıştırma CSV adı, zaman ve benzersiz kimlikle ayrı klasöre yazılır. Kaynak kopyası, ayarlar, SHA-256 ve sonuç durumunu içeren `calisma_kaydi.json` korunur. Önceki deneyler değiştirilmez.

## Bu sürümün sınırı

İlk sıralama ve açıklanabilir karşılaştırma katmanı hazırdır. Zaman içi kararlılık, bağımsız parti etkisi, güven aralıkları ve nedensel optimum henüz hesaplanmıyor. Bunlar veri ve sonraki deneylerle geliştirilecek. Düşük değer hedefi, uygulanabilirlik ve üretim maliyetleri ayrıca doğrulanmalıdır.

## Doğrulanan çalışma

30 Ekim'deki çalışmada 11 odaklı regresyon geçti. Son ayrıştırıcı ve grafik değişikliklerinden sonra etkilenen üç kontrol tekrar çalıştırıldı ve geçti. O tarihte kullanılan notebook'un yedi kod hücresi sırayla çalıştırıldı ve konsol çıktıları kaydedildi.

Gerçek CSV'deki 1.456 ölçüm, kaynak kayıt numarası ve liste konumuyla birebir doğrulandı; iki gerçek sıfır korundu. 128 kategori hücresinin dolu olanlarında skorlar Python standart istatistik kütüphanesiyle bağımsız yeniden hesaplandı; 10 ürünün ilk ve son adayları doğrulandı. 48 grafik üretildi: 6 genel, 10 ürün, 32 makine–ürün karnesi. U10 karşılaştırma karnesi ve kapsam–medyan–skor görünümü görsel olarak incelendi.

30 Ekim çalıştırmasının ortamında `openpyxl` eksikti. CSV tabloları ve raporlar tamamlandı. Çalışma kaydında Excel çıktısının atlandığı belirtildi.

Son örnek çalışmanın erişim noktası: [Güncel sonuçlar](SON_ANALIZ.md).
