# Deney 002 — Aynı ürün, farklı makine ve C kategorileri

25 Ekim 2026

## Ana bulgu

**U10 için C2’nin rolü makineye göre değişiyor. M04’te C1’e yakın tipik değerlerle daha dar bir dağılım sağlarken, M06 ve M08’de hem tipik değer hem yayılım bakımından C1’den daha düşük sonuçlar gösteriyor.** Aynı ürün için “hangi kategori iyi?” sorusunun yanında “hangi makinede, dağılımın hangi bölgesinde iyi?” sorusu da gerekli.

Bu rapordaki “daha düşük” ifadesi ölçüm değerini anlatır. Operasyonel olarak daha iyi sayılabilmesi, düşük değerin gerçekten amaç olduğunun ve diğer üretim koşullarının uygunluğunun doğrulanmasına bağlıdır. Kategori ataması, zaman ve parti kimlikleri bilinmediğinden çıkarımlar gözlenen dağılımlara ilişkindir.

## 1. Odağı nasıl seçtik?

Deney 001’in kaynak kopyası ve 1.456 ölçümlük uzun tablosu kullanıldı. Önceki deney değiştirilmedi.

| Makine | Toplam ölçüm |
|---|---:|
| M01 | 245 |
| M08 | 212 |
| M07 | 195 |
| M06 | 181 |
| M04 | 179 |
| M03 | 175 |
| M05 | 153 |
| M02 | 116 |

En çok makinede gözlenen ürünler U02 ve U05’tir: ikisi de dört makinede üretilmiştir. U02’de 194, U05’te 187 ölçüm bulunur. Eşit kapsam içinde daha fazla ölçüm desteği olduğu için **U02** seçildi. Bu, ürünün önem veya üretim hacmi sıralaması değildir; ölçüm kapsamına dayalı bir keşif seçimidir.

Üç odak birlikte incelendi:

- **U10:** Kullanıcının örneği; M04, M06 ve M08’de aynı ürünün kategori davranışı.
- **U02:** En geniş makine kapsamındaki ürünlerden biri; M01, M03, M06 ve M08.
- **M01:** En çok ölçümü olan makine; U01, U02, U04 ve U07.

## 2. Daha derine inmek için hangi karşılaştırmaları kullandık?

**Etkileşim:** Bir kategori farkının başka bir koşula göre değişmesidir. Örneğin C2−C1 farkı M04’te −2, M08’de −29,5 ise aynı kategori avantajı bütün makinelerde aynı büyüklükte değildir. Etkileşim grafiklerinin kullanım amacı da koşula bağlı değişimi görünür kılmaktır. Burada istatistiksel etkileşim testi yapılmadı. [NIST etkileşim grafikleri](https://itl.nist.gov/div898/handbook/pri/section6/pri613.htm)

**Yüzdelik farkları:** Yalnız medyanı değil, P10, Q25, medyan, Q75 ve P90’ı karşılaştırdık. Böylece bir farkın bütün dağılımın yer değiştirmesi mi, üst kuyruğun daralması mı, yoksa farklı bölgelerde ters yönlü hareket mi olduğu görülüyor. Bunlar aynı yüzdeliklerin farklarıdır; listelerdeki ölçümler parça bazında eşleştirilmedi.

**Ampirik üstünlük oranı A:** Mevcut iki listedeki bütün çapraz ölçüm çiftleri içinde C2’nin daha düşük olduğu pay, eşitliklerin yarısı eklenerek hesaplandı:

`A = [C2 < referans çift sayısı + 0,5 × eşit çift sayısı] / (n_C2 × n_referans)`

A ≈ %50, ölçümlerin sıralanışı bakımından belirgin yön olmadığını; daha yüksek değer, C2 listesinin daha düşük ölçümlere eğilimini anlatır. Bu oran örneklem içi dağılım karşılaştırmasıdır. Gelecekte kazanma olasılığı, nedensel başarı oranı veya p-değeri değildir. Çapraz çiftlerin sayısı bağımsız gözlem sayısı olarak kullanılmadı.

**Tek ölçüm çıkarma duyarlılığı:** Her gruptan sırayla bir ölçüm çıkardık ve medyanın alabileceği aralığı hesapladık. Bu aralık güven aralığı değildir. Tek kayda duyarlılığı gösterir; parti etkisini ve genel örneklem belirsizliğini ölçmez.

## 3. U10: M04, M06 ve M08 karşılaştırması

### Gözlenen hücre profilleri

| Makine | C | n | Medyan | IQR | P90 | MAD |
|---|---|---:|---:|---:|---:|---:|
| M04 | C1 | 22 | 86,5 | 32,75 | 129,7 | 13,5 |
| M04 | C2 | 22 | 84,5 | 19,00 | 103,9 | 7,5 |
| M04 | C3 | 22 | 123,5 | 49,50 | 156,3 | 29,0 |
| M04 | C4 | 15 | 124,0 | 26,50 | 138,4 | 12,0 |
| M06 | C1 | 8 | 102,0 | 34,75 | 133,4 | 18,5 |
| M06 | C2 | 26 | 83,0 | 13,50 | 98,0 | 7,5 |
| M06 | C3 | 12 | 107,5 | 26,50 | 132,6 | 13,5 |
| M06 | C4 | 0 | — | — | — | — |
| M08 | C1 | 18 | 111,5 | 34,75 | 151,0 | 19,5 |
| M08 | C2 | 12 | 82,0 | 16,25 | 99,2 | 9,5 |
| M08 | C3 | 4 | 106,5 | 42,75 | 126,2 | 18,5 |
| M08 | C4 | 26 | 102,0 | 42,25 | 142,5 | 19,5 |

IQR = Q75−Q25; MAD = medyandan mutlak sapmaların medyanı. M06–U10–C4 kaynakta boş listedir; ölçüm değeri sıfır veya kötü performans sayılmaz. Uygulanabilirliği ayrıca bilinmelidir.

![U10 kategori profilleri](U10_etkilesim.png)

### M04–U10: C2’nin asıl farkı üst tarafı daraltması

C1 medyanı 86,5, C2 medyanı 84,5: fark yalnız **−2**. Buna karşılık IQR 32,75’ten 19’a düşüyor; **%42,0 daha dar**. P90 ise 129,7’den 103,9’a iniyor: **−25,8 birim**. Standart sapma 29,83’ten 13,55’e, MAD 13,5’ten 7,5’e düşüyor. Yayılım avantajı birden fazla ölçüde görülüyor.

Ancak C2 bütün ölçümleri aşağı kaydırmıyor. P10, C1’de 60,2 iken C2’de 76,2: alt tarafta **+16** fark var. Merkezler yakınken C1 hem daha düşük hem daha yüksek uçlara yayılıyor. A oranı yalnız **%52,5**. Yani tek tek değerlerin sıralanışında güçlü bir düşük-seviye üstünlüğü yok; buna rağmen yüksek değerler tarafında ve yayılımda önemli betimsel fark var.

**Açıklanabilir çıkarım:** “U10, M04’te C2 altında C1’e yakın tipik ölçümler gösteriyor; fakat dağılımı daha dar ve yüksek ölçüm tarafı daha sınırlı. Amaç nadir çok düşük ölçümler elde etmekse C1’in de avantajlı alt değerleri var; amaç yüksek değerleri azaltmaksa C2 daha güçlü aday.”

C1 medyanının tek ölçüm çıkarma aralığı 85–88, C2’ninki 83–86’dır. Bu aralıkların örtüşmesi tek başına anlamlılık testi değildir; küçük olan 2 birimlik medyan farkının tek kayıt etkisine duyarlı olduğunu gösterir.

C3 için medyan 123,5 ama ortalama 112,41’dir. Listedeki 11 gibi çok düşük bir değer ortalamayı aşağı çekerken yüksek merkez ve P90=156,3 gerçeğini örtebilir. Bu nedenle ortalamaya bakarak kategori profilini anlatmak eksik kalır. Düşük ölçümün kayıt hatası olup olmadığı alan bilgisiyle incelenmelidir; otomatik silinmedi.

### M06–U10: C2’de seviye ve yayılım birlikte düşüyor

C2’nin C1’e göre medyan farkı **−19**, IQR’si **%61,2 daha dar**, P90 farkı **−35,4**. A oranı **%72,8**. C3’e göre medyan farkı **−24,5**, IQR’si **%49,1 daha dar** ve A oranı **%87,3**.

**Açıklanabilir çıkarım:** “U10, M06’da C2 altında yalnız daha az yayılmıyor; gözlenen tipik ölçüm düzeyi de C1 ve C3’e göre belirgin biçimde aşağıda. Bu makinede C2’nin avantajı dağılım genişliğinin yanında seviye farkı da içeriyor.”

C2’de 26 ölçüm var; tek ölçüm çıkarıldığında medyan 83 olarak kalıyor. C1’de sekiz ölçüm bulunduğundan kıyasın C1 tarafı daha sınırlı destek taşıyor. C4 gözlenmediği için dört kategori arasında tam öneri yapılamaz.

### M08–U10: C2 güçlü aday, C3 sıralaması kırılgan

C2’nin C1’e göre medyan farkı **−29,5**, IQR’si **%53,2 daha dar**, P90 farkı **−51,8**. A oranı **%79,6**. C4’e göre medyan farkı **−20**, IQR’si **%61,5 daha dar**, P90 farkı **−43,3** ve A oranı **%76,0**.

**Açıklanabilir çıkarım:** “U10, M08’de C2 altında C1 ve C4’e göre daha düşük merkez, daha dar merkez dağılımı ve daha düşük üst yüzdelik gösteriyor. Gözlenen C2 profili birden fazla hedef bakımından olumlu.”

C3 medyanı 106,5’tir ama yalnız dört ölçüm vardır. Tek bir ölçüm çıkarıldığında medyan **91 ile 122** arasında değişebiliyor. C2’de aynı işlemde medyan 82’de kalır. Bu nedenle M08’in C3 performansını M04 veya M06’dan iyi ilan etmek için veri desteği yetersizdir. Medyanın tek kayda dayanıklılığı da tek başına geleceğe ilişkin kesinlik sağlamaz.

### Makine etkisi kategoriye bağlı mı?

C1 medyanı M04’ten M08’e **86,5 → 111,5**, yani +25 değişiyor. C2 medyanı aynı karşılaştırmada **84,5 → 82**, yani −2,5 değişiyor. Kategori farkındaki değişim:

`[C2−C1]_M08 − [C2−C1]_M04 = −29,5 − (−2) = −27,5`

Bu, medyan ölçeğinde **betimsel etkileşim karşıtlığıdır**. “M08 genel olarak kötüdür” açıklaması yeterli değildir: C1’de yükselen seviye C2’de görülmüyor. Ölçüm/parti koşulları bilinmediği için bunu fiziksel makine tepkisi olarak doğrulamak gerekir.

C2’nin üç makinedeki medyan aralığı yalnız **2,5 birim**. Yayılımda M06 daha dar görünür: IQR 13,5; M08 16,25; M04 19. Bununla birlikte standart sapma M04 ve M06’da çok yakınken M08’de daha yüksek, MAD ise M04 ve M06’da eşittir. Bu nedenle “kesin en kararlı makine M06” yerine **“M06–C2, mevcut U10 verisinde dar merkez dağılımı açısından aday”** denmeli.

![U10 yüzdelik farkları](U10_yuzdelik_farklari.png)

Özellikle M04’te C2−C1 çizgisinin alt yüzdeliklerde pozitif, üst yüzdeliklerde negatif olması dağılım daralmasını görünür kılar. M06 ve M08’de seçilen bütün yüzdeliklerde C2−C1 farkları negatiftir. Beş yüzdeliğin negatif olması, dağılımların hiçbir noktada kesişmediği anlamına gelmez; bütün ampirik dağılım kontrolünde C1’in bazı çok düşük ölçümleri nedeniyle kesişmeler vardır.

## 4. U02: dört makinede ortak ürün davranışı

| Makine | C2 n | C2 medyan | C2 IQR | C2 P90 | C2−C1 medyan | C2−C3 medyan | C2−C4 medyan |
|---|---:|---:|---:|---:|---:|---:|---:|
| M01 | 12 | 67 | 8,00 | 76,0 | −21,0 | −38,0 | −14,0 |
| M03 | 12 | 80 | 22,25 | 96,6 | −7,5 | — | −33,5 |
| M06 | 22 | 77 | 22,50 | 96,0 | −30,0 | −46,5 | −19,0 |
| M08 | 22 | 80 | 20,75 | 105,0 | −15,0 | −35,5 | −23,0 |

![U02 makine profilleri](U02_etkilesim.png)

**M01–U02–C2, gözlenen makineler arasında hem düşük merkez hem dar dağılımla ayrışıyor:** medyanı diğer C2 hücrelerinden 10–13 birim, P90’ı 20–29 birim daha düşük. IQR=8; diğer makinelerde 20,75–22,5. Bu, U10’daki “C2 seviyesi makineye göre yakın” örüntüsünden farklıdır. Makineye duyarlılık ürünle birlikte değişmektedir.

M03’te C2’nin C1’e göre medyan avantajı yalnız 7,5 birimdir ve C2 IQR’si 22,25 ile C1’in 14’ünden büyüktür. A oranı **%61,5**. C1’de yalnız dört ölçüm olduğundan bu farkı doğrulamak gerekir. M03–U02’de C3 kaynakta eksik hücredir; bir kategori alternatifi hakkında sonuç üretilemez.

M06’da C2–C1 farkı −30 iken M03’te −7,5’tir. M06 ve M03 C2 medyanları sadece 3 birim farklı olduğuna göre, kategori farkının büyümesinde C1 profilinin değişmesi de rol oynar: C1 medyanları sırasıyla 107 ve 87,5’tir. **Büyük bir kategori farkı, yalnız seçilen kategorinin çok iyi olmasından değil, referans kategorinin o koşulda yüksek olmasından da kaynaklanabilir.**

M01’de C2–C1 farkı −21’dir fakat C1 yalnız dört ölçüm içerir; medyanı tek ölçüm çıkarıldığında 77–99 arasında değişir. C2 medyanı aynı işlemde 67’de kalır. M01–U02–C2 profili umut vericidir; diğer kategorilerle kıyasın veri dengesizliği ayrıca görünür tutulmalıdır.

![U02 yüzdelik farkları](U02_yuzdelik_farklari.png)

## 5. M01: en çok ölçüm, her ürün için aynı karar demek değil

| Ürün | C1 medyan / IQR | C2 medyan / IQR | C2−C1 medyan | Açıklama |
|---|---|---|---:|---|
| U01 | 59 / 31,25 | 43 / 16,5 | −16 | C2 hem düşük merkez hem dar yayılım gösteriyor. |
| U02 | 88 / 27,75 | 67 / 8 | −21 | C2 ayrışıyor; C1’in yalnız 4 ölçümü var. |
| U04 | 112 / 15 | 95 / 24,75 | −17 | C2 daha düşük; C1’in merkezi daha sıkı. |
| U07 | 56 / 7 | 56 / 22,5 | 0 | Merkez eşit; C1 çok küçük örneklemli. |

![M01 ürün ve kategori profilleri](M01_urun_profili.png)

**U04 bir ölçüt çatışması örneğidir.** C2 medyanı 17 birim daha düşük fakat IQR’si %65 daha geniştir. C1 MAD=2, C2 MAD=10,5; C1’in merkezindeki ölçümler birbirine daha yakındır. Buna karşılık standart sapma C1’de 21,42, C2’de 13,65 ve P90 C1’de 122,6, C2’de 104,7’dir. C1’in düşük tarafa uzanan değerleri ile merkezdeki sıkışma farklı yayılım ölçülerinin farklı şeyler anlattığını gösterir. Bu nedenle “C1 daha istikrarlı” veya “C2 her bakımdan iyi” cümlesi tek başına doğru bir özet değildir.

**U07’de otomatik C2 seçimi savunulamaz.** Medyanlar eşittir. C1’in IQR’si dar görünür ama n=3’tür; C2’de n=15. A oranı %46,7, C2 P90=76,8 ve C1 P90=60’tır. C1’in dar görünümünün yeni bağımsız partilerde korunup korunmadığı incelenmeli. Bu örnek “bilgi yetersiz / karşılaştırmayı genişlet” sonucunu gerektirir.

M01’de C2 medyanı U01’de 43, U04’te 95’tir: ürün değişince +52 birim. Ürün tanımı/toleransı değişebileceğinden bu farkı makine bozulması veya doğrudan üretim kalitesi farkı gibi yorumlamıyoruz. Makineyi bütün ürünlerin ham ölçümlerini karıştırarak sıralamak da bu nedenle yanıltıcı olabilir.

## 6. Bugün kurulabilecek açıklamalar ve sonraki deney

| Bulgudan çıkan açıklama | Desteği | Sıradaki doğrulama |
|---|---|---|
| U10–M04’te C2 esas olarak yüksek ölçümleri ve yayılımı azaltıyor. | Yakın medyan; daha düşük IQR, SD, MAD ve P90; alt yüzdelikte ters yön. | Aynı koşullardaki bağımsız partilerde C1–C2 karşılaştırması. |
| U10’da C1’in makine farkı büyük, C2’nin merkez farkı küçük. | C1 medyan aralığı 25; C2’de 2,5 birim. | Makine×kategori etkisinin parti/zaman kontrolüyle incelenmesi. |
| U02–M01–C2 başka makinelerdeki C2’ye göre daha düşük ve dar görünüyor. | Medyan, IQR ve P90 birlikte düşük. | Aynı hammadde/parti/ayar koşullarında makineler arası deneme. |
| En çok ölçülen makinede bile bütün ürünler için tek kategori kuralı yeterli değil. | M01–U04 ölçüt çatışması, M01–U07 medyan eşitliği. | Ürüne özel hedef/tolerans ve ek C1 verisi. |
| M08–U10–C3 sıralaması kırılgan. | n=4; tek ölçüm çıkarma medyan aralığı 91–122. | Yeni bağımsız C3 partileri; dört değere dayalı karar vermeme. |

Bir sonraki deneyde uygulanabilir C kategorileri içinden, **ürün × makine × kategori** kombinasyonları bağımsız üretim partileri boyunca dengelenmeli. Kategori uygulama sırası mümkün olduğunda rastgeleleştirilmeli; gün, hammadde partisi, operatör ve ayarlar kaydedilmeli. Aynı parçanın tekrarları bağımsız üretim örneği diye sayılmamalı. Örneklem hedefi keyfî bir n eşiğinden değil, üretim açısından anlamlı en küçük fark ve parti değişkenliğinden hesaplanmalı.

Düşük değer hedefi ve kabul sınırı netleşince medyan farkına ek olarak sınır aşım oranı karşılaştırılabilir. Şimdilik bilinmeyen bir teknik eşik uydurulmadı. Maliyet ve tolerans tanımları geldikten sonra burada görülen ödünleşimler karar kuralına çevrilebilir.

## Yöntem, kapsam ve izlenebilirlik

Çeyrekler doğrusal enterpolasyonla, standart sapma örneklem formülüyle hesaplandı. Eksik hücreler doldurulmadı; sıfırlar ve uç ölçümler korundu. Bütün ölçümlere erişim [Deney 001 atlasında](../001_dagilim_atlasi/Atlas.md) sürer.

Biçimsel ANOVA, anlamlılık testi veya güven aralığı üretilmedi: bağımsızlık ve atama tasarımı bilinmediği için bu aşamada p-değeriyle kesinlik oluşturulmadı. Betimsel farklar, etkileşim karşıtlıkları ve tek kayıt duyarlılığı ölçüldü. Makine/ürün kodları nicel eksen veya zaman sırası değildir.

`hucre_istatistikleri.csv` tüm dolu hücrelerin özetini, `c2_karsilastirmalari.csv` mevcut referanslarla betimsel karşılaştırmaları içerir. `odak_sonuclar.json` odak gruplarının yüzdelik farklarını da taşır. `deney.json` seçim kuralını, kullanılan verinin SHA-256 özetlerini, yöntem parametrelerini ve yazılım sürümlerini kaydeder. Bu dosyalar tekrar üretim ve sonraki deneylere karşılaştırma içindir.

### Yapılan doğrulama

110 dolu hücrenin ortalama, medyan, yüzdelik, yayılım ve tek kayıt duyarlılığı hesapları kaynak ölçümlerden Python standart istatistik kütüphanesiyle bağımsız olarak yeniden hesaplandı. 78 kategori karşılaştırmasının medyan farkı ve ampirik üstünlük oranı, odaktaki 28 karşılaştırmanın yüzdelik farkları, odak seçimleri ve kaynak özetleri doğrulandı. Beş grafik görsel olarak incelendi; örtüşen ölçüm sayısı etiketleri kaldırılarak adetler rapor tablolarında korundu. Kontroller geçti. Bunlar hesaplama doğrulamasıdır; bağımsızlık, nedensellik veya gelecekteki başarı için kanıt değildir.
