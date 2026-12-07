# Makine–ürün–kategori analizi: yöntem ve ön inceleme raporu

24 Ekim 2026

## 1. Yönetici değerlendirmesi

Temel soru şu olmalı: **Aynı ürün ve makine koşulları altında, hangi kategori daha düşük ölçümler ve daha az değişkenlik gösteriyor; bu fark ne kadar büyük ve ne kadar belirsiz?** Ardından bu sonucun farklı makinelere, ürünlere ve dönemlere taşınıp taşınamadığı araştırılmalı.

Mevcut CSV’de C2 güçlü bir adaydır. Karşılaştırılabilir makine–ürün çiftlerinde medyanı diğer kategorilerden sürekli daha düşüktür veya bir çiftte eşittir. Bununla birlikte dağılım genişliği bakımından her çiftte birinci değildir. Dolayısıyla **“C2 genellikle düşük ve dar dağılımlı”** gözlemi destekleniyor; “her durumda en iyi, zaman içinde istikrarlı ve bu iyileşmenin nedeni C2” sonucuna henüz varılamaz.

İlk aşamadaki isteğe uygun olarak bu rapor, nihai otomatik seçim kodu yerine gerçek dosyanın ön incelemesini, örnek kodun sorunlarını ve önerilen analiz tasarımını sunar. İstatistiksel model, anlamlılık testi veya güven aralığı bu aşamada hesaplanmamıştır.

## 2. Gerçek dosyanın yapısı ve veri kalitesi

Kaynak: Kullanıcının sağladığı `temiz_ara_tablo.csv`. Kaynak dosya değiştirilmedi. Bir satır bir makine–ürün çiftidir. Kategoriler ayrı sütun çiftlerinde tutuluyor: `adet_C1` / `tum_degerler_C1`, …, `adet_C4` / `tum_degerler_C4`. Ayrı bir C ya da D sütunu yoktur; örnek koddaki kavramlar bu sütunlarda temsil ediliyor.

| Kontrol | Gözlenen sonuç |
|---|---:|
| Makine–ürün satırı | 32 |
| Makine | 8 |
| Ürün | 10 |
| Olası 8 × 10 kombinasyon içinden gözlenen | 32 / 80 |
| Her makinede gözlenen farklı ürün | 4 |
| Her ürünün gözlendiği farklı makine | 3–4 |
| Geçerli sayısal ölçüm | 1.456 |
| Olası satır–kategori hücresi | 128 |
| En az bir ölçüm içeren hücre | 110 |
| Boş liste `[]` | 12 |
| Eksik liste hücresi | 6 |
| Eksik `adet` hücresi | 22 |
| Adedi eksik, ölçüm listesi dolu hücre | 4 |
| Adedi dolu, liste uzunluğuyla uyuşmayan hücre | 1 |
| Yinelenen makine–ürün anahtarı | 0 |
| Eksik makine veya ürün anahtarı | 0 |
| Liste ayrıştırma hatası | 0 |

**Somut tutarsızlık:** M03–U09–C1 için bildirilen adet 14, ölçüm listesi uzunluğu 15’tir. Hangisinin doğru olduğu kaynaktan doğrulanmalı. Bu rapordaki betimsel özetlerde listedeki 15 ölçüm kullanılmıştır; bildirilen adet değiştirilmemiştir.

Dolu hücrelerde 3–26 ölçüm vardır. Dolayısıyla örnekteki `n ≥ 3` eşiği bu dosyada hiçbir dolu hücreyi elemez. Bu eşik, güvenilirliğin kanıtı olamaz.

C4 içinde iki adet sıfır vardır. Bunlar otomatik olarak silinmedi. Sıfırın gerçek ölçüm mü, cihaz alt sınırı mı, hata kodu mu olduğu öğrenilmelidir. Negatif ölçüm gözlenmedi. Aynı sayının tekrarlanması tek başına mükerrer kayıt kanıtı değildir; ölçüm çözünürlüğünden kaynaklanabilir.

## 3. İlk sayısal bulgular

### Ham ölçümler birleştirildiğinde

| Kategori | Ölçüm sayısı | Kapsanan çift | Ortalama | Medyan | Standart sapma | IQR | P90 |
|---|---:|---:|---:|---:|---:|---:|---:|
| C1 | 341 | 29 | 87,73 | 87,00 | 31,49 | 45,00 | 126,00 |
| C2 | 419 | 32 | 70,27 | 73,00 | 23,63 | 34,50 | 100,00 |
| C3 | 320 | 22 | 102,68 | 104,00 | 34,84 | 51,00 | 146,00 |
| C4 | 376 | 27 | 98,11 | 97,00 | 30,73 | 41,25 | 138,00 |

IQR = Q75 − Q25, yani ortadaki %50’lik ölçümlerin genişliği. P90, ölçümlerin yaklaşık %90’ının altında kaldığı sınırdır. Çeyrekler ve P90 doğrusal enterpolasyonla hesaplandı. Ölçümün birimi dosyada belirtilmemiştir.

Bu tablo genel görünümü verir. Ancak kategori kapsamları ve gözlem sayıları farklıdır. Ayrıca havuzlanmış standart sapma hem çift içindeki değişkenliği hem farklı ürün/makinelerin seviye farklarını içerir. **Bu tablo tek başına kategori etkisini izole etmez.**

### Aynı makine–ürün içinde karşılaştırıldığında

Her çiftte her kategori için ayrı medyan hesaplandı. Kategori listelerindeki elemanlar sıra numarasına göre eşleştirilmedi: listelerdeki birinci ölçümlerin aynı parça veya zamana ait olduğu bilinmiyor.

| Karşılaştırma | İkisi de gözlenen çift | C2 medyanı daha düşük | Eşit | Çift içi medyan farklarının medyanı |
|---|---:|---:|---:|---:|
| C2 − C1 | 29 | 28 | 1 | −17,00 |
| C2 − C3 | 22 | 22 | 0 | −38,00 |
| C2 − C4 | 27 | 27 | 0 | −30,00 |

Örneğin −17, karşılaştırılabilir 29 çiftteki `medyan(C2) − medyan(C1)` farklarının medyanıdır. Bütün ham ölçümlerin medyanları arasındaki farkla aynı istatistik değildir.

C2, 32 çiftin 31’inde tek başına en düşük medyana sahiptir. M01–U07’de C1 ve C2 medyanları 56 ile eşittir. C2, 32 çiftin 26’sında en küçük IQR’ye sahiptir. Kalan altı çiftte daha dar dağılımlı başka kategoriler vardır. Bu bulgu, düşük seviye ile düşük değişkenliğin ayrı değerlendirilmesi gerektiğini gösterir.

Dört kategorinin de gözlendiği yalnızca 16 çift vardır. Bu ortak alt kümede çift medyanları eşit ağırlıkla ortalandığında C1: 84,28; C2: 65,94; C3: 102,66; C4: 92,59 elde edilir. **Bunlar çift medyanlarının ortalamalarıdır.** Ortak kapsamda da C2 düşük görünmektedir; ancak eksik kategorisi olan diğer 16 çiftin davranışını bu sonuç temsil etmeyebilir.

### Görsel keşif özeti

![Kategori dağılımları, seviye–yayılım ilişkisi ve veri kapsamı](kesif_ozeti.png)

Soldaki ECDF, ölçümlerin belirli bir eşik altında kalan payını gösterir; histogram kutu genişliğine bağlı değildir. Ortada her nokta bir makine–ürün–kategori özetidir: sol alt bölge düşük medyan ve düşük IQR anlamına gelir. Sağdaki tabloda 0, **listeden elde edilen ölçüm sayısının sıfır olduğunu** gösterir; ölçüm değerinin sıfır olduğunu veya kategorinin teknik olarak uygulanabilir olduğunu söylemez. Eksik hücre ve boş liste bu grafikte aynı sayımla gösterilir, veri kalite raporunda ayrılır.

## 4. Analizden önce kesinleştirilmesi gereken tanımlar

| Gerekli bilgi | Neden belirleyici? |
|---|---|
| Ölçümün fiziksel/işletmesel anlamı ve birimi | Düşük değerin iyi olup olmadığını belirler. Hedef değer varsa amaç hedefe yakınlık olabilir. |
| C1–C4’ün anlamı | Ayar, reçete, operatör, kalite sınıfı veya sonuçtan türetilen etiket olması yorumu değiştirir. Sonuçtan türetilmişse döngüsel karşılaştırma riski vardır. |
| Bir liste elemanının temsil ettiği birim | Parça, deney, tekrar ölçüm ve parti farklı bağımsızlık yapıları taşır. |
| `adet` sütununun tanımı | Liste elemanı sayısı, toplam üretim veya örneklenen parça sayısı olabilir. Aynı anlamı taşıdığı varsayılmamalı. |
| Zaman, parti ve parça kimliği | Ardışık bağımlılık, tekrar ölçümler, bakım ve dönem etkileri için gerekir. |
| Kategori atama kuralı | Kategori zor ürünlerde veya arıza dönemlerinde seçiliyorsa sonuç karışabilir. |
| Uygulanabilir kategoriler | Veri olmaması ile kategorinin o üründe kullanılamaması ayrılmalıdır. |
| Kabul edilebilir sınır ve anlamlı fark Δ | İstatistiksel farkın üretim açısından değerini belirler. |
| Gelecekteki hedef üretim karışımı | Genel sonuçta hangi makine–ürünün ne ağırlık alacağını belirler. |

Bu bilgiler yokken sıralama keşifseldir. Özellikle ürünlerin doğal ölçeği farklıysa aynı birimdeki farklar bile aynı iş değerini taşımayabilir. Gerekirse ürünün teknik toleransına göre normalize edilmiş farklar ayrıca gösterilir.

## 5. Makine ve ürün ilişkisi nasıl modellenmeli?

Yapı **çaprazdır**: ürünler makinelere tekil olarak bağlı değildir. Ürünü makinenin altında yuvalanmış kabul etmek bu veri ilişkisini yanlış temsil eder.

Üç tamamlayıcı bakış öneriyorum:

1. **Çift içi karşılaştırma:** Aynı makine ve ürün içinde C2 ile alternatifleri karşılaştır. Ortak gözlenen koşullarda en anlaşılır başlangıç budur. Parti ve zaman farklılığını kendi başına gidermez.
2. **Dengelenmiş genel karşılaştırma:** Ortak bir makine–ürün kapsamı ve açık ağırlıklar kullan. Ölçüm ağırlıklı sonuç “gözlenen ölçümler için”, eşit çift ağırlıklı sonuç “her gözlenen çifte eşit ağırlık verildiğinde”, üretim hacmi ağırlıklı sonuç “hedef üretim için” sorusunu yanıtlar. Üçü aynı şey değildir. Ortak kapsamın dışında yapılan genellemeler ayrıca işaretlenmeli.
3. **Etkileşim analizi:** Kategorinin avantajı hangi ürünlerde veya makinelerde değişiyor? Genel ortalama iyi görünürken bazı alt gruplar kötüleşebilir. Önce fark grafikleri, ardından veri yeterliyse model kullanılmalı.

Model için kavramsal başlangıç:

`y[m,p,c,r] = μ + kategori[c] + makine[m] + ürün[p] + makine×ürün[m,p] + hata[m,p,c,r]`

Yeterli destek olduğunda kategori×makine ve kategori×ürün etkileri de değerlendirilir. Parti/tekrar ölçüm etkileri kimlikleri varsa eklenir. Bu denklem otomatik uygulanacak nihai model değildir: sabit/rastgele etkiler hedef popülasyona göre seçilmeli; tasarım matrisinin tanımlanabilirliği, bağlantılılık, yakınsama ve kategoriye göre değişen hata yayılımı incelenmelidir. 8 makine, 10 ürün ve seyrek kombinasyonlarla bütün etkileşimleri aynı anda serbest bırakmak aşırı uyuma yol açabilir.

Yalnızca mevcut makineler hakkında karar veriliyorsa sabit makine etkileri anlaşılır olabilir. Yeni makineler/ürünlere genelleme hedefleniyorsa kısmi havuzlama kullanan çapraz karma modeller değerlendirilebilir. Az seviyeli rastgele etkilerin varyans tahminleri belirsiz olabilir. Model seçiminde karmaşıklık gösterisi yerine yorumlanabilirlik ve veri desteği esas alınmalı. [Statsmodels karma model açıklaması](https://www.statsmodels.org/dev/mixed_linear.html)

**Simpson paradoksu riski:** Kategori kolay ürünlerde daha sık kullanılıyorsa havuzlanmış sonucu düşük çıkabilir. Bu dosyada çift içi farkların da C2 lehine olması bu belirli açıklamayı zayıflatır; bilinmeyen parti, zaman ve atama etkilerini ortadan kaldırmaz. Nedensellik için uygun biçimde dengelenmiş ve mümkünse randomize üretim denemesi gerekir.

## 6. Eksik veriye yaklaşım

NaN normal olabilir. Analizin görevi her NaN’ı doldurmak değil, neyi temsil ettiğini korumaktır.

| Durum | Önerilen işlem |
|---|---|
| Liste eksik | Ölçüm bilinmiyor olarak koru; nedenini mümkünse kaydet. |
| Liste `[]` | Dosyada kayıtlı ölçüm yok. Yapılmadı/uygulanamaz ayrımı için ek bilgi gerekir. |
| Liste dolu, adet eksik | Ölçüm sayısını listeden ayrı bir alanda hesapla. Kaynak adedi tahminen doldurup üstüne yazma. |
| Liste–adet uyuşmazlığı | Sorun kaydı oluştur; kaynak doğrulaması yapılana kadar işaretle. |
| Liste içinde eksik eleman | Bilinen eksik ölçüm olarak say; kullanılabilir ölçüm sayısını ayrı tut. |
| Ayrıştırılamayan metin | Veri hatası olarak raporla. Sessizce boş listeye çevirme. |
| Gerçek 0 | Alan tanımı aksini göstermedikçe geçerli ölçüm olarak koru. |

Kategoriye göre kapsam belirgin farklı: C2 32, C3 yalnızca 22 çiftte gözleniyor. Eksiklik rastgele mi, kategori belirli ürünlerde uygulanmıyor mu, başarısız ölçümler mi kayboluyor? Bu mekanizma dosyadan kesin belirlenemez. Eksiklik oranlarını makine, ürün ve kategori bazında göster; tam ortak kapsam, ikili ortak kapsam ve tüm gözlemleri kullanan analizlerin duyarlılığını karşılaştır.

Eksik sonuçları grup ortalamasıyla doldurmak dağılımı yapay biçimde daraltabilir. Bu proje için varsayılan işlem olmamalı. Uygulanamaz kategoriler de tahminle karar havuzuna eklenmemeli.

## 7. “Düşük” ve “istikrarlı” için ölçüm seti

| Boyut | Öncelikli ölçüler | Yorum |
|---|---|---|
| Ölçüm düzeyi | Medyan, ortalama | Medyan uç değerlere dayanıklıdır; ortalama toplam maliyet/yük için anlamlı olabilir. |
| Dağılım genişliği | IQR, MAD, standart sapma | MAD = medyandan mutlak sapmaların medyanı. Ölçüler farklı özellikleri yakalar. |
| Kötü kuyruk | P90, gerekirse P95, üst sınır aşım oranı | Nadir yüksek değerlerin operasyonel riskini gösterir. Küçük n’de kuyruk tahmini çok belirsizdir. |
| Veri desteği | Ölçüm, bağımsız parça/parti, makine ve ürün sayısı | Çok tekrar ölçümü çok bağımsız kanıtla karıştırmayı önler. |
| Karşılaştırma | Mutlak fark, uygun olduğunda yüzde fark ve aralık | Yüzde farkta referans açık olmalı; sıfıra yakın paydada kullanılmamalı. |
| Zaman içi kararlılık | Zaman sıralı grafik, uygun kontrol grafiği, otokorelasyon | Zaman veya doğrulanmış üretim sırası olmadan ölçülemez. |

CV = standart sapma / ortalama yalnızca anlamlı sıfırı olan uygun oran ölçeğinde ve sıfırdan yeterince uzak pozitif ortalamalarda yorumlanmalı. Düşük ortalamayı hedeflerken CV’yi ana karar ölçütü yapmak ters teşvik yaratabilir.

Dar bir kutu, zaman içinde kararlı süreç kanıtı değildir. NIST süreç kararlılığını dağılımın zaman boyunca değişmemesiyle ilişkilendirir. Teknik sınırlar ve süreç varsayımları doğrulanmadan Cp/Cpk eklenmemeli. [NIST süreç kararlılığı](https://www.itl.nist.gov/div898/handbook/ppc/section4/ppc45.htm), [NIST süreç yeterliliği](https://itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)

## 8. Belirsizlik, testler ve gizli örüntüler

Öncelik bir p-değeri listesi üretmek değil, farkların büyüklüğünü ve belirsizliğini göstermek olmalı. Her karşılaştırma için etki büyüklüğü, aralık ve bağımsız veri kapsamı raporlanmalı.

- Yeniden örnekleme, bağımsızlık birimine göre yapılmalı. Aynı parçanın tekrarları veya aynı partinin bağımlı ölçümleri tek tek bağımsızmış gibi bootstrap edilmemeli. Çapraz makine–ürün yapısı için tasarıma uygun çok düzeyli/model temelli yöntem gerekebilir; yalnızca çiftleri bağımsız saymak da her hedef için doğru değildir.
- 3 ölçümden elde edilen IQR/P90 çok oynaktır. Bootstrap küçük veri eksikliğini gidermez. Örneklem planı, tespit edilmek istenen Δ, ölçüm varyasyonu ve bağımsız parti sayısına dayanmalı.
- Basit tek yönlü ANOVA veya Kruskal–Wallis bütün ham ölçümlere uygulanıp makine/ürün bağımlılığı göz ardı edilmemeli. Kruskal–Wallis de genel durumda yalnızca medyan farkını test eden bir yöntem değildir.
- Çift içi özetlere dayalı işaret/Wilcoxon gibi yöntemler, ancak bağımsızlık ve ilgili dağılım varsayımları uygun olduğunda yardımcı olabilir. Bir test adı, çapraz bağımlılık sorununu çözmez.
- Çok sayıda ürün/makine/kategori karşılaştırmasında doğrulayıcı hipotezler önceden belirlenmeli. Amaç doğrulamaysa Holm, geniş keşifse uygun FDR kontrolü düşünülebilir. “Anlamlı değil” sonucu eşitlik kanıtı değildir; pratik eşdeğerlik için Δ tabanlı ayrı değerlendirme gerekir.

Aranacak örüntüler: kategori avantajının ürüne/makineye bağlı değişmesi; yüksek seviyenin yüksek yayılımla birlikte görülmesi; çok tepeli dağılımların parti/ayar karışımına işaret etmesi; eksikliğin belirli kategorilerde yoğunlaşması; uç ölçümlerin belirli koşullarda kümelenmesi. Her bulgu önce bir hipotezdir. Gizli kümeleri “fiziksel mekanizma” diye adlandırmadan üretim bilgisiyle doğrulamak gerekir. Makine/ürün kodlarına sayısal sıra verip korelasyon hesaplamak anlamlı değildir.

Yeni veriyle doğrulamada hedefe uygun ayrım yapılmalı: gelecek performans için sonraki dönem; yeni ürün için dışarıda bırakılmış ürün; yeni makine için dışarıda bırakılmış makine. Aynı grubun ölçümlerini rastgele eğitim/teste bölmek genelleme başarısını abartabilir.

## 9. Kategori seçimi için önerilen karar kuralı

Mevcut `medyan + IQR + 0,5 × std` skoru aynı birimdeki ölçüleri toplar; boyutsal olarak mümkündür. Fakat ağırlıklar bir iş tercihi olup istatistiksel zorunluluk değildir. IQR ve standart sapma yayılımı iki kez cezalandırır. Standart sapma içerdiği için skor bütünüyle robust da değildir.

İlk tercih **Pareto karşılaştırması** olsun: Bir kategori diğerinden hem seviye hem yayılım bakımından daha kötü değil ve en az birinde daha iyiyse, o alternatife üstün denebilir. Çelişen durumlarda tek bir kazanan zorlanmamalı.

Operasyonel seçim için öneri:

1. Teknik olarak uygulanabilir kategorileri belirle.
2. Veri desteği ve belirsizliği karar için yetersiz olanları “veri yetersiz” olarak işaretle.
3. Üst sınır aşım riski gibi zorunlu koşulları uygula.
4. Kalanlarda medyan ve IQR değerlerini birlikte karşılaştır; fark Δ’dan küçük veya belirsizse “ayırt edilemiyor” sonucunu kullan.
5. Tek skora ihtiyaç varsa ağırlıkları maliyet/tolerans bilgisiyle tanımla ve farklı ağırlıklarda sıralamanın değişip değişmediğini göster.

Yeterli kanıt yokken yine de bir kategori seçen geri dönüş mekanizması yerine öneriyi boş bırakmak daha açıklayıcıdır. “Tek uygulanabilir kategori”, “düşük veri”, “eşdeğer adaylar” ve “desteklenen öneri” ayrı durumlar olmalı. Yeniden örneklemelerde birinci olma sıklığı hesaplanırsa bunun gerçek dünyada en iyi olma olasılığı olmadığı belirtilmeli.

## 10. Örnek kodun somut incelemesi

| Sorun | Etki | Önerilen düzenleme |
|---|---|---|
| `row['a']`, `row['b']` kullanımı | Gerçek CSV’de bu alanlar yok; `KeyError` oluşur. | Açık şema eşlemesi ve zorunlu sütun kontrolü. |
| Detay grafiğinde `analiz_df['aE']` | Beklenen anahtarla tutarsız; fonksiyon çalışmaz. | Tek merkezden yönetilen kolon adları. |
| Ayrıştırma hatasını `[]` yapmak | Bozuk veri ile veri yokluğu birleşir. | Durum, hata nedeni, kaynak satırı ve kategori kaydı. |
| Liste içindeki metin `nan` | `ast.literal_eval` bunu sayısal NaN olarak yorumlamaz; bütün hücre kaybolabilir. | İzin verilen kaynak biçimini tanımla; hatalı hücreyi görünür tut. |
| `float` dönüşümlerinde sınırlı hata yakalama | Beklenmeyen eleman tipleri işlemi durdurabilir. | Tip, sonluluk, boolean ve eksik eleman kontrolleri. |
| `adet_*` alanlarının kullanılmaması | Veri mutabakatı yapılmaz. | Bildirilen adet ve kullanılabilir n ayrı tutulmalı. |
| `n=1` iken skor içinde sd=0 | Tek ölçüm yapay olarak çok kararlı görünebilir. | Yayılım ve seçim için yetersiz veri durumu. |
| `n≥3` için “güvenilir” etiketi | Güvenilirlik ölçülmeden ilan edilir. | Betimsel destek ile karar yeterliliğini ayır. |
| Skorun sıralamadan önce yuvarlanması | Küçük farklar ve eşitlikler yanlış ele alınabilir. | Tam hassasiyetle hesapla, gösterimde yuvarla. |
| Eşitlikte ilk kategoriyi seçme | Sütun sırasına bağlı sahte kazanan. | Eşitlik/pratik eşdeğerlik kaydı. |
| Her satırın bağımsız çift sayılması | Tekrarlı anahtar gelirse çiftler bölünür; `.iloc[0]` yanlış özet seçebilir. | Anahtar tekilliği kontrolü ve açık birleştirme kuralı. |
| Genel histogramda ham frekans | Fazla gözlemli kategori görsel olarak baskın olur. | ECDF veya kategori içinde normalize dağılım; n/kapsam etiketleri. |
| Küçük gruplarda KDE | Sahte tepe ve aşırı kesinlik izlenimi. | Noktalar ve ECDF; KDE yalnız yeterli destekle. |
| “Kazanma sayısı” grafiği | Rakip kapsamı ve belirsizlik görünmez. | Uygun karşılaştırma sayısı, beraberlik ve yetersizlik birlikte gösterilmeli. |
| En yoğun 10 çiftin seçimi | Seyrek ama riskli koşullar gözden kaçabilir. | Yoğunluk yanında yüksek risk, düşük kapsam ve farklı davranan çiftleri de seç. |
| `warnings.filterwarnings('ignore')` | Hesaplama/model uyarıları gizlenir. | Uyarıları kaydet; yalnız anlaşılan özel uyarıları hedefli yönet. |

Tukey kuralıyla işaretlenen ölçümler otomatik silinmemeli. Özellikle nadir yüksek değerler kararın asıl konusu olabilir. Alan bilgisiyle doğrulanmış veri hataları ayrı tutulmalı; gerekirse uç değerlerle ve uç değerler olmadan duyarlılık karşılaştırılmalı.

## 11. Nihai çıktı paketi nasıl olmalı?

**Yönetici özeti:** Hangi kategori hangi koşullarda avantajlı; fark kaç birim; belirsizlik ve veri açığı ne? Tek bir genel sıralama yerine koşula bağlı sonuçlar.

**Karar tablosu:** Makine, ürün, kategori, kullanılabilir n, bağımsız parti sayısı, medyan/IQR/P90, referansa fark, belirsizlik aralığı, uygulanabilirlik ve karar durumu. Henüz bulunmayan bilgiler “bilinmiyor” kalmalı.

**Öncelikli grafikler:**

| Grafik | Yanıtladığı soru |
|---|---|
| Kapsam ve eksiklik ısı haritası | Nerelerde karşılaştırma yapabiliyoruz? |
| ECDF ve gerekirse boxplot + gerçek noktalar | Dağılımın tamamı ve kuyruklar nasıl? |
| Çift içi fark grafiği; uygun aralıklarla | Avantaj kaç birim, tutarlı mı? |
| Medyan–IQR Pareto görünümü | Düşüklük ve yayılım arasında ödünleşim var mı? |
| Ürüne/makineye göre fark panelleri | Kategori avantajı hangi koşullarda değişiyor? |
| Zaman bilgisi gelince süreç grafikleri | Kayma, dönem etkisi veya bağımlılık var mı? |

Kategori renkleri bütün grafiklerde sabit kalmalı. Ortak ölçek kullanılmalı; farklı ölçek zorunluysa açıkça yazılmalı. Grafiklerde birim, n, kapsam ve ham/düzeltilmiş ayrımı bulunmalı. Güven aralığı ile ölçümlerin dağılım aralığı karıştırılmamalı.

**Teknik ek:** Veri sözlüğü, eksiklik nedenleri, kalite sorunları, kullanılan formüller, ağırlıklar, analiz kapsamı, yazılım sürümleri ve varsa rastgelelik tohumu. Model kurulursa varsayım/yakınsama incelemesi ve duyarlılık sonuçları eklenmeli.

## 12. Önerilen uygulama sırası

Önce ölçüm ve adet tanımlarını, kategori anlamlarını ve uygulanabilirlik bilgisini kesinleştir. Ardından liste–adet tutarsızlığını çöz ve tek ölçüm birimine dayalı uzun veri yapısını tasarla: makine, ürün, kategori, ölçüm, kaynak satır, liste konumu; mümkünse zaman, parti ve parça kimliği. Liste konumu, doğrulanmadan zaman veya ölçüm eşleştirme kimliği kabul edilmemeli.

İkinci aşamada bu rapordaki betimsel özetleri çift bazında genişlet; belirsizliği veri tasarımına uygun yöntemlerle değerlendir. Yalnız sonra çapraz model ve etkileşimlerle genel örüntüyü araştır. Karar eşiklerini üretim maliyeti ve toleransla belirle, sonucu ayrı bir dönem/denemede doğrula.

Bugünkü veriyle en yararlı takip sorusu şudur: **C2’nin düşük medyan avantajı hangi bağımsız partilerde ve üretim koşullarında korunuyor; C2’nin en dar dağılıma sahip olmadığı altı çiftte hangi alternatif daha uygun?** Bu soru hem genel bulguyu doğrular hem tek bir kategori seçiminin saklayabileceği yerel farkları ortaya çıkarır.

### Doğrulama kapsamı

CSV şeması, anahtar tekilliği, liste ayrıştırması, liste/adet mutabakatı, kategori kapsamı, betimsel istatistikler ve minimumlardaki eşitlikler kontrol edildi. Üç panelli grafik görsel olarak incelendi. Kaynak CSV değiştirilmedi; nihai analiz yazılımı veya istatistiksel doğrulama modeli oluşturulmadı.
