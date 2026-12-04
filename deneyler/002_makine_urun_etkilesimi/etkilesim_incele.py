"""Deney 002: Makine–ürün–kategori etkileşimlerinin açıklanabilir keşfi."""
import csv, json, hashlib, shutil, platform
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'deneyler/001_dagilim_atlasi'
OUT=ROOT/'deneyler/002_makine_urun_etkilesimi'
if (OUT/'deney.json').exists(): raise FileExistsError('Deney 002 tamamlanmış; yeni sonuç ayrı deney olmalı.')
OUT.mkdir(parents=True, exist_ok=True)
d=pd.read_csv(BASE/'ham_olcumler.csv')
cells=pd.read_csv(BASE/'hucre_ozetleri.csv',keep_default_na=False)
machines=d.groupby('makine').size().sort_values(ascending=False)
coverage=d.groupby('urun').makine.nunique()
support=d.groupby('urun').size()
candidate=coverage[coverage==coverage.max()].index
product=sorted(candidate,key=lambda p:(-support[p],p))[0]
machine=machines.index[0]
quantiles=[.1,.25,.5,.75,.9]
summaries=[]
for (m,p,c),g in d.groupby(['makine','urun','kategori']):
    x=g.deger.to_numpy(); q=np.quantile(x,quantiles)
    loo=np.array([np.median(np.delete(x,i)) for i in range(len(x))]) if len(x)>1 else np.array([np.nan])
    summaries.append(dict(machine=m,product=p,category=c,n=len(x),mean=x.mean(),median=q[2],
         p10=q[0],q25=q[1],q75=q[3],p90=q[4],iqr=q[3]-q[1],sd=x.std(ddof=1),
         mad=np.median(abs(x-q[2])),loo_median_min=loo.min(),loo_median_max=loo.max()))
s=pd.DataFrame(summaries)
comparisons=[]
for (m,p),g in d.groupby(['makine','urun']):
    x=g[g.kategori=='C2'].deger.to_numpy()
    if not len(x): continue
    for c in ['C1','C3','C4']:
        y=g[g.kategori==c].deger.to_numpy()
        if not len(y): continue
        qx=np.quantile(x,quantiles); qy=np.quantile(y,quantiles)
        prob=((x[:,None]<y).sum()+.5*(x[:,None]==y).sum())/(len(x)*len(y))
        grid=np.unique(np.r_[x,y])
        cdf_gap=np.array([(x<=v).mean()-(y<=v).mean() for v in grid])
        comparisons.append(dict(machine=m,product=p,reference=c,n_c2=len(x),n_ref=len(y),
             median_delta=qx[2]-qy[2],mean_delta=x.mean()-y.mean(),
             iqr_ratio=(qx[3]-qx[1])/(qy[3]-qy[1]) if qy[3]>qy[1] else None,
             superiority=prob,quantile_deltas=(qx-qy).tolist(),
             empirical_dominance_c2=bool((cdf_gap>=-1e-12).all()),
             cdf_min_gap=cdf_gap.min(),cdf_max_gap=cdf_gap.max()))
cmp=pd.DataFrame(comparisons)
s.to_csv(OUT/'hucre_istatistikleri.csv',index=False,encoding='utf-8-sig')
cmp.drop(columns=['quantile_deltas']).to_csv(OUT/'c2_karsilastirmalari.csv',index=False,encoding='utf-8-sig')

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
colors={'C1':'#537a9a','C2':'#21876b','C3':'#b87b39','C4':'#8b6ca8'}
for p in ['U10',product]:
    sub=s[s['product']==p]; ms=sorted(sub.machine.unique())
    fig,axs=plt.subplots(1,3,figsize=(15,4.6),layout='constrained')
    for c,col in colors.items():
        g=sub[sub.category==c].set_index('machine').reindex(ms)
        for ax,metric in zip(axs,['median','iqr','p90']):
            ax.plot(range(len(ms)),g[metric],marker='o',color=col,label=c)
    for ax,title in zip(axs,['Tipik seviye: medyan','Merkezdeki yayılım: IQR','Yüksek değerler: P90']):
        ax.set_xticks(range(len(ms)),ms); ax.set_title(title);ax.set_ylabel('Ölçüm birimi');ax.grid(alpha=.2)
    axs[0].legend(ncol=2)
    fig.suptitle(f'{p}: kategori profili makineye göre nasıl değişiyor?\nÇizgiler kategori profilini bağlar; makine ekseni zaman veya nicel sıra değildir.',fontsize=13)
    fig.savefig(OUT/f'{p}_etkilesim.png',dpi=160,bbox_inches='tight');plt.close(fig)
    fig,axs=plt.subplots(1,len(ms),figsize=(5*len(ms),4.4),layout='constrained',squeeze=False)
    for ax,m in zip(axs[0],ms):
        for c in ['C1','C3','C4']:
            a=cmp[(cmp['product']==p)&(cmp.machine==m)&(cmp.reference==c)]
            if len(a):ax.plot(np.array(quantiles)*100,a.iloc[0].quantile_deltas,marker='o',color=colors[c],label='C2 − '+c)
        ax.axhline(0,color='black',lw=1);ax.set(title=m,xlabel='Dağılım yüzdeliği',ylabel='Aynı yüzdeliklerin farkı');ax.grid(alpha=.2);ax.legend()
    lim=max(abs(v) for ax in axs[0] for line in ax.lines for v in line.get_ydata())*1.1
    for ax in axs[0]:ax.set_ylim(-lim,lim)
    fig.suptitle(f'{p}: C2 farkı yalnız medyanda mı, dağılımın hangi bölgesinde?\nNegatif fark C2’de daha düşük değer; eşleşmiş parça farkı değildir.',fontsize=13)
    fig.savefig(OUT/f'{p}_yuzdelik_farklari.png',dpi=160,bbox_inches='tight');plt.close(fig)

fig,axs=plt.subplots(1,2,figsize=(12,4.5),layout='constrained')
sub=s[s.machine==machine];ps=sorted(sub['product'].unique())
for c,col in colors.items():
    g=sub[sub.category==c].set_index('product').reindex(ps)
    axs[0].plot(range(len(ps)),g['median'],marker='o',color=col,label=c)
    if c!='C2':
        v=cmp[(cmp.machine==machine)&(cmp.reference==c)].set_index('product').reindex(ps)
        axs[1].plot(range(len(ps)),v.median_delta,marker='o',color=col,label='C2 − '+c)
for ax in axs:
    ax.set_xticks(range(len(ps)),ps);ax.grid(alpha=.2);ax.legend();ax.set_xlabel('Ürün kodu (nicel sıra değildir)')
axs[0].set(title='Ürün bazında kategori medyanları',ylabel='Medyan')
axs[1].set(title='Aynı ürün içinde C2’nin medyan farkı',ylabel='C2 − referans');axs[1].axhline(0,color='black',lw=1)
fig.suptitle(f'{machine}: en çok ölçülen makinede ürün etkisi ve kategori farkı',fontsize=13)
fig.savefig(OUT/f'{machine}_urun_profili.png',dpi=160,bbox_inches='tight');plt.close(fig)

meta=dict(experiment='002_makine_urun_etkilesimi',created=datetime.now(ZoneInfo('Europe/Istanbul')).isoformat(),
     parent='001_dagilim_atlasi',source_sha256=hashlib.sha256((BASE/'kaynak.csv').read_bytes()).hexdigest(),
     input_long_sha256=hashlib.sha256((BASE/'ham_olcumler.csv').read_bytes()).hexdigest(),
     builder_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,matplotlib=matplotlib.__version__,
     machine_counts={str(k):int(v) for k,v in machines.items()},product_coverage={str(k):int(v) for k,v in coverage.items()},
     selected_machine=machine,selected_product=product,selection='En çok makine kapsamı; eşitlikte toplam ölçüm, sonra kod',
     quantiles=quantiles,quantile_method='linear',inferential_tests=False,
     superiority_definition='P_emp(C2<reference) + 0.5 P_emp(equal); tüm çapraz ölçüm çiftleri, bağımsız örneklem sayısı değildir',
     caveat='Bağımsızlık ve kategori ataması bilinmiyor. Aralıklar LOO duyarlılığıdır; güven aralığı değildir.')
(OUT/'deney.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
shutil.copyfile(__file__,OUT/'etkilesim_incele.py')
focus=s[(s['product'].isin(['U10',product]))|(s.machine==machine)]
focuscmp=cmp[(cmp['product'].isin(['U10',product]))|(cmp.machine==machine)]
(OUT/'odak_sonuclar.json').write_text(json.dumps(dict(summary=focus.to_dict('records'),comparisons=focuscmp.to_dict('records')),ensure_ascii=False,indent=2),encoding='utf-8')
print('SELECT',machine,product)
print(focus.round(3).to_string(index=False))
print(focuscmp.drop(columns=['quantile_deltas']).round(4).to_string(index=False))


