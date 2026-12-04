# Pres verisi analizi

Pres ölçümlerini makine, ürün ve C kategorisine göre karşılaştırır. Depodaki `temiz_ara_tablo.csv`, 32 makine–ürün çiftinde 1.456 ölçüm içerir. Her kategori için `adet_C*` sayımını ve `tum_degerler_C*` ölçüm listesini içerir.

## Kurulum

Depo kökünde bir Python sanal ortamı oluşturup etkinleştirin. Analizler Python 3.13 ile doğrulandı.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Linux ve macOS'ta ortamı `source .venv/bin/activate` ile etkinleştirin.

## Analizi çalıştırma

- **Kategori ve grup grafikleri.** [best.ipynb](best.ipynb) dosyasını Jupyter veya VS Code'da açın, sanal ortamı çekirdek olarak seçin ve tüm hücreleri çalıştırın. JupyterLab için `python -m pip install jupyterlab` komutundan sonra depo kökünde `python -m jupyterlab` çalıştırın. VS Code kullanıyorsanız sanal ortama `python -m pip install ipykernel` ile çekirdek desteğini kurun. Notebook varsayılan olarak makine–ürün çiftlerini gruplar. Tek düzey için `HEDEF_SUTUN` değerini `"MAKINE_KODU"` veya `"URUN_KODU"` olarak değiştirin. CSV, Excel ve grafikler `analiz_ciktilari/` altında tarihli bir klasöre yazılır.
- **Ölçüm mutabakatı ve ürün sıralaması.** Depo kökünden `python best.py` çalıştırın. Her çalıştırma `analiz_ciktilari/` altında ayrı bir klasöre ham ölçüm tablosu, veri kalite kaydı, ürün–makine–C sıralaması, rapor ve grafikler yazar. Sıralamada en düşük skor en iyi adaydır. Varsayılan üç ölçüm eşiğinin altındaki seçenekler tabloda kalır ve sıra almaz.

İki akıştaki `CSV_DOSYA_ADI` ayarıyla başka bir kaynak dosya seçebilirsiniz. Çalıştırma çıktıları yereldir. Depodaki 31 Ekim 2026 tabloları ve grafikler, deney raporlarının referans aldığı tarihli çıktılardır.

## Raporlar ve doğrulama

- [Yöntem ve ön inceleme](Analiz_Yontem_ve_On_Inceleme_Raporu.md)
- [Dağılım atlası ve deney raporları](deneyler/README.md)
- [Ürün sıralaması ve veri bütünlüğü notları](BEST_GUNCELLEME_NOTLARI.md)

`best.py` için veri bütünlüğü, sıralama ve grafik regresyonlarını çalıştırın.

```bash
python rapor_calisma/test_best_notebook.py
```
