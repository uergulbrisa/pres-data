# Güncel skor sıralaması ve çalıştırma

**En düşük skor en iyi, en yüksek skor en kötü. Sıra 1 en düşük skordur.** Medyan, IQR ve P90 açıklayıcıdır; kazananı değiştirmez.

Bu sıralama için depo kökünden [best.py](../best.py) dosyasını `python best.py` komutuyla çalıştırın. Her çalıştırmada `analiz_ciktilari/` altındaki yeni klasöre `Rapor.md`, `urun_karar_ozeti.csv` ve `urun_makine_c_siralamasi.csv` yazılır. [Güncel notebook](../best.ipynb) kategori ve grup grafiklerini ayrı bir akışta üretir.

U10: M08–C2 **81,3725**, M06–C2 **83,6875**, M04–C2 **87,0875**. Dolayısıyla en iyi M08–C2'dir. En kötü M04–C4: **113,665**. Bunlar mevcut skorun ve gözlenen seçeneklerin sıralamasıdır.

Mevcut asgarî ölçüm eşiği 3'tür; eşik altı seçeneklerin ölçümleri korunur fakat aday sırası verilmez. Eşit en düşük skor varsa kazananlar birlikte gösterilir. İstatistiksel güven veya nedensel optimum iddiası yapılmaz.

30 Ekim çalıştırmasında 1.456 ölçüm ve iki gerçek sıfır korundu, 48 grafik otomatik üretildi. `best.py` için Excel paketi yoksa CSV, rapor ve grafikler yine oluşturulur.
