# Pres ölçüm analizi

Makine ve ürün bazında C1–C4 ayarlarının D ölçümlerini karşılaştırır. Her çalışma genel kategori sıralamasını, makine ve ürün bazındaki değişimi, her makine–ürün çifti için en iyi ve en kötü uygun seçenekleri üretir.

**Önceki skor yöntemiyle üretilmiş örnek sonuçlar** [Grafikli yorumlama rehberi](raporlar/ornek-analiz/README.md) · [Tam rapor](raporlar/ornek-analiz/Rapor.md) · [Excel tabloları](raporlar/ornek-analiz/analiz_tablolari.xlsx)

## Çalıştırma

Depo kökünde Python 3.13 ile sanal ortam oluşturun ve etkinleştirin. Linux ve macOS için `source .venv/bin/activate`, Windows PowerShell için `.\.venv\Scripts\Activate.ps1` kullanılır.

```sh
python -m venv .venv
# Ortamı etkinleştirdikten sonra
python -m pip install -r requirements.txt
python -m pres_analiz
```

Son komut örnek veriyi işler. Kendi kaynağınız için yalnız CSV yolunu verin. Boşluk içeren yolları tırnak içine alın.

```sh
python -m pres_analiz "veri/vardiya_02.csv"
python -m pres_analiz "veri/vardiya_02.csv" --referans "veri/vardiya_01.csv"
```

`--grafiksiz` grafik üretimini kapatır. `--ayirac ";"` noktalı virgülle ayrılan dosyaları okur. Etkileşimli kullanım için aynı ortama `jupyterlab` kurup depo kökünde [best.ipynb](best.ipynb) dosyasını açın. `CSV_DOSYA_ADI` alanına yolu yazıp tüm hücreleri çalıştırın. Eski `python best.py` komutu da aynı analizi açar.

## Saha CSV’si

Özel başlıklar kullanıyorsanız [ayarlar_ornek.py](pres_analiz/ayarlar_ornek.py) dosyasını aynı klasöre `ayarlar.py` adıyla kopyalayın. Önceden oluşturduğunuz yerel dosyayı koruyun. Git bu dosyayı yok sayar. Yerel kopyadaki `CSV_SUTUNLARI` sözlüğünde sağdaki dört değeri CSV başlıklarınıza göre düzenleyin. Komut satırı, Python ve notebook bu eşleştirmeyi otomatik kullanır. Sütun sırası serbesttir. Her satır bir makine, ürün ve kategori için bir ölçüm içerir.

```sh
python -m pres_analiz "veri/uretim.csv"
```

## Girdi sözleşmesi

- **Saha biçimi** her satırda bir ölçüm taşır. Başlıklar `MAKINE_KODU,URUN_KODU,C,D` şeklindedir. Örnek satır `M01,U04,C2,12.5`. Kategoriler C1–C4, D sonlu bir sayıdır. Eksik D kalite kaydına geçer.
- **Liste biçimi** her satırda bir makine–ürün çifti ve `tum_degerler_C1` gibi sütunlar taşır. Ölçümler örneğin `"[12,15,12]"` biçiminde yazılır. İsteğe bağlı `adet_C1` alanı bildirilen adedi kontrol eder. Kategoriler başlıklardan okunur.
- UTF-8 veya UTF-8 BOM ve noktalı ondalık kullanın. Kimlikler metin olarak korunur. Aynı çifte ait satırların ölçümleri bir arada değerlendirilir. Bozuk ölçüm veya eksik kimlik çalışmayı durdurur. Bildirilen adet farkında ölçülen değerler kullanılır ve uyuşmazlık kaydedilir.

## Raporu okuma

Her çalışma sonuçları doğrudan `analiz_ciktilari/` içine yazar ve önceki sonuçları günceller. İlk olarak `analiz_ciktilari/Rapor.md` dosyasını açın.

Her makine–ürün çifti için `kategori_onerileri.csv` kararını ve gerekçesini gösterir. Aynı karar ilgili çiftin grafiğinde ve Excel’in ilk sayfasında görünür. Ayrıntılı sıralamalar, ham ölçümler, veri kalitesi ve varsa referans karşılaştırması `analiz_tablolari.xlsx` içinde ayrı sayfalardadır. Okuma hatası yaşanırsa ilgili satırlar `okuma_hatalari.csv` içinde listelenir.

Düşük skor tercih edilir. Varsayılan skor **medyan + 0,5 × IQR** olarak hesaplanır. Medyan aynı kaldığında IQR’ın 2 birim artması skoru 1 birim yükseltir. 0,5 katsayısı ölçüm düzeyi ile yayılım arasında seçilen ağırlıktır. Katsayının üretim hedefinize uygunluğu saha verileriyle sınanmalıdır. Medyan sıralı ölçümlerin orta değeridir. IQR = Q75 − Q25. P90, 90. yüzdelik değerdir. Eşit skorlu adaylar aynı sırayı paylaşır. Üçten az ölçüm içeren hücreler görünür ve sıra almaz. Genel sonuç üretim karışımından etkilenir. Yayılım, aynı makine–ürün–kategori için gözlenen ölçümlerden hesaplanır.

## Depo düzeni

| Konum | İçerik |
|---|---|
| `pres_analiz/` | CSV doğrulama, istatistik, kaynak karşılaştırması, grafik, rapor ve çalıştırma modülleri |
| `veri/` | Örnek CSV ve yerel saha girdileri. Yeni girdiler varsayılan olarak Git dışında kalır. |
| `tests/` | Veri bütünlüğü, sıralama ve uçtan uca regresyonlar |
| `deneyler/` | Numaralı deneyler, kullandıkları veri ve bulgular |
| `belgeler/`, `arsiv/` | Yöntem ve geçmiş çalışma notları, eski notebook sürümleri ve tarihli referans çıktıları |

Test komutu `python -m unittest discover -s tests -v`. [Deney dizini](deneyler/README.md) · [Yöntem raporu](belgeler/Analiz_Yontem_ve_On_Inceleme_Raporu.md)

## Web analiz paneli

Proje klasöründe sanal ortamı etkinleştirip aşağıdaki komutları çalıştırın.

```sh
python -m pip install -r requirements.txt
python -m pres_analiz.web
```

Tarayıcıda `http://127.0.0.1:3000` adresini açın. Panel Hafıza sekmesiyle açılır ve en son kaydedilen CSV’yi seçer. Hafıza boşsa ilk CSV’nizi yükleyebilirsiniz. **CSV yükle** düğmesiyle bir veya birden çok UTF-8 CSV seçin (dosya başına en çok 32 MB). Dosyalar sırayla analiz edilir. Aynı başlıkları kullanan dosyalar için bir kez eşleştirme yapın. Bir dosya hata verirse diğerleri işlenmeye devam eder. Başarılı sonuçlar arasında “Arşivden dosya seç” seçicisinden geçebilirsiniz. Sütun ayracını ve dört alanı kontrol edip **Analizi başlat** düğmesine basın. Yerel `ayarlar.py` eşleştirmeleri başlık seçimlerini önceden doldurur.

Genel bakıştaki kategori grafiğinde medyan, IQR, P90, skor veya ölçüm adedini seçebilirsiniz. Grafik makine, ürün ve kategori filtrelerini kullanır. Karar listesindeki kategori filtresi karşılaştırmadan çıkan adayı seçer. Kaynak grafiklerini ve Excel, CSV, Markdown indirmelerini tüm dosya için alabilirsiniz. Her yükleme ayrı bir geçici dizinde işlenir; çıktı bağlantıları yaklaşık dört saat kullanılabilir. Varsayılan sunucu yalnızca yerel bilgisayardan erişilebilir.

### Analiz hafızası

Web paneli başarılı CSV yüklemelerinin içeriğini, sütun eşleştirmesini ve makine–ürün–kategori özetlerini yerel SQLite dosyasında saklar. Varsayılan konum projenin kökündeki `hafiza.sqlite3` dosyasıdır. Bu dosya yoksa proje kökündeki mevcut `hafiza.sqlite` kullanılır. Her iki dosya adı da Git dışında kalır. Projede arşiv yoksa ilk başarılı CSV yüklemesi yeni bir arşiv oluşturur. İsterseniz `--hafiza` ile başka bir yol seçebilirsiniz. Varsayılan yerel adreste **Hafıza** sekmesi, diğer tarayıcı profilleriyle kaydedilenler dahil proje arşivindeki kayıtları gösterir. Panel ağ üzerinden sunulduğunda her tarayıcı yalnızca kendi kayıtlarını görür. Örnek veri ve başarısız yüklemeler hafızaya girmez. Panel her başarılı analizde sıralamaları, kararları, PNG grafikleri, Excel, CSV ve raporu aynı SQLite dosyasına tek işlemde kaydeder. Panel yeniden başlatıldığında “Arşivden dosya seç” ile tüm sekmeler seçilen kaydı gösterir. Dosya seçimi arşivi salt okunur açar. Eski bir kaydın çıktıları eksikse panel CSV’yi yeniden yüklemenizi ister. SQLite dosyasının yedeği kaynak ölçümleri ve kayıtlı çıktıları birlikte içerir.

Seçilen dosyanın yorumu yalnızca ondan önce kaydedilmiş dosyalara dayanır. Makine kodu, ürün kodu ve ölçüm eşiğini geçen kategori kümesi eşleşmelidir. Aynı dosyanın aynı eşleştirmeyle tekrar yüklenmesi yeni kayıt oluşturmaz. Sırası değiştirilmiş fakat kategori ve ölçümleri aynı olan makine–ürün grubu ayrıca oy sayılmaz. Her karşılaştırılabilir dosyanın bir oyu vardır. En az iki geçmiş dosya ve tüm oyların yarısından fazlasında aynı kontrollü deneme önerisi gerekir. Kararsız sonuçlar da paydaya girer. Bu eşiği geçen kategori seçilen CSV üzerinde sınanır. Her ölçütteki fark, o kategorinin değerinden en düşük rakip değerinin çıkarılmasıyla hesaplanır. Kısmen örtüşen dosyalar bağımsız veri sayılabileceğinden, aynı birimle ölçülmüş ayrı örneklemler kullanın. Bu kural skor ağırlıklarını değiştirmez.

**Arşivin tamamında kategori sıralaması** tablosu, seçili CSV’den bağımsız olarak bütün kayıtları tarar. Aynı makine, ürün ve uygun kategori kümesinde her kategori için kaç farklı dosyada en düşük ve en yüksek skoru aldığını gösterir. Tek başına ve paylaşılan sıralar ayrıdır. Tüm kategoriler eşitse o dosya yalnız “Tümü eşit” sayısına girer. “Dosya” sütunu bu küme için paydadır. Örneğin sekiz karşılaştırılabilir dosyada üç tek başına birincilik, 3/8 gözlenen birincilik anlamına gelir. Kategori kümesi değişirse karşılaştırma ayrı satırlarda tutulur. “Kontrollü dene” sayısı medyan ve IQR kararının kaç dosyada tekrarlandığını gösterir. Bu sayılar gelecekteki başarı olasılığını ölçmez.

### Geçmiş skorlardan kategori tahmini

Hafıza sekmesi, seçilen CSV'deki her makine–ürün çifti için aynı uygun kategorileri içeren geçmiş CSV'leri kullanır. Her dosyada kategori skorlarından o dosyanın kategoriler arası medyan skoru çıkarılır. Her kategori için bu farkların medyanı, kategoriye göre medyan regresyonunun mutlak hatayı en aza indiren çözümüdür. Böylece tüm kategorileri birlikte etkileyen dosya düzeyi farkı giderilir. Her farklı dosya aynı ağırlığı alır. En düşük ve en yüksek tahmin, seçilen CSV'deki gözlemle yan yana gösterilir.

En az 3 karşılaştırılabilir geçmiş dosya tahmin üretmeye, 5 dosya ise beş katlı dosya bazında doğrulamaya başlamak için seçilmiş uygulama eşikleridir. Beş katın her birinde hem regresyon hem de tek başına ilk/son olma sıklığı yalnız eğitim dosyalarından hesaplanır. Her sınama dosyası için hatayı, seçilen kategorinin skoru ile hedef uç skor arasındaki uzaklık olarak raporlarız. Eşit tahminlerin hataları ortalanır. Daha küçük ortalama hata tercih edilir. Az dosyada bu kıyas değişken olabilir. Aynı üretim partisinden alınan farklı dosyalar birbirine bağımlı olabilir. Model, mevcut skorun tekrarlanabilirliğini sınar. Üretim kalitesiyle ilişkiyi doğrulamak için ayrıca saha sonucu gerekir. Hesaplama salt okunur kayıtlı özetler üzerinde yapılır.

Yöntem kaynakları [kuantil regresyonu](https://scikit-learn.org/stable/modules/linear_model.html#quantile-regression) ve [gruplara göre çapraz doğrulama](https://scikit-learn.org/stable/modules/cross_validation.html#group-k-fold).
