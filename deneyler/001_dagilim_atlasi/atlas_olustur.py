"""Deney 001: bütün çiftler için kaynağa izlenebilir dağılım atlası."""
import ast
import csv
import hashlib
import json
import platform
import shutil
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SRC = Path('C:/Users/Umut/Desktop/temiz_ara_tablo.csv')
OUT = ROOT / 'deneyler/001_dagilim_atlasi'
if OUT.exists():
    raise FileExistsError('Deney 001 mevcut; yeni deneyi ayrı numarayla oluşturun.')
OUT.mkdir(parents=True)
(OUT / 'grafikler').mkdir()
shutil.copyfile(SRC, OUT / 'kaynak.csv')
rows = list(csv.DictReader((OUT / 'kaynak.csv').open(encoding='utf-8-sig')))
CATS = ['C1', 'C2', 'C3', 'C4']
COLORS = ['#537a9a', '#21876b', '#b87b39', '#8b6ca8']
groups = []
raw_records = []
for row_no, row in enumerate(rows, 2):
    for c in CATS:
        raw = row['tum_degerler_' + c].strip()
        status = 'Eksik hücre' if not raw else 'Dolu liste'
        vals = [] if not raw else ast.literal_eval(raw)
        if not isinstance(vals, list):
            raise ValueError(f'Liste bekleniyor: {row_no}, {c}')
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not np.isfinite(x) for x in vals):
            raise ValueError(f'Geçersiz ölçüm: {row_no}, {c}')
        if raw and not vals:
            status = 'Boş liste'
        a = np.array(vals, dtype=float)
        declared = row['adet_' + c].strip()
        mismatch = bool(declared and float(declared) != len(a))
        g = dict(machine=row['MAKINE_KODU'], product=row['URUN_KODU'], category=c,
                 n=len(a), declared=declared, status=status, mismatch=mismatch, values=vals)
        if len(a):
            q = np.quantile(a, [.1, .25, .5, .75, .9])
            g.update(min=float(a.min()), p10=q[0], q25=q[1], median=q[2], q75=q[3], p90=q[4],
                     max=float(a.max()), mean=float(a.mean()), sd=float(a.std(ddof=1)) if len(a)>1 else None,
                     iqr=q[3]-q[1], mad=float(np.median(abs(a-q[2]))),
                     outliers=int(((a < q[1]-1.5*(q[3]-q[1])) | (a > q[3]+1.5*(q[3]-q[1]))).sum()))
        groups.append(g)
        raw_records.extend([g['machine'], g['product'], c, row_no, j, x] for j,x in enumerate(vals,1))

all_vals = [r[-1] for r in raw_records]
xmin, xmax = min(all_vals), max(all_vals)
bins = np.linspace(xmin, xmax, 16)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
lines = ['# Deney 001 — Makine–ürün dağılım atlası', '',
    'Soru: Her adet hücresinin arkasında hangi ölçümler var, nasıl dağılıyorlar ve kategoriler nerede ayrışıyor?', '',
    'Tüm 32 gözlenen makine–ürün çifti kapsanır. Ölçümlerin birimi bilinmiyor. Grafikler betimseldir; zaman içi kararlılık veya nedensel etki göstermez.', '',
    '## Okuma rehberi', '',
    '- Nokta grafiğinde bütün ölçümler gösterilir. Tekrar eden değerler dikey istiflenir. Kalın çizgi Q25–Q75, elmas medyandır.',
    '- ECDF, yatay eksendeki değere eşit veya daha düşük ölçümlerin oranıdır. Küçük n nedeniyle büyük basamaklar oluşabilir.',
    '- Histogramda her kategorinin kendi ölçümleri yüzdeye çevrilir. Bütün çiftlerde aynı 15 aralık kullanılır; uçlar dahil tüm veri gösterilir.',
    '- Bütün grafiklerde ölçüm ekseni aynı aralıktadır. Kategoriler örnekleme sayısına göre ağırlıklandırılıp tek sonuca indirilmez.',
    '- Küçük örneklemde dar dağılım ve kuyruk özetleri oynaktır. IQR ve MAD dağılım genişliğidir; belirsizlik aralığı değildir.',
    '- Tukey işareti otomatik silme veya veri hatası anlamına gelmez. Sıfırlar korunmuştur.', '',
    '## Makineye göre erişim', '']
for m in sorted({g['machine'] for g in groups}):
    products = sorted({g['product'] for g in groups if g['machine']==m})
    lines.append(f"- {m}: " + ', '.join(f'[{p}](#{m.lower()}-{p.lower()})' for p in products))
lines.extend(['', '## Ürüne göre erişim', ''])
for p in sorted({g['product'] for g in groups}):
    machines = sorted({g['machine'] for g in groups if g['product']==p})
    lines.append(f"- {p}: " + ', '.join(f'[{m}](#{m.lower()}-{p.lower()})' for m in machines))
lines.extend(['', '## Ölçüm sayısı tablosu', '', '| Makine | Ürün | C1 | C2 | C3 | C4 |', '|---|---|---:|---:|---:|---:|'])
for row in rows:
    pair = [g for g in groups if g['machine']==row['MAKINE_KODU'] and g['product']==row['URUN_KODU']]
    lines.append('| '+row['MAKINE_KODU']+' | '+row['URUN_KODU']+' | '+ ' | '.join(f"[{g['n']}](#{g['machine'].lower()}-{g['product'].lower()})" for g in pair)+' |')
def fmt(v):
    return '—' if v is None else f'{v:.2f}'.replace('.',',')

for row in rows:
    m,p = row['MAKINE_KODU'],row['URUN_KODU']
    pair = [g for g in groups if g['machine']==m and g['product']==p]
    fig, axs = plt.subplots(1,3,figsize=(16,4.6),layout='constrained')
    for k,(g,col) in enumerate(zip(pair,COLORS)):
        x = np.array(g['values'])
        if not len(x):
            axs[0].text((xmin+xmax)/2,k,g['status'],ha='center',color='#64748b')
            continue
        seen = {}
        yy=[]
        for v in x:
            seen[v]=seen.get(v,0)+1
            yy.append(k+(seen[v]-1)*.07)
        axs[0].scatter(x,yy,color=col,s=28,alpha=.8)
        axs[0].plot([g['q25'],g['q75']],[k-.14,k-.14],lw=5,color=col,alpha=.5)
        axs[0].scatter(g['median'],k-.14,marker='D',s=38,color=col,edgecolor='black',linewidth=.5)
        xs=np.sort(x)
        axs[1].step(np.r_[xmin,xs,xmax],np.r_[0,np.arange(1,len(x)+1)/len(x),1],where='post',color=col,label=g['category'])
        axs[2].hist(x,bins=bins,weights=np.full(len(x),100/len(x)),histtype='step',color=col,lw=1.7,label=g['category'])
    axs[0].set_yticks(range(4),[f"{g['category']} · n={g['n']}" for g in pair])
    axs[0].set_ylim(-.5,3.7)
    axs[0].set_title('Bütün ölçümler ve Q25–Q75 / medyan')
    axs[1].set(title='Birikimli dağılım (ECDF)',ylabel='Birikimli pay',ylim=(0,1.04))
    axs[2].set(title='Ortak aralıklarda histogram',ylabel='Kategori içindeki ölçüm payı (%)')
    for ax in axs:
        ax.set_xlim(xmin-3,xmax+3); ax.set_xlabel('Ölçüm (birim bilinmiyor)'); ax.grid(alpha=.17)
    axs[1].legend(); axs[2].legend()
    fig.suptitle(f'{m} / {p} — C1–C4 dağılımlarının ayrıntısı',fontsize=15)
    img=OUT/'grafikler'/f'{m}_{p}.png'
    fig.savefig(img,dpi=145); plt.close(fig)
    lines.extend(['', f'## {m} {p}', '', f'![{m} {p} dağılımları]({img.as_posix()})', '',
        '| Kategori | n | Kaynak adet | Durum | Min | P10 | Q25 | Medyan | Q75 | P90 | Maks | Ortalama | SD | IQR | MAD | Tukey işareti |',
        '|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'])
    for g in pair:
        status=g['status']+(' / adet uyuşmazlığı' if g['mismatch'] else '')
        metrics=[fmt(g.get(k)) for k in ['min','p10','q25','median','q75','p90','max','mean','sd','iqr','mad']]
        lines.append('| '+ ' | '.join([g['category'],str(g['n']),g['declared'] or 'Eksik',status]+metrics+[str(g.get('outliers','—'))])+' |')
    available=[g for g in pair if g['n']]
    bestmed=min(g['median'] for g in available); bestiqr=min(g['iqr'] for g in available)
    lines.extend(['', 'Betimsel karşılaştırma: En düşük medyan: '+', '.join(g['category'] for g in available if g['median']==bestmed)+
                  '; en küçük IQR: '+', '.join(g['category'] for g in available if g['iqr']==bestiqr)+
                  '. Bu özet tek başına bir kategori önerisi oluşturmaz.', '', '**Gerçek ölçümler ve frekanslar**', ''])
    for g in pair:
        values=g['values']
        freq={v:values.count(v) for v in sorted(set(values))}
        lines.extend([f"- **{g['category']}**, kaynak liste sırası: "+(', '.join(map(str,values)) if values else g['status'])+'.',
                      '  Değer × frekans: '+(', '.join(f'{v} × {n}' for v,n in freq.items()) if freq else 'Yok')+'.'])
    lines.extend(['', 'Liste sırası zaman sırası veya kategoriler arasında eşleşmiş ölçüm anlamına gelmez.', ''])

lines.extend(['## Bulguların ardından araştırılacaklar', '',
    'Aynı üründe kategori farkı makineye göre değişiyor mu? Aynı makinede hangi ürünlerin dağılımı genişliyor? Düşük medyanı olan kategori üst kuyrukta da avantajlı mı? Görülen boşluklar ve tepeler bağımsız partilerde tekrarlanıyor mu?', '',
    'Bu atlas örüntüleri görünür kılar. Görsel çok tepelilik veya küçük örneklemdeki boşluklar, tek başına ayrı üretim mekanizmaları kanıtı sayılmaz. Sonraki deneyler bu sorulardan seçilerek kaydedilmeli.'])
(OUT/'Atlas.md').write_text('\n'.join(lines),encoding='utf-8')
with (OUT/'ham_olcumler.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f); w.writerow(['makine','urun','kategori','kaynak_csv_satiri','liste_konumu','deger']); w.writerows(raw_records)
with (OUT/'hucre_ozetleri.csv').open('w',encoding='utf-8-sig',newline='') as f:
    keys=['machine','product','category','n','declared','status','mismatch','min','p10','q25','median','q75','p90','max','mean','sd','iqr','mad','outliers']
    w=csv.DictWriter(f,fieldnames=keys,extrasaction='ignore');w.writeheader();w.writerows(groups)
meta=dict(experiment='001_dagilim_atlasi',created=datetime.now(ZoneInfo('Europe/Istanbul')).isoformat(),
          source_sha256=hashlib.sha256((OUT/'kaynak.csv').read_bytes()).hexdigest(),
          builder_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          python=platform.python_version(),numpy=np.__version__,matplotlib=matplotlib.__version__,
          pairs=len(rows),cells=len(groups),observations=len(raw_records),bins=bins.tolist(),quantile_method='linear',
          interpretation='Betimsel; otomatik kategori önerisi veya zaman içi kararlılık çıkarımı yok.')
(OUT/'deney.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
shutil.copyfile(__file__,OUT/'atlas_olustur.py')
assert len(groups)==len(rows)*4
assert sum(g['n'] for g in groups)==len(raw_records)
assert len(list((OUT/'grafikler').glob('*.png')))==len(rows)
print(json.dumps({'pairs':len(rows),'cells':len(groups),'measurements':len(raw_records),'charts':len(rows),'atlas':str(OUT/'Atlas.md')},ensure_ascii=False))
