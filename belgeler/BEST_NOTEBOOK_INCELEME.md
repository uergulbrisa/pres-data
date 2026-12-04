# best.ipynb — Güncel kodun yapısı ve anlamı

> Tarihsel inceleme: Bu belge geliştirme öncesi `6ab29f83af57…` sürümünü anlatır. Notebook daha sonra güncellendi. Yeni davranış ve kullanım için [güncelleme notlarına](BEST_GUNCELLEME_NOTLARI.md) bakın.

İnceleme tarihi: 30 Ekim 2026. Bu belge kodu anlamaya yöneliktir; uygulama değişikliği veya yeni analiz deneyi değildir.

İncelenen dosya: `best.ipynb`. Tek kod hücresi, 868 kaynak satırı. SHA-256: `6ab29f83af5712fd557bb0e3315bfc6374d08e6b12a6c5da9163e575b3b0e9d3`. Aşağıdaki satır numaraları notebook JSON dosyasının değil, ilk hücre içindeki Python kaynağının satırlarıdır.

## 1. Kodun ana fikri

Kod, kategori başına sayı listeleri taşıyan bir CSV’yi **kullanıcının seçtiği gruplama düzeyinde** inceleyen bir raporlama akışı olarak tasarlanmış. Her grup için kategori dağılımları hesaplanıyor; özel skorla kategoriler sıralanıyor; karar tablosu, genel grafikler ve altı panelli grup karneleri hazırlanıyor.

İlk örnekteki sabit makine–ürün ikilisine bağlı yapı, `HEDEF_SUTUN` üzerinden genelleştirilmiş. Böylece aynı rapor mantığı ürün, makine veya bunların birleşimi üzerinden kullanılabiliyor. Otomatik kategori keşfi dört kategoriye sabitlenmiş değil.

Buradaki genellik, **aynı beklenen sütun düzenini taşıyan farklı CSV’lere ayar değiştirerek uygulanma** anlamında. Kod bir klasördeki bütün CSV’leri otomatik sırayla analiz etmiyor; keyfî her CSV şemasını veya ham C/D biçimindeki tabloları da otomatik dönüştürmüyor.

## 2. Ayarlar ve girdi sözleşmesi

| Ayar | Kaydedilmiş değer | Görevi |
|---|---|---|
| `CSV_DOSYA_ADI` | `temiz_ara_tablo.csv` | Tek çalıştırmanın girdi dosyası. |
| `HEDEF_SUTUN` | `b` | Tek kolon veya kolon listesiyle analiz birimini belirler. |
| `OZEL_CIKTI_KLASORU` | `None` | Verilmezse grup etiketi ve gün üzerinden klasör üretir. |
| `MIN_GUVENILIR_ADET` | `3` | Öncelikli aday havuzuna girme sayım eşiği. |
| `DETAY_GRAFIK_URET` | `True` | Grup karnelerini açar/kapatır. |
| `MAKSIMUM_DETAY_GRAFIK` | `None` | Varsayılan bütün gruplar; sayı verilirse en çok ölçümlü ilk gruplar. |
| `CEZA_KATSAYISI` | `1.0` | Üst yayılım cezasının ağırlığı. |

CSV okuma UTF-8 BOM desteğiyle başlıyor; yalnız kodlama hatasında Latin-1 deneniyor. Sütun başlıklarının çevresindeki boşluklar temizleniyor. Ayraç ve ondalık biçimi otomatik tanınmıyor. Kimlik kolonları okuma sırasında metne zorlanmadığı için baştaki sıfırlar, sonradan `astype(str)` uygulanmadan önce kaybolabilir.

Kategoriler `tum_degerler_X` veya `X_tum_degerler` başlıklarından bulunuyor. `adet_X` sütunları analizde kullanılmıyor; adet yeniden listeden hesaplanıyor. Dolayısıyla kaynakta bildirilen adet ile okunabilen ölçüm sayısı karşılaştırılmıyor.

Kaydedilmiş `HEDEF_SUTUN='b'`, önceki örneğimizdeki `MAKINE_KODU` / `URUN_KODU` başlıklarıyla doğrudan uyumlu değil. Bu ayarın ilgili CSV’nin gerçek kolonlarına göre değiştirilmesi bekleniyor. Varsayılan CSV yolu da notebook’un çalışma dizinine göre çözülür.

## 3. Veri akışı ve ara tablolar

1. **Grup kimliği hazırlanır.** Tek kolonda o kolon kullanılır; çoklu kolonda değerler ` | ` ile birleştirilir. Tek kolon eksikleri özel bir boş değer etiketiyle temsil edilir. Çoklu modda eksik parçalar birleşik metin içinde kalabilir.
2. **Liste sütunları bulunur.** Her kategori bir liste sütununa bağlanır. Aynı kategoriye denk gelen birden fazla başlık varsa sözlükte son eşleme öncekini örtebilir.
3. **Listeler grup içinde havuzlanır.** Aynı hedef gruba ait bütün satırların aynı kategori listeleri birleştirilir.
4. **`analiz_df` oluşturulur.** Her grup için tek satır; kategori metrikleri, kazanan ve skor farkları sütunlarda yer alır.
5. **`uzun_df` oluşturulur.** Her sayısal ölçüm ayrı satır: grup, kategori, değer ve kategori içi sıra.
6. **`skor_df` oluşturulur.** Her dolu grup–kategori için tek satır: toplam skor, taban, ceza, adet, medyan ve aday eşiği bayrağı.
7. **Tablolar ve grafikler kaydedilir.** Detaylar ölçüm sayısına göre büyük gruptan küçüğe üretilir.

**Gruplama seçimi analitik soruyu değiştirir.** `URUN_KODU` seçilirse U10’un M04/M06/M08 ölçümleri kategori içinde birleşir. `MAKINE_KODU` seçilirse makinenin farklı ürünleri birleşir. İki kolon birlikte seçilirse her makine–ürün çifti ayrı kalır.

Tek kolon modunda diğer makine/ürün kimliği uzun tabloda korunmuyor. Çoklu modda da ayrı kolonlar yerine birleşik metin tutuluyor. Bu nedenle mevcut kod, ürünün bütün makinelerdeki toplam görünümünü veya tek çiftin görünümünü verir; **aynı ürünün makineye göre kategori davranışını otomatik etkileşim analiziyle açıklamaz**. Önceki U10 incelememizdeki soruyla farkı burada.

`kategori_ici_sira`, havuzlanmış listenin yeniden numaralandırılmasıdır. Kaynak satır kimliği, parça kimliği veya zaman sırası değildir.

## 4. Hesaplanan istatistikler

Seviye için min, max, ortalama, medyan ve Q10/Q25/Q75/P90; yayılım için örneklem standart sapması, IQR, MAD ve sağ-MAD hesaplanıyor. CV, robust CV ve aykırı değer oranı da ekleniyor.

MAD, `medyan(|x−medyan(x)|)` olarak hesaplanıyor. Robust CV’de MAD önce 1,4826 ile ölçekleniyor ve mutlak medyana bölünüyor. Medyan sıfır olduğunda IQR/mutlak ortalamaya geçiliyor; dolayısıyla aynı sütunun tanımı bu özel durumda değişiyor.

Sağ-MAD, medyana eşit veya büyük değerlerin medyandan farklarının medyanıdır. Medyana eşit tekrarlar bu alt kümeye sıfır olarak girer; bu yüzden her zaman “üst kuyruk riski” gibi yorumlanamaz. Sağ-MAD, SD, MAD ve CV’ler tabloya yazılıyor; **ana skorda doğrudan kullanılmıyor**.

Aykırı değer işaretleme sırası:

- MAD pozitifse `0,6745 × |x−medyan| / MAD > 3`.
- MAD sıfır, IQR pozitifse Tukey sınırları.
- İkisi de sıfırsa bütün ölçümler işaretsiz kabul ediliyor. Örneğin çok sayıda aynı değer ve az sayıda uç ölçüm bu durumda işaretlenmeyebilir.

Aykırı değerler sayılıyor, silinmiyor. Sonlu olmayan ölçümler istatistik aşamasında eleniyor. Tek ölçüm için raporlanan SD NaN; skorun yüzdelikleri yine hesaplanabiliyor.

## 5. Yeni skorun matematiksel anlamı

`B = 0,20Q10 + 0,40Q25 + 0,40Medyan`

`U = 0,25(Q75−Medyan) + 0,15(P90−Medyan)`

`S = B + λU`, burada `λ = CEZA_KATSAYISI`.

Kodda farklar `max(..., 0)` ile korunuyor; geçerli yüzdeliklerde Q75 ve P90 zaten medyandan küçük değildir.

Genel açılım:

`S = 0,20Q10 + 0,40Q25 + (0,40−0,40λ)Medyan + 0,25λQ75 + 0,15λP90`

**Varsayılan λ=1 için:**

`S = 0,20Q10 + 0,40Q25 + 0,25Q75 + 0,15P90`

Medyan toplam skordan cebirsel olarak çıkar. Yine de taban ve ceza bileşenlerinin ayrı gösteriminde yer alır; ayrıca eşit skorda sıralama ölçütüdür.

Bu skor, düşük konumu ve yüksek taraftaki değerleri birlikte değerlendiren bir **ağırlıklı yüzdelik ölçütüdür**. Simetrik değişkenliğin saf ölçüsü, zaman içi kararlılık veya istatistiksel güven düzeyi değildir. Alt yüzdeliklerin düşmesini ödüllendirir; düşük değerler istenmeyen durumdaysa bu tercih uygun olmayabilir. “ECDF uyumlu” ifadesi bütün dağılımın karşılaştırıldığı anlamına gelmez; sadece seçilen yüzdelikler kullanılıyor.

λ büyüdükçe üst yayılım daha fazla cezalandırılır. λ>1 olduğunda açılımdaki medyan katsayısı negatif olur; böyle bir ayarın yorumunu yalnız “daha fazla istikrar” diye basitleştirmemek gerekir. Mevcut kod katsayının aralığını doğrulamıyor.

Metrikler fonksiyonda üç basamağa yuvarlanarak dönüyor. Sıralama da bu yuvarlanmış skorlarla yapılıyor; çok yakın adaylarda hassasiyet önem kazanabilir.

## 6. Seçim mantığı ve skor farkları

Önce en az üç ölçümü olan kategoriler seçiliyor. Böyle aday varsa daha az ölçümlü olanlar seçim havuzuna girmiyor. Hiçbiri eşiği aşmıyorsa dolu kategorilerden yine seçim yapılıyor ve düşük veri etiketi yazılıyor.

Sıralama anahtarları: **skor → medyan → IQR → daha yüksek adet**. Bunların hepsi eşitse kategori sırası belirleyebilir; ayrı beraberlik sonucu üretilmiyor.

Karar tablosu kazananı, ikinci adayı, son adayı ve şu ölçüleri içeriyor:

- Birinci–ikinci skor farkı: ikinci skor eksi seçilen skor.
- Max–min skor farkı: seçim havuzunun son skoru eksi ilk skoru.
- Max/min skor oranı: seçilen skor pozitifse son skorun ilk skora oranı.
- Bütün dolu kategorilerin skor sıralaması.

Bu farklar **skor ayrışmasıdır**; güven aralığı, anlamlılık veya pratik önemin kanıtı değildir. `n≥3` de hesaplanan bir güven seviyesi değil, kullanıcının belirlediği sayım eşiğidir.

Önemli bir kapsam ayrımı var: kazanan/ikinci/en kötü ve max–min farkı filtrelenmiş havuzdan, `SKOR_SIRALAMA_OZETI` bütün dolu kategorilerden geliyor. Detay grafiğinin altıncı paneli de bütün dolu kategorilerin mutlak en küçük skorunu referans alıyor. Bu yüzden düşük adetli bir kategori daha küçük skora sahipse panelde sıfır fark o kategoride bulunabilir; yeşil “seçilen” kategorinin farkı sıfır olmayabilir. Bu, mevcut kodun iki farklı aday kapsamı kullandığının sonucudur.

## 7. Amaçlanan çıktı paketi

**Tablolar:** Karar ve bütün kategori istatistikleri CSV/XLSX; ölçüm düzeyindeki uzun tablo CSV. Excel yazımı `openpyxl` gerektiriyor ve CSV kaydından sonra yapılıyor; Excel aşamasında hata oluşursa sonraki grafik aşamalarına geçilmeyebilir.

**Altı genel grafik:**

1. Bütün ölçümlerin histogram/KDE ve boxplot görünümü.
2. Kategori kazanma sayıları.
3. Genel ECDF.
4. Grup×kategori medyan ısı haritası; en fazla 80 grup koşuluyla.
5. Kategori skorları ve ilk–ikinci / max–min farklarının iki panelli ısı haritası; en fazla 80 grup koşuluyla.
6. Kategorilerin gruplar arasındaki skor dağılımı ve en büyük skor farkına sahip ilk 25 grup.

**Her grup için altı panelli karne:**

1. Histogram/KDE.
2. Boxplot ve gerçek noktalar.
3. Taban + katsayıyla ağırlıklandırılmış ceza sütunları.
4. ECDF; Q25/medyan/P90 yatay referansları.
5. Medyan ve Q25–Q75 aralığı. Çubuklar güven aralığı değildir.
6. En düşük ham skora olan farklar.

Genel ham dağılımlar çok ölçümlü gruplardan daha çok etkilenir; skor dağılımında ise dolu her grup–kategori bir noktadır. Bunlar farklı ağırlıklandırma düzeyleridir. Histogramlarda `stat='count'` kullanılıyor; `common_norm=False` sayımları kategori içinde yüzdeye dönüştürmüyor.

Palette aynı çalıştırma içinde kategori rengi korunuyor. Farklı CSV’lerde kategori kümesi değişirse alfabetik sıralamaya bağlı renk eşleşmesi de değişebilir. Ayrı karneler için ortak ölçüm ekseni sınırı tanımlanmıyor.

Varsayılan klasör adı grup etiketi ve günü içeriyor; girdi CSV kimliğini veya ayrı çalıştırma kimliğini içermiyor. Aynı gün aynı gruplamayla farklı CSV çalıştırılırsa aynı adlı çıktılar üzerine yazılabilir. Bu durum birikimli deney hedefimiz açısından önemlidir; şu aşamada yalnız tespit edildi.

## 8. Kaydedilmiş dosyanın çalışabilirlik durumu

Notebook içindeki kod, amaçlanan yapının okunabildiği fakat **mevcut kaydedilmiş haliyle çalışmayan** bir sürümdür:

- 868 satır içinde girintili satır sayısı sıfır. `if` gövdesi 41. satırda `IndentationError` oluşturuyor.
- Notebook’un kayıtlı tek çıktısı da aynı hatadır. Başarılı tablo/grafik çıktısı notebook içinde kayıtlı değil.
- Bazı bölüm ayraçları ve açıklamalar yorum işareti olmadan Python kaynağında duruyor; örneğin 216–218 ve 233.
- Bazı tek satırlık metinler fiziksel satır sonuyla bölünmüş; örneğin 196–197 ve 713–714.
- Karar sütunları listesinin birleşiminde `+` işleçleri eksik; 393–418.

Dolayısıyla aşağıdaki ayrıştırma gözlemleri bütün notebook çalıştırılarak elde edilmedi. Kaynaktaki regex sabiti tek başına incelendi.

### Sayı ayrıştırıcısının gerçek davranışı

Kaynak, hücredeki bütün sayıları kayıpsız alma niyeti taşıyor. Ancak 71. satırdaki ifade:

`[-+]?\d.?\d+(?:[eE][-+]?\d+)?`

Burada `.` herhangi bir karakteri eşler; ondalık noktası olarak kaçırılmamıştır. Desen tek basamaklı sayılar için de güvenilir değildir.

| Hücre metni | Mevcut regex ve float dönüşümünün sonucu |
|---|---|
| `[4, 8, 12]` | `[12]` |
| `[1,2,3]` | `[]` |
| `[82, 105, 59]` | `[82, 105, 59]` |
| `[12.5, 3.14, -12.5]` | `[12, 3.14, -12]` |
| `[0, 5, 9]` | `[]` |
| `[1e-3, 2e3]` | `[2000]` |

Önceki Deney 001 kaynak kopyasının bütün kategori listelerine yalnız bu kural uygulandığında **1.456 yerine 1.451 ölçüm** korunuyor; beş hücrenin listesi değişiyor. Örneğin M01–U01–C4’teki gerçek 0 atlanıyor. Bu kontrol güncel başka bir CSV’nin sonucu değildir; mevcut kuralın bilinen önceki veri üzerindeki etkisidir.

Eksik, boş ve geçersiz metin durumları da ayrıştırıcıda çoğunlukla aynı boş liste sonucuna gider. Yeni bir CSV’de sessiz veri kaybının adet, yüzdelik, skor ve kategori seçimine taşınabilmesi nedeniyle bu noktayı sonraki geliştirmelerden önce bilinmesi gereken bir mevcut durum olarak kaydediyorum.

## 9. Bundan sonraki çalışmalar için anladığım temel

Güncel yaklaşım, **ayarlanabilir gruplama + otomatik kategori tanıma + açıklanabilir skor bileşenleri + standart çıktı paketi** üzerine kurulu. Üzerine eklenecek çalışmalar bu kullanımı korumalı.

Önceki konuşmalarımızdaki ürün–makine etkileşimleri, dağılımın farklı bölgelerindeki karşıtlıklar, belirsizlik ve birikimli deney takibi henüz bu dosyanın otomatik akışının parçası değil. Bunları mevcutmuş gibi değerlendirmiyorum. Bu incelemede özellik eklenmedi, girinti düzeltilmedi, notebook yeniden çalıştırılmadı.

Doğrulama kapsamı: Notebook JSON’u ve bütün kaynak satırları okundu; kayıtlı hata incelendi; kaynak yalnız sözdizimi derlemesiyle kontrol edildi; regex kuralı yedi küçük örnekte ve önceki veri kopyasında sınandı. Notebook kaynak dosyası değiştirilmedi.
