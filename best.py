# Veri mutabakatı, ürün sıralaması ve rapor üretimi için komut satırı analizi.
# Depo kökünden çalıştırma: python best.py

import ast
import csv
import hashlib
import itertools
import json
import math
import re
import shutil
import warnings
from decimal import Decimal, InvalidOperation
from datetime import datetime
from pathlib import Path
from uuid import uuid4
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False



CSV_DOSYA_ADI = 'temiz_ara_tablo.csv'
# Başka CSV için dosya yolunu değiştirin. Sütun adları aşağıdaki adlarla farklıysa belirtin.
# None: MAKINE_KODU / BUILDING_MACHINE / makine / a ve URUN_KODU / PRODUCT_CODE / urun / b aranır.
MAKINE_SUTUNU = None
URUN_SUTUNU = None
HEDEF_SUTUN = None  # None: makine–ürün çifti. Örn. 'URUN_KODU' veya ['MAKINE_KODU','URUN_KODU'].
CSV_AYRACI = ','
CSV_KODLAMA = 'utf-8-sig'
OZEL_CIKTI_KLASORU = 'analiz_ciktilari'  # Her çalıştırma bunun içinde benzersiz alt klasör alır.
MIN_GUVENILIR_ADET = 3  # Yalnız asgarî adet eşiğidir; istatistiksel güven garantisi değildir.
CEZA_KATSAYISI = 1.0
SKOR_ESITLIK_TOLERANSI = 1e-9
DETAY_GRAFIK_URET = True
MAKSIMUM_DETAY_GRAFIK = None  # None: bütün ürünler ve gruplar.
EXCEL_URET = True  # openpyxl varsa Excel de yazılır; yoksa CSV ve grafikler devam eder.
GRAFIK_URET = True



SAYI_DESENI = re.compile(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\Z')
EKSIK_METINLER = {'', 'nan', 'none', 'null', 'na', 'n/a', '<na>'}


def _sayisal_eleman(x):
    """Yalnız sayı veya açık eksik değer. Metnin içinden sayı avlanmaz."""
    if x is None:
        return None
    if isinstance(x, (bool, complex)):
        raise ValueError('Boolean veya karmaşık değer ölçüm değildir.')
    if isinstance(x, str):
        if x.strip().lower() in EKSIK_METINLER:
            return None
        if not SAYI_DESENI.fullmatch(x.strip()):
            raise ValueError(f'Geçersiz sayısal eleman: {x!r}')
        if re.fullmatch(r'[+-]?\d+', x.strip()) and abs(int(x))>2**53:
            raise ValueError('Tam sayı float için güvenli hassasiyet aralığını aşıyor.')
        original = Decimal(x.strip())
        x = float(x)
        if x == 0 and original != 0:
            raise ValueError('Sayı float aralığının altında; sıfıra yuvarlanmasına izin verilmedi.')
    if not isinstance(x, (int, float, np.integer, np.floating)):
        raise ValueError(f'Desteklenmeyen eleman: {x!r}')
    # Büyük tam sayılarda sessiz float hassasiyet kaybı da kabul edilmez.
    if isinstance(x, (int, np.integer)) and abs(int(x)) > 2**53:
        raise ValueError('Tam sayı float için güvenli hassasiyet aralığını aşıyor.')
    if math.isnan(float(x)):
        return None
    if not math.isfinite(float(x)):
        raise ValueError('Sonsuz değer ölçüm olarak kabul edilmez.')
    return float(x)


def _ast_eleman(node, kaynak):
    if isinstance(node, ast.Constant):
        if isinstance(node.value,(int,float)) and not isinstance(node.value,bool):
            return _sayisal_eleman(ast.get_source_segment(kaynak,node))
        return _sayisal_eleman(node.value)
    if isinstance(node, ast.Name) and node.id.lower() in {'nan', 'none', 'null', 'na'}:
        return None
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        if not isinstance(node.operand,ast.Constant) or isinstance(node.operand.value,bool) or not isinstance(node.operand.value,(int,float)):
            raise ValueError('İşaret yalnız sayısal sabitin başında kullanılabilir.')
        val = _ast_eleman(node.operand, kaynak)
        if val is None:
            raise ValueError('İşaretli eksik değer desteklenmiyor.')
        return _sayisal_eleman(-val if isinstance(node.op, ast.USub) else val)
    raise ValueError('Hücre yalnız sayılar ve açık eksik elemanlar içerebilir.')


def listeyi_ayristir(deger):
    """Liste/tuple, tek sayı, boşluk/noktalı virgül ayracı. Virgül ondalık ayracı değildir."""
    if deger is None or (isinstance(deger, (float, np.floating)) and np.isnan(deger)):
        ham = ''
    else:
        ham = str(deger).strip()
    if ham.lower() in EKSIK_METINLER:
        return dict(degerler=[],konumlar=[],giris_adedi=0,eksik_eleman_adedi=0,durum='eksik_hucre')
    if '#' in ham:
        raise ValueError('Ölçüm hücresinde yorum/açıklama metni bulunuyor.')
    if isinstance(deger, (list, tuple)):
        elemanlar = [_sayisal_eleman(x) for x in deger]
    else:
        try:
            node = ast.parse(ham, mode='eval').body
        except SyntaxError:
            # Alternatif ayrılmış biçimler de baştan sona doğrulanır. Bozuk JSON kurtarılmaz.
            icerik = ham
            if ham[0] in '[(':
                beklenen = ']' if ham[0] == '[' else ')'
                if not ham.endswith(beklenen):
                    raise ValueError('Kapanmamış liste/tuple.')
                icerik = ham[1:-1].strip()
            if any(ch in icerik for ch in '[](){}'):
                raise ValueError('İç içe veya bozuk liste.')
            if ',' in icerik and ';' not in icerik:
                raise ValueError('Bozuk virgülle ayrılmış liste.')
            parcalar = re.split(r'\s*[,;]\s*', icerik)
            if any(not p.strip() for p in parcalar):
                raise ValueError('Ayraçlar arasında tanımsız boş eleman.')
            elemanlar = [_sayisal_eleman(t) for p in parcalar for t in p.split()]
        else:
            if isinstance(node, (ast.List, ast.Tuple)):
                elemanlar = [_ast_eleman(e,ham) for e in node.elts]
            else:
                elemanlar = [_ast_eleman(node,ham)]
    degerler = [x for x in elemanlar if x is not None]
    konumlar = [i for i,x in enumerate(elemanlar, 1) if x is not None]
    eksik = sum(x is None for x in elemanlar)
    durum = 'bos_liste' if not elemanlar else ('tamami_eksik' if not degerler else 'olcum_var')
    assert len(degerler) + eksik == len(elemanlar)
    return dict(degerler=degerler,konumlar=konumlar,giris_adedi=len(elemanlar),eksik_eleman_adedi=eksik,durum=durum)


def stringi_listeye_cevir(deger):
    """Önceki fonksiyon adını korur; hata varsa artık sessizce [] döndürmez."""
    return listeyi_ayristir(deger)['degerler']


def guvenli_dosya_adi(deger):
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', str(deger)).strip(' .')
    return (s[:85] or 'bos') + '_' + hashlib.sha256(str(deger).encode()).hexdigest()[:8]


def _kolon_sec(df, istenen, adaylar, rol):
    if istenen is not None:
        if istenen not in df.columns:
            raise ValueError(f'{rol} sütunu bulunamadı: {istenen}')
        return istenen
    bulunan = [x for x in adaylar if x in df.columns]
    if len(bulunan) != 1:
        raise ValueError(f'{rol} sütununu ayarlarda belirtin. Eşleşen adaylar: {bulunan}')
    return bulunan[0]


def veriyi_hazirla(csv_yolu, cikti, makine_sutunu=None, urun_sutunu=None,
                   hedef_sutun=None, ayirac=',', kodlama='utf-8-sig'):
    with open(csv_yolu, encoding=kodlama, newline='') as f:
        okuyucu = csv.reader(f, delimiter=ayirac)
        header = [x.strip() for x in next(okuyucu)]
        if len(set(header)) != len(header):
            raise ValueError('Yinelenen CSV sütun başlığı var.')
        for satir, values in enumerate(okuyucu, 2):
            if len(values) != len(header):
                raise ValueError(f'CSV kayıt {satir}: sütun sayısı başlıkla uyuşmuyor.')
    df = pd.read_csv(csv_yolu, sep=ayirac, encoding=kodlama, dtype=str, keep_default_na=False, na_filter=False)
    df.columns = header
    if df.empty:
        raise ValueError('CSV hiç veri satırı içermiyor.')
    m = _kolon_sec(df,makine_sutunu,['MAKINE_KODU','BUILDING_MACHINE','makine','a'],'Makine')
    u = _kolon_sec(df,urun_sutunu,['URUN_KODU','PRODUCT_CODE','urun','b'],'Ürün')
    if m == u:
        raise ValueError('Makine ve ürün sütunu aynı olamaz.')
    hedefler = [m,u] if hedef_sutun is None else ([hedef_sutun] if isinstance(hedef_sutun,str) else list(hedef_sutun))
    if not hedefler or len(set(hedefler)) != len(hedefler) or any(x not in df for x in hedefler):
        raise ValueError('HEDEF_SUTUN var olan, yinelenmeyen kolonlardan oluşmalı.')
    katmap = {}
    for c in df.columns:
        kat = c[len('tum_degerler_'):] if c.startswith('tum_degerler_') else (c[:-len('_tum_degerler')] if c.endswith('_tum_degerler') else None)
        if kat is not None:
            if not kat or kat in katmap:
                raise ValueError(f'Boş veya yinelenen kategori eşlemesi: {kat!r}')
            katmap[kat] = c
    if not katmap:
        raise ValueError('tum_degerler_X / X_tum_degerler sütunları bulunamadı.')
    kategoriler = sorted(katmap)
    gozlemler, kalite, hatalar, kapsam = [], [], [], []
    for idx, row in df.iterrows():
        makine, urun = row[m].strip(), row[u].strip()
        temel = dict(makine=makine,urun=urun,kaynak_kayit_no=int(idx)+2)
        if not makine or not urun or makine.lower() in EKSIK_METINLER or urun.lower() in EKSIK_METINLER:
            hatalar.append(dict(**temel,kategori='',ham_hucre='',hata='Makine/ürün kimliği eksik.'))
        grup = {f'grup_{i}': row[h].strip() for i,h in enumerate(hedefler)}
        kapsam.append(dict(makine=makine,urun=urun,**grup))
        for kat,col in katmap.items():
            ham = row[col]
            try:
                parsed = listeyi_ayristir(ham)
            except (ValueError, TypeError, OverflowError, RecursionError) as e:
                hatalar.append(dict(**temel,kategori=kat,ham_hucre=ham,hata=str(e)))
                continue
            aday_adetler = [c for c in [f'adet_{kat}',f'{kat}_adet'] if c in df]
            if len(aday_adetler) > 1:
                raise ValueError(f'{kat} için birden fazla adet sütunu bulundu.')
            adet_ham = row[aday_adetler[0]] if aday_adetler else ''
            bildirilen = None
            adet_durumu = 'eksik'
            if adet_ham.strip().lower() not in EKSIK_METINLER:
                try:
                    bildirilen = _sayisal_eleman(adet_ham)
                    if bildirilen is None or bildirilen < 0 or not bildirilen.is_integer():
                        raise ValueError('Adet negatif veya kesirli olamaz.')
                    adet_durumu = 'uyumlu' if int(bildirilen)==len(parsed['degerler']) else 'uyusmazlik'
                except (ValueError,OverflowError):
                    adet_durumu = 'gecersiz_adet'
            kalite.append(dict(**temel,kategori=kat,ham_hucre=ham,adet_ham=adet_ham,
                 bildirilen_adet=bildirilen,ayristirilan_adet=len(parsed['degerler']),
                 giris_adedi=parsed['giris_adedi'],eksik_eleman_adedi=parsed['eksik_eleman_adedi'],
                 hucre_durumu=parsed['durum'],adet_durumu=adet_durumu))
            for konum,deger in zip(parsed['konumlar'],parsed['degerler']):
                gozlemler.append(dict(**temel,**grup,kategori=kat,deger=deger,liste_konumu=konum))
    cikti = Path(cikti)
    pd.DataFrame(kalite).to_csv(cikti/'veri_kalitesi.csv',index=False,encoding='utf-8-sig')
    if hatalar:
        pd.DataFrame(hatalar).to_csv(cikti/'okuma_hatalari.csv',index=False,encoding='utf-8-sig')
        raise ValueError(f'{len(hatalar)} hücre/kimlik hatası. Sıralama yapılmadı. Bkz. {cikti / "okuma_hatalari.csv"}')
    kolonlar = ['makine','urun','kaynak_kayit_no']+list(grup)+['kategori','deger','liste_konumu']
    uzun = pd.DataFrame(gozlemler,columns=kolonlar)
    kalite = pd.DataFrame(kalite)
    if not uzun.empty:
        uzun['deger'] = uzun['deger'].astype(float)
    assert len(uzun) == int(kalite.ayristirilan_adet.sum())
    assert (kalite.giris_adedi == kalite.ayristirilan_adet + kalite.eksik_eleman_adedi).all()
    return dict(uzun=uzun,kalite=kalite,kapsam=pd.DataFrame(kapsam).drop_duplicates(),
                kategoriler=kategoriler,hedefler=hedefler,makine_sutunu=m,urun_sutunu=u,
                kaynak_satir_sayisi=len(df))



def gelismis_istatistik_hesapla(lst, ceza_katsayisi=1.0):
    if not 0 <= ceza_katsayisi <= 1:
        raise ValueError('İlk sürümde CEZA_KATSAYISI 0–1 arasında olmalı (yüzdelik ağırlıkları negatif olmamalı).')
    a = np.array(lst,dtype=float)
    if not np.isfinite(a).all():
        raise ValueError('İstatistiğe sonlu olmayan sayı geldi; sessiz eleme yapılmaz.')
    n = len(a)
    names = ['min','max','ortalama','q10','q25','medyan','q75','p90','std','mad','mad_sag','iqr','cv','robust_cv',
             'outlier_orani','taban_konumu','ust_yayilma_cezasi','agirlikli_ceza','istikrar_skoru']
    if not n:
        return dict(adet=0,outlier_sayisi=0,**{k:np.nan for k in names})
    q10,q25,med,q75,p90 = np.quantile(a,[.1,.25,.5,.75,.9],method='linear')
    ort = a.mean(); sd = a.std(ddof=1) if n>1 else np.nan
    mad = np.median(abs(a-med)); iqr=q75-q25
    if mad>0:
        out = .6745*abs(a-med)/mad>3
    elif iqr>0:
        out = (a<q25-1.5*iqr)|(a>q75+1.5*iqr)
    else:
        out = a!=med  # Çok tekrarlı merkezdeki az sayıdaki farklı ölçümü de görünür tut.
    taban=.2*q10+.4*q25+.4*med
    ceza=.25*(q75-med)+.15*(p90-med)
    return dict(adet=n,min=a.min(),max=a.max(),ortalama=ort,q10=q10,q25=q25,medyan=med,q75=q75,p90=p90,
        std=sd,mad=mad,mad_sag=np.median(a[a>=med]-med),iqr=iqr,
        cv=sd/abs(ort) if ort!=0 and n>1 else np.nan,
        robust_cv=1.4826*mad/abs(med) if med!=0 else np.nan,
        outlier_sayisi=int(out.sum()),outlier_orani=out.mean(),taban_konumu=taban,
        ust_yayilma_cezasi=ceza,agirlikli_ceza=ceza_katsayisi*ceza,
        istikrar_skoru=taban+ceza_katsayisi*ceza)


def _ozet_tablo(uzun, kapsam, anahtarlar, kategoriler, katsayi):
    sonuc=[]
    look={key if isinstance(key,tuple) else (key,):g.deger.tolist()
          for key,g in uzun.groupby(anahtarlar+['kategori'],sort=True,dropna=False)} if len(uzun) else {}
    for values in kapsam[anahtarlar].drop_duplicates().sort_values(anahtarlar).itertuples(index=False,name=None):
        for c in kategoriler:
            sonuc.append(dict(zip(anahtarlar,values),kategori=c,
                **gelismis_istatistik_hesapla(look.get(tuple(values)+(c,),[]),katsayi)))
    return pd.DataFrame(sonuc)


def _sirala(df, anahtarlar, minimum, tolerans):
    """Tam hassasiyetle sırala. Az veri görünür; aday sırası verilmez. Eşit skor aynı sıra."""
    r=df.copy()
    r['adet_esigi_saglandi']=r.adet>=minimum
    r['veri_durumu']=np.where(r.adet==0,'Veri yok',np.where(r.adet_esigi_saglandi,'Adet eşiği sağlandı','Az ölçüm; sıralama dışı'))
    r['sira']=pd.Series(pd.NA,index=r.index,dtype='Int64')
    r['_adet_negatif']=-r.adet
    r['_aday_disi']=~r.adet_esigi_saglandi
    kolonlar=list(dict.fromkeys(anahtarlar+['_aday_disi','istikrar_skoru','medyan','iqr','_adet_negatif']+
                                [c for c in ['makine','kategori'] if c in r]))
    r=r.sort_values(kolonlar,ascending=True,na_position='last').drop(columns=['_adet_negatif','_aday_disi'])
    for _,g in r.groupby(anahtarlar,dropna=False,sort=False):
        anchor=None; rank=0
        for idx,row in g[g.adet_esigi_saglandi].iterrows():
            if anchor is None or row.istikrar_skoru-anchor>tolerans:
                rank+=1;anchor=row.istikrar_skoru
            r.loc[idx,'sira']=rank
    return r


def _aday_etiketleri(g):
    return '; '.join(g['makine'].astype(str)+' / '+g['kategori'].astype(str))


def karsilastirmalari_hazirla(veri, minimum=3, katsayi=1.0, tolerans=1e-9):
    if not isinstance(minimum,int) or isinstance(minimum,bool) or minimum<2:
        raise ValueError('Asgarî adet en az 2 olan bir tamsayı olmalı.')
    if not np.isfinite(tolerans) or tolerans<0:
        raise ValueError('Skor eşitlik toleransı sonlu ve negatif olmayan sayı olmalı.')
    s=_ozet_tablo(veri['uzun'],veri['kapsam'],['urun','makine'],veri['kategoriler'],katsayi)
    r=_sirala(s,['urun'],minimum,tolerans)
    ayni_c=_sirala(s,['urun','kategori'],minimum,tolerans).rename(columns={'sira':'ayni_c_makine_sirasi'})
    c_sira=_sirala(s,['urun','makine'],minimum,tolerans)[['urun','makine','kategori','sira']].rename(columns={'sira':'makinede_c_sirasi'})
    r=r.merge(c_sira,on=['urun','makine','kategori'],validate='one_to_one')
    # Ürün içi Pareto: medyan, IQR, P90. Bu skor sıralamasının yerine geçmez.
    r['pareto_durumu']='Değerlendirme dışı'
    for _,g in r[r.adet_esigi_saglandi].groupby('urun'):
        values=g[['medyan','iqr','p90']].to_numpy()
        for pos,idx in enumerate(g.index):
            dominated=np.any(np.all(values<=values[pos],axis=1)&np.any(values<values[pos],axis=1))
            r.loc[idx,'pareto_durumu']='Başka aday üç ölçütte baskın' if dominated else 'Pareto adayı / ödünleşim'
    summary=[];machine_best=[];fair=[];diffs=[];yorumlar=[]
    for u,g in r.groupby('urun',sort=True):
        eligible=g[g.adet_esigi_saglandi]
        row=dict(urun=u,makine_sayisi=g.makine.nunique(),toplam_olcum=int(g.adet.sum()),
                 siralanan_aday=len(eligible),disarida_az_olcum=int(((g.adet>0)&~g.adet_esigi_saglandi).sum()),
                 en_iyi_aday='',en_kotu_aday='',en_iyi_skor=np.nan,en_kotu_skor=np.nan,skor_farki=np.nan,
                 yorum='Adet eşiğini sağlayan seçenek yok; karar üretilmedi.')
        if len(eligible):
            best=eligible[abs(eligible.istikrar_skoru-eligible.istikrar_skoru.min())<=tolerans]
            worst=eligible[abs(eligible.istikrar_skoru-eligible.istikrar_skoru.max())<=tolerans]
            row.update(en_iyi_aday=_aday_etiketleri(best),en_kotu_aday=_aday_etiketleri(worst),
                 en_iyi_skor=eligible.istikrar_skoru.min(),en_kotu_skor=eligible.istikrar_skoru.max(),
                 skor_farki=eligible.istikrar_skoru.max()-eligible.istikrar_skoru.min(),
                 yorum=('Tek sıralanabilir aday; karşılaştırmalı kazanan yok.' if len(eligible)==1 else
                        'En düşük skor en iyi; en yüksek skor en kötü. Medyan/IQR/P90 sıralamayı değiştirmez.'))
            b=best.iloc[0]
            yorumlar.append(f"**{u}:** en düşük skorlu seçenek(ler) {row['en_iyi_aday']}; skor {row['en_iyi_skor']:.3f}. "
                           f"En yüksek skorlu seçenek(ler) {row['en_kotu_aday']}; skor {row['en_kotu_skor']:.3f}. "
                           f"İlk adayın medyanı {b.medyan:.2f}, IQR'si {b.iqr:.2f}, P90'ı {b.p90:.2f}, n={int(b.adet)}. {row['yorum']}")
        else:
            yorumlar.append(f"**{u}:** {row['yorum']}")
        summary.append(row)
        for m,mg in g.groupby('makine'):
            ok=mg[mg.adet_esigi_saglandi]
            mb=dict(urun=u,makine=m,gozlenen_c='; '.join(mg.loc[mg.adet>0,'kategori']),en_iyi_c='',skor=np.nan,n=0)
            if len(ok):
                b=ok[abs(ok.istikrar_skoru-ok.istikrar_skoru.min())<=tolerans]
                mb.update(en_iyi_c='; '.join(b.kategori),skor=ok.istikrar_skoru.min(),n=int(b.iloc[0].adet))
            machine_best.append(mb)
        ms=sorted(g.makine.unique())
        sets=[set(g.loc[(g.makine==m)&g.adet_esigi_saglandi,'kategori']) for m in ms]
        ortak=sorted(set.intersection(*sets))
        for m in ms:
            fg=g[(g.makine==m)&g.kategori.isin(ortak)]
            fair.append(dict(urun=u,makine=m,ortak_kategoriler='; '.join(ortak),ortak_c_sayisi=len(ortak),
                 ortak_c_ortalama_skor=fg.istikrar_skoru.mean() if ortak else np.nan,
                 durum='Ortak C ile karşılaştırma' if ortak and len(ms)>1 else ('Tek makine; karşılaştırma yok' if len(ms)==1 else 'Ortak destekli C yok')))
        for c,cg in g.groupby('kategori'):
            cg=cg[cg.adet>0].sort_values('makine')
            for (_,a),(_,b) in itertools.combinations(cg.iterrows(),2):
                destek=bool(a.adet_esigi_saglandi and b.adet_esigi_saglandi)
                dm=b.medyan-a.medyan; di=b.iqr-a.iqr; dp=b.p90-a.p90
                if destek:
                    yorum=(f'{u}, {c}: {b.makine}, {a.makine} ile karşılaştırıldığında medyan {dm:+.2f}, '
                           f'IQR {di:+.2f}, P90 {dp:+.2f} değişiyor (B−A; n={int(b.adet)}/{int(a.adet)}).')
                else:
                    yorum=f'{u}, {c}: {a.makine}–{b.makine} karşılaştırmasında adet eşiği sağlanmıyor.'
                diffs.append(dict(urun=u,kategori=c,makine_A=a.makine,makine_B=b.makine,n_A=int(a.adet),n_B=int(b.adet),
                    medyan_farki_B_A=dm,iqr_farki_B_A=di,p90_farki_B_A=dp,skor_farki_B_A=b.istikrar_skoru-a.istikrar_skoru,
                    destekli_karsilastirma=destek,yorum=yorum))
    fair=pd.DataFrame(fair)
    fair['makine_sirasi']=pd.Series(pd.NA,index=fair.index,dtype='Int64')
    for _,g in fair[fair.durum=='Ortak C ile karşılaştırma'].groupby('urun'):
        rank=0;anchor=None
        for idx,row in g.sort_values('ortak_c_ortalama_skor').iterrows():
            if anchor is None or row.ortak_c_ortalama_skor-anchor>tolerans:
                anchor=row.ortak_c_ortalama_skor;rank+=1
            fair.loc[idx,'makine_sirasi']=rank
    grup_cols=[f'grup_{i}' for i in range(len(veri['hedefler']))]
    grup=_ozet_tablo(veri['uzun'],veri['kapsam'],grup_cols,veri['kategoriler'],katsayi)
    grup=_sirala(grup,grup_cols,minimum,tolerans)
    # Kimlikler ayrı kalır; bileşik etiket yalnız gösterim içindir.
    grup['grup_etiketi']=grup[grup_cols].astype(str).agg(' | '.join,axis=1)
    grup['adet_esigi_saglandi']=grup.adet>=minimum
    grup_karar=[]
    for key,g in grup.groupby(grup_cols,sort=True,dropna=False):
        if not isinstance(key,tuple):key=(key,)
        ok=g[g.adet_esigi_saglandi].sort_values('istikrar_skoru')
        row=dict(zip(veri['hedefler'],key),grup_etiketi=g.iloc[0].grup_etiketi,
                 SECILEN_KATEGORI='',SECILEN_SKOR=np.nan,EN_KOTU_KATEGORI='',EN_YUKSEK_SKOR=np.nan,
                 IKINCI_ALTERNATIF='',BIRINCI_IKINCI_SKOR_FARKI=np.nan,MAX_MIN_SKOR_FARKI=np.nan,
                 SECIM_DURUMU='Adet eşiği sağlanmıyor; seçim yok',SKOR_SIRALAMA_OZETI='')
        for _,c in g.iterrows():
            for met in ['adet','medyan','iqr','p90','ortalama','std','mad','taban_konumu','ust_yayilma_cezasi','istikrar_skoru']:
                row[f'{c.kategori}_{met}']=c[met]
        if len(ok):
            first=ok.istikrar_skoru.min();last=ok.istikrar_skoru.max()
            row.update(SECILEN_KATEGORI='; '.join(ok.loc[abs(ok.istikrar_skoru-first)<=tolerans,'kategori']),
                 SECILEN_SKOR=first,EN_KOTU_KATEGORI='; '.join(ok.loc[abs(ok.istikrar_skoru-last)<=tolerans,'kategori']),
                 EN_YUKSEK_SKOR=last,SECIM_DURUMU='Adet eşiği sağlandı' if len(ok)>1 else 'Tek uygun aday; kıyas yok',
                 SKOR_SIRALAMA_OZETI=' ≤ '.join(f'{c.kategori}({c.istikrar_skoru:.3f})' for _,c in ok.iterrows()))
            if len(ok)>1:
                row.update(IKINCI_ALTERNATIF=ok.iloc[1].kategori,
                    BIRINCI_IKINCI_SKOR_FARKI=ok.iloc[1].istikrar_skoru-first,MAX_MIN_SKOR_FARKI=last-first)
        grup_karar.append(row)
    return dict(urun_makine_c_siralamasi=r,urun_karar_ozeti=pd.DataFrame(summary),
                ayni_c_makine_siralamasi=ayni_c,makine_en_iyi_c=pd.DataFrame(machine_best),
                ortak_c_makine_siralamasi=fair,makineler_arasi_farklar=pd.DataFrame(diffs,
                  columns=['urun','kategori','makine_A','makine_B','n_A','n_B','medyan_farki_B_A','iqr_farki_B_A',
                           'p90_farki_B_A','skor_farki_B_A','destekli_karsilastirma','yorum']),
                grup_analizi=grup,grup_karar_tablosu=pd.DataFrame(grup_karar),yorumlar=yorumlar)



def _renkler(kategoriler):
    sabit={'C1':'#537a9a','C2':'#21876b','C3':'#b87b39','C4':'#8b6ca8'}
    return {c:sabit.get(c,plt.get_cmap('tab20')(int(hashlib.sha256(c.encode()).hexdigest()[:8],16)%20)) for c in kategoriler}


def _ecdf(ax, a, renk, etiket):
    x=np.sort(a)
    if len(x):
        # İlk ölçümden önce F=0, en büyük değerde F=1.
        ax.step(np.r_[np.nextafter(x[0],-np.inf),x],np.r_[0,np.arange(1,len(x)+1)/len(x)],where='post',color=renk,label=etiket)


def _kaydet(fig,yol):
    fig.savefig(yol,dpi=140,bbox_inches='tight')
    plt.close(fig)


def grafikleri_uret(veri, tablolar, cikti, detay=True, maksimum=None):
    cikti=Path(cikti);(cikti/'grafikler').mkdir(exist_ok=True)
    uzun=veri['uzun'];s=tablolar['urun_makine_c_siralamasi'];cats=veri['kategoriler'];renk=_renkler(cats)
    if uzun.empty:return
    bins=np.histogram_bin_edges(uzun.deger,bins=18)
    # Her çalıştırmada ortak ölçüm aralığı; sıfırlar ve uçlar kırpılmaz.
    lo,hi=uzun.deger.min(),uzun.deger.max();pad=max((hi-lo)*.04,1)
    fig,axs=plt.subplots(1,3,figsize=(16,5),layout='constrained')
    for c in cats:
        a=uzun.loc[uzun.kategori==c,'deger'].to_numpy()
        if not len(a):continue
        axs[0].hist(a,bins=bins,weights=np.full(len(a),100/len(a)),histtype='step',color=renk[c],label=f'{c} n={len(a)}')
        _ecdf(axs[1],a,renk[c],c)
        g=s[(s.kategori==c)&(s.adet>0)]
        axs[2].scatter(g.medyan,g.iqr,color=renk[c],label=c,alpha=.7)
    for ax in axs:ax.legend();ax.grid(alpha=.2)
    axs[0].set(title='Kategori içinde normalize histogram',xlabel='Ölçüm',ylabel='Kategori içi pay (%)',xlim=(lo-pad,hi+pad))
    axs[1].set(title='Genel ECDF',xlabel='Ölçüm',ylabel='Birikimli pay',xlim=(lo-pad,hi+pad))
    axs[2].set(title='Her nokta bir makine–ürün–C',xlabel='Medyan',ylabel='IQR')
    fig.suptitle('Düşük skor = daha iyi. Medyan ve IQR açıklayıcı ölçülerdir.')
    _kaydet(fig,cikti/'grafikler/01_genel_kesif.png')
    # Sayı, medyan ve skorun aynı çiftler üzerinden okunması.
    pivots=[s.pivot(index=['makine','urun'],columns='kategori',values=k).reindex(columns=cats) for k in ['adet','medyan','istikrar_skoru']]
    if len(pivots[0])<=80:
        fig,axs=plt.subplots(1,3,figsize=(16,max(5,len(pivots[0])*.25)),layout='constrained')
        for ax,p,title in zip(axs,pivots,['Ölçüm adedi','Medyan','Skor (düşük tercih edilir)']):
            arr=p.to_numpy(dtype=float);im=ax.imshow(np.ma.masked_invalid(arr),aspect='auto',cmap='Blues' if title=='Ölçüm adedi' else ('RdYlGn_r' if title.startswith('Skor') else 'Blues'))
            ax.set_xticks(range(len(cats)),cats);ax.set_yticks(range(len(p)),[f'{m} / {u}' for m,u in p.index],fontsize=7)
            ax.set_title(title);fig.colorbar(im,ax=ax,shrink=.65)
            for i in range(len(p)):
                for j in range(len(cats)):
                    if np.isfinite(arr[i,j]):
                        ax.text(j,i,f'{arr[i,j]:.0f}' if title=='Ölçüm adedi' else f'{arr[i,j]:.1f}',
                                ha='center',va='center',fontsize=6,color='black',
                                bbox=dict(facecolor='white',alpha=.5,edgecolor='none',pad=.1))
        _kaydet(fig,cikti/'grafikler/02_kapsam_medyan_skor.png')
    karar=tablolar['grup_karar_tablosu'];grup=tablolar['grup_analizi']
    fig,ax=plt.subplots(figsize=(9,4.5),layout='constrained')
    winners=[sum(c in str(x).split('; ') for x in karar.SECILEN_KATEGORI) for c in cats]
    ax.bar(cats,winners,color=[renk[c] for c in cats]);ax.set(title='Grup bazında en düşük skorlu aday sayısı (eşitler dahil)',ylabel='Grup sayısı')
    for i,n in enumerate(winners):ax.text(i,n,str(n),ha='center',va='bottom')
    _kaydet(fig,cikti/'grafikler/03_kategori_birincilikleri.png')
    if len(karar)<=80:
        p=grup.pivot(index=[c for c in grup if c.startswith('grup_') and c!='grup_etiketi'],columns='kategori',values='medyan').reindex(columns=cats)
        fig,ax=plt.subplots(figsize=(9,max(4,len(p)*.25)),layout='constrained')
        arr=p.to_numpy(dtype=float);im=ax.imshow(np.ma.masked_invalid(arr),aspect='auto',cmap='Blues')
        ax.set_xticks(range(len(cats)),cats);ax.set_yticks(range(len(p)),[str(x) for x in p.index],fontsize=7)
        ax.set_title('Seçilen gruplamada kategori medyanları');fig.colorbar(im,ax=ax)
        _kaydet(fig,cikti/'grafikler/04_grup_medyanlari.png')
    fig,axs=plt.subplots(1,2,figsize=(13,max(4,min(len(karar),25)*.25)),layout='constrained')
    nonempty=grup[grup.adet>0]
    for j,c in enumerate(cats):
        x=nonempty.loc[nonempty.kategori==c,'istikrar_skoru'].to_numpy()
        if len(x):axs[0].scatter(np.full(len(x),j),x,color=renk[c],alpha=.7)
    axs[0].set_xticks(range(len(cats)),cats);axs[0].set(title='Grup–kategori skor dağılımı',ylabel='Skor')
    gaps=karar.dropna(subset=['MAX_MIN_SKOR_FARKI']).sort_values('MAX_MIN_SKOR_FARKI',ascending=False).head(25)
    axs[1].barh(range(len(gaps)),gaps.MAX_MIN_SKOR_FARKI,color='#b87b39')
    axs[1].set_yticks(range(len(gaps)),gaps.grup_etiketi);axs[1].invert_yaxis();axs[1].set(title='Uygun adaylar arasındaki max−min farkı',xlabel='Skor farkı; güven ölçüsü değildir')
    _kaydet(fig,cikti/'grafikler/05_skor_dagilimi_ve_farklar.png')
    fig,ax=plt.subplots(figsize=(10,4.5),layout='constrained')
    for c in cats:_ecdf(ax,uzun.loc[uzun.kategori==c,'deger'].to_numpy(),renk[c],c)
    ax.set(title='Kategorilerin genel ECDF karşılaştırması',xlabel='Ölçüm',ylabel='Birikimli pay',xlim=(lo-pad,hi+pad));ax.legend();ax.grid(alpha=.2)
    _kaydet(fig,cikti/'grafikler/06_genel_ecdf.png')
    if not detay:return
    urunler=uzun.groupby('urun').size().sort_values(ascending=False).index.tolist()
    if maksimum is not None:urunler=urunler[:maksimum]
    for u in urunler:
        g=s[s.urun==u];ms=sorted(g.makine.unique())
        fig,axs=plt.subplots(2,3,figsize=(16,9),layout='constrained')
        for c in cats:
            cg=g[g.kategori==c].set_index('makine').reindex(ms)
            for ax,k in zip(axs.flat[:3],['medyan','iqr','p90']):
                ax.plot(range(len(ms)),cg[k],marker='o',label=c,color=renk[c])
        for ax,title in zip(axs.flat[:3],['Medyan','IQR','P90']):
            ax.set_xticks(range(len(ms)),ms);ax.set_title(title);ax.grid(alpha=.2)
        axs[0,0].legend(ncol=2)
        # Skor tablosunda eksik boş, eşik altı yıldızlıdır.
        p=g.pivot(index='makine',columns='kategori',values='istikrar_skoru').reindex(index=ms,columns=cats)
        n=g.pivot(index='makine',columns='kategori',values='adet').reindex(index=ms,columns=cats)
        e=g.pivot(index='makine',columns='kategori',values='adet_esigi_saglandi').reindex(index=ms,columns=cats)
        axs[1,0].axis('off')
        texts=[[('—' if pd.isna(p.loc[m,c]) else f'{p.loc[m,c]:.2f} (n={int(n.loc[m,c])})'+(' *' if not e.loc[m,c] else '')) for c in cats] for m in ms]
        t=axs[1,0].table(cellText=texts,rowLabels=ms,colLabels=cats,loc='center');t.auto_set_font_size(False);t.set_fontsize(8);t.scale(1,1.6)
        axs[1,0].set_title('Skor ve adet (* eşik altı; — veri yok)')
        for c in cats:
            cg=tablolar['ayni_c_makine_siralamasi']
            cg=cg[(cg.urun==u)&(cg.kategori==c)&cg.adet_esigi_saglandi]
            if len(cg)<2:continue
            ref=cg.sort_values(['istikrar_skoru','makine']).iloc[0]
            for _,row in cg.iterrows():
                referans=row.makine==ref.makine
                axs[1,1].scatter(row.medyan-ref.medyan,row.p90-ref.p90,color=renk[c],marker='o',
                                label=f'{c}: ref. {ref.makine}' if referans else None)
                if not referans:
                    axs[1,1].annotate(f'{row.makine}/{c}',(row.medyan-ref.medyan,row.p90-ref.p90),fontsize=7,xytext=(3,3),textcoords='offset points')
        axs[1,1].axhline(0,color='gray',lw=.8);axs[1,1].axvline(0,color='gray',lw=.8)
        axs[1,1].set(title='Aynı C içinde en düşük skora göre fark',xlabel='Medyan farkı',ylabel='P90 farkı')
        axs[1,1].margins(.2)
        handles,labels=axs[1,1].get_legend_handles_labels()
        if handles:axs[1,1].legend(handles,labels,fontsize=7,loc='upper left')
        mg=g[g.adet>0]
        for c in cats:
            cg=mg[mg.kategori==c]
            axs[1,2].scatter(cg.medyan,cg.iqr,color=renk[c],label=c)
            for _,row in cg.iterrows():axs[1,2].annotate(row.makine,(row.medyan,row.iqr),fontsize=7,xytext=(3,3),textcoords='offset points')
        # Tek karar görünümü: adayları yalnız skora göre küçükten büyüğe sırala.
        axs[1,2].clear()
        ranked=g[g.adet_esigi_saglandi].sort_values(['istikrar_skoru','makine','kategori'])
        if len(ranked):
            best=ranked.istikrar_skoru.min();worst=ranked.istikrar_skoru.max()
            bar_colors=['#21876b' if abs(v-best)<=SKOR_ESITLIK_TOLERANSI else
                        '#bb4747' if abs(v-worst)<=SKOR_ESITLIK_TOLERANSI else '#9aa9b4'
                        for v in ranked.istikrar_skoru]
            axs[1,2].barh(range(len(ranked)),ranked.istikrar_skoru,color=bar_colors)
            axs[1,2].set_yticks(range(len(ranked)),ranked.makine+' / '+ranked.kategori,fontsize=8)
            axs[1,2].invert_yaxis()
            for j,(_,r) in enumerate(ranked.iterrows()):
                suffix=' EN İYİ' if abs(r.istikrar_skoru-best)<=SKOR_ESITLIK_TOLERANSI else (
                       ' EN KÖTÜ' if abs(r.istikrar_skoru-worst)<=SKOR_ESITLIK_TOLERANSI else '')
                axs[1,2].text(r.istikrar_skoru,j,f' {r.istikrar_skoru:.2f}'+suffix,va='center',fontsize=7)
            low=min(0,float(ranked.istikrar_skoru.min()))
            high=max(0,float(ranked.istikrar_skoru.max()))
            axs[1,2].set_xlim(low-abs(low)*.05,high+max(high-low,1)*.55)
        else:
            axs[1,2].text(.5,.5,'Adet eşiğini sağlayan aday yok',transform=axs[1,2].transAxes,ha='center')
        axs[1,2].set(title='Karar sırası: en düşük skor en üstte',xlabel='Skor — düşük daha iyi')
        fig.suptitle(f'{u}: EN İYİ = EN DÜŞÜK SKOR; EN KÖTÜ = EN YÜKSEK SKOR. Yeşil: en iyi, kırmızı: en kötü.')
        _kaydet(fig,cikti/'grafikler'/f'urun_{guvenli_dosya_adi(u)}.png')
    # Önceki altı panel korunur; tüm panellerde aynı aday kapsamı kullanılır.
    grupcols=[f'grup_{i}' for i in range(len(veri['hedefler']))]
    grouped=list(uzun.groupby(grupcols,dropna=False,sort=True))
    grouped.sort(key=lambda z:len(z[1]),reverse=True)
    if maksimum is not None:grouped=grouped[:maksimum]
    for key,g in grouped:
        if not isinstance(key,tuple):key=(key,)
        label=' | '.join(map(str,key));oz=tablolar['grup_analizi']
        for col,v in zip(grupcols,key):oz=oz[oz[col]==v]
        ok=oz[oz.adet_esigi_saglandi];ref=ok.istikrar_skoru.min() if len(ok) else np.nan
        fig,axs=plt.subplots(2,3,figsize=(16,9),layout='constrained')
        for j,c in enumerate(cats):
            a=g.loc[g.kategori==c,'deger'].to_numpy();row=oz[oz.kategori==c].iloc[0]
            if not len(a):
                axs[0,1].text(j,(lo+hi)/2,'Veri yok',rotation=90,ha='center',color='gray');continue
            axs[0,0].hist(a,bins=bins,weights=np.full(len(a),100/len(a)),histtype='step',color=renk[c],label=c)
            vals,counts=np.unique(a,return_counts=True)
            for val,count in zip(vals,counts):axs[0,1].scatter(j+np.arange(count)*.035,np.repeat(val,count),s=14,color=renk[c],alpha=.65)
            axs[0,1].plot([j,j],[row.q25,row.q75],color=renk[c],lw=5,alpha=.5)
            axs[0,1].scatter(j,row.medyan,marker='D',color=renk[c],edgecolor='black',s=35)
            axs[0,2].bar(j,row.taban_konumu,color='#537a9a')
            axs[0,2].bar(j,row.agirlikli_ceza,bottom=row.taban_konumu,color='#b87b39')
            _ecdf(axs[1,0],a,renk[c],f'{c} n={len(a)}')
            axs[1,1].errorbar(j,row.medyan,yerr=[[row.medyan-row.q25],[row.q75-row.medyan]],fmt='o',color=renk[c],capsize=5)
            if row.adet_esigi_saglandi:
                axs[1,2].barh(j,row.istikrar_skoru-ref,color=renk[c])
                axs[1,2].text(row.istikrar_skoru-ref,j,f'  +{row.istikrar_skoru-ref:.2f}',va='center',fontsize=8)
            else:axs[1,2].text(0,j,'Adet eşiği altında',fontsize=8,va='center')
        for ax in [axs[0,1],axs[0,2],axs[1,1]]:ax.set_xticks(range(len(cats)),cats)
        axs[1,2].set_yticks(range(len(cats)),cats)
        titles=['Histogram (kategori içi %)','Gerçek noktalar, Q25–Q75 ve medyan','Skor = taban (mavi) + ağırlıklı ceza (turuncu)',
                'ECDF','Medyan ve Q25–Q75 (güven aralığı değil)','Uygun adayların en düşük skoruna fark']
        for ax,title in zip(axs.flat,titles):ax.set_title(title,fontsize=10);ax.grid(alpha=.15)
        for ax in [axs[0,0],axs[1,0]]:ax.set_xlim(lo-pad,hi+pad);ax.legend(fontsize=8)
        for ax in [axs[0,1],axs[1,1]]:ax.set_ylim(lo-pad,hi+pad)
        fig.suptitle(f'{" / ".join(veri["hedefler"])} = {label}\nEksikler sıfır değildir; az ölçüm sıralamaya girmez. n={len(g)}')
        _kaydet(fig,cikti/'grafikler'/f'grup_{guvenli_dosya_adi(repr(key))}.png')



def _markdown_tablo(df, kolonlar, maksimum=None):
    df=df[kolonlar].head(maksimum) if maksimum is not None else df[kolonlar]
    def fmt(v):
        if pd.isna(v):return '—'
        if isinstance(v,(float,np.floating)):return f'{v:.3f}'
        return str(v).replace('|',' / ').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(kolonlar)+' |','|'+'|'.join(['---']*len(kolonlar))+'|']+
                     ['| '+' | '.join(fmt(x) for x in row)+' |' for row in df.itertuples(index=False,name=None)])


def raporu_yaz(veri, tablolar, cikti, minimum, katsayi):
    p=Path(cikti)
    lines=['# Ürün–makine–C sıralaması', '',
      f"Kaynak: `{p.name}`. {veri['kaynak_satir_sayisi']} kaynak satırı; {len(veri['uzun'])} sayısal ölçüm.", '',
      '**EN İYİ = EN DÜŞÜK SKOR. EN KÖTÜ = EN YÜKSEK SKOR. Sıra 1 en düşük skora aittir.** '
      'Skor bir istatistiksel güven veya zaman içi kararlılık ölçüsü değildir. Makine/parti/ayar etkileri nedensel olarak ayrılmamıştır.', '',
      f'Asgarî adet: {minimum}. Eşik altındaki ölçümler korunur, aday sırası verilmez. Eşit skorlarda adaylar birlikte gösterilir. '
      'Tek uygun seçenek varsa karşılaştırmalı kazanan sayılmaz.', '',
      f'Skor = 0.20 Q10 + 0.40 Q25 + 0.40 Medyan + {katsayi:g} × [0.25(Q75−Medyan) + 0.15(P90−Medyan)]. '
      'Katsayı 1 iken medyan terimi sadeleşir. Tam hassasiyetle sıralanır; tabloda gösterim yuvarlanır.', '',
      'İki ayrı makine sorusu: Her makinenin en iyi mevcut C’siyle karşılaştırma, ayar seçimine izin verir. '
      'Ortak-C tablosu ise bütün makinelerde adet eşiğini sağlayan aynı C kümesini eşit ağırlıkla kullanır. '
      'Bu ortalama skor, gözlenen ortak kapsamın betimsel özetidir; gerçek üretim karışımı değildir.', '',
      '## Veri kalitesi', '']
    k=veri['kalite']
    lines.extend([f"- Eksik hücre: {int((k.hucre_durumu=='eksik_hucre').sum())}; boş liste: {int((k.hucre_durumu=='bos_liste').sum())}.",
      f"- Liste içindeki açık eksik eleman: {int(k.eksik_eleman_adedi.sum())}; korunmuş gerçek sıfır: {int((veri['uzun'].deger==0).sum())}.",
      f"- Bildirilen adet uyuşmazlığı: {int((k.adet_durumu=='uyusmazlik').sum())}; geçersiz adet: {int((k.adet_durumu=='gecersiz_adet').sum())}.",
      'Adetler kullanılabilir sayısal ölçümleri sayar. Kaynak adetleri değiştirilmez. Tam kayıt `veri_kalitesi.csv` dosyasındadır.', '',
      '## Ürün başına en iyi ve en kötü (yalnız skor)' , '',
      _markdown_tablo(tablolar['urun_karar_ozeti'],['urun','en_iyi_aday','en_iyi_skor','en_kotu_aday','en_kotu_skor','siralanan_aday']), ''])
    for u in sorted(tablolar['urun_karar_ozeti'].urun):
        row=tablolar['urun_karar_ozeti'].set_index('urun').loc[u]
        lines.extend([f'## Ürün {u}', '', next(x for x in tablolar['yorumlar'] if x.startswith(f'**{u}:**')), '',
            '### Mevcut makine–C seçenekleri', '',
            _markdown_tablo(tablolar['urun_makine_c_siralamasi'].query('urun == @u'),
               ['makine','kategori','sira','adet','medyan','iqr','p90','istikrar_skoru','veri_durumu','pareto_durumu']), '',
            '### C sabitken makineler', '',
            _markdown_tablo(tablolar['ayni_c_makine_siralamasi'].query('urun == @u'),
               ['kategori','makine','ayni_c_makine_sirasi','adet','medyan','iqr','p90','istikrar_skoru']), '',
            '### Ek görünüm: ortak C ortalaması (makine–C kazananını değiştirmez)' , '',
            _markdown_tablo(tablolar['ortak_c_makine_siralamasi'].query('urun == @u').sort_values('makine_sirasi'),
               ['makine','ortak_kategoriler','ortak_c_ortalama_skor','makine_sirasi','durum']), '',
            '### Aynı C için ölçülmüş makine farkları', ''])
        d=tablolar['makineler_arasi_farklar']
        for yorum in d.loc[d.urun==u,'yorum']:lines.append('- '+yorum)
        if not (d.urun==u).any():lines.append('İki makinede ortak gözlenen kategori olmadığı için karşılaştırma yok.')
        # Skorun en düşük medyan/en dar IQR ile aynı olmak zorunda olmadığını göster.
        a=tablolar['urun_makine_c_siralamasi']
        a=a[(a.urun==u)&a.adet_esigi_saglandi]
        if len(a):
            med=a[abs(a.medyan-a.medyan.min())<1e-12];iqr=a[abs(a.iqr-a.iqr.min())<1e-12]
            lines.extend(['',f'Açıklayıcı ölçüler: en düşük medyan {_aday_etiketleri(med)}; en dar IQR {_aday_etiketleri(iqr)}. '
                          'Bu bilgiler ayrı bir en iyi seçmez; karar yalnız en düşük skora göre verilir.'])
        img=p/'grafikler'/f'urun_{guvenli_dosya_adi(u)}.png'
        if img.exists():lines.extend(['',f'![{u} makine ve C karşılaştırması]({img.resolve().as_posix()})'])
        lines.append('')
    lines.extend(['## İzlenebilirlik', '',
      'Ham ölçümlerde kaynak CSV kayıt numarası, liste konumu, makine, ürün ve kategori korunur. '
      'Liste konumu zaman değildir. Eksiklerin yerine sıfır konmaz, uç ölçümler silinmez. '
      'Kaynak kopyası ve SHA-256, ayarlar ve sürümler `calisma_kaydi.json` içindedir. '
      'Dosya adındaki benzersiz çalışma kimliği eski sonuçların üzerine yazılmasını önler.'])
    (p/'Rapor.md').write_text('\n'.join(lines),encoding='utf-8')


def analizi_calistir(csv_dosya_adi, cikti_koku='analiz_ciktilari', makine_sutunu=None, urun_sutunu=None,
                    hedef_sutun=None, minimum=3, katsayi=1., tolerans=1e-9,
                    ayirac=',', kodlama='utf-8-sig', grafik=True, detay=True, maksimum=None, excel=True):
    kaynak=Path(csv_dosya_adi).expanduser().resolve()
    if not kaynak.is_file():raise FileNotFoundError(f'CSV bulunamadı: {kaynak}')
    if maksimum is not None and (not isinstance(maksimum,int) or isinstance(maksimum,bool) or maksimum<1):
        raise ValueError('MAKSIMUM_DETAY_GRAFIK pozitif tamsayı veya None olmalı.')
    if not isinstance(minimum,int) or isinstance(minimum,bool) or minimum<2:
        raise ValueError('Asgarî adet en az 2 olan bir tamsayı olmalı.')
    if not np.isfinite(katsayi) or not 0<=katsayi<=1:
        raise ValueError('CEZA_KATSAYISI 0–1 arasında olmalı.')
    stamp=datetime.now().astimezone().strftime('%Y%m%d_%H%M%S_%f')
    cikti=Path(cikti_koku).resolve()/f'{guvenli_dosya_adi(kaynak.stem)}_{stamp}_{uuid4().hex[:6]}'
    cikti.mkdir(parents=True,exist_ok=False)
    shutil.copyfile(kaynak,cikti/'kaynak.csv')
    meta=dict(durum='basladi',olusturma_zamani=datetime.now().astimezone().isoformat(),kaynak=str(kaynak),
         kaynak_sha256=hashlib.sha256((cikti/'kaynak.csv').read_bytes()).hexdigest(),
         ayarlar=dict(makine_sutunu=makine_sutunu,urun_sutunu=urun_sutunu,hedef_sutun=hedef_sutun,
         minimum=minimum,katsayi=katsayi,tolerans=tolerans,ayirac=ayirac,kodlama=kodlama,grafik=grafik,detay=detay,maksimum=maksimum,excel=excel),
         surumler=dict(pandas=pd.__version__,numpy=np.__version__),uyarilar=[])
    analiz_kodu=cikti/'referans_best.py'
    shutil.copyfile(Path(__file__),analiz_kodu)
    meta['analiz_kodu_sha256']=hashlib.sha256(analiz_kodu.read_bytes()).hexdigest()
    notebook=Path('best.ipynb')
    if notebook.is_file():
        shutil.copyfile(notebook,cikti/'referans_best.ipynb')
        meta['notebook_sha256']=hashlib.sha256(notebook.read_bytes()).hexdigest()
    def kaydet():
        (cikti/'calisma_kaydi.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
    kaydet()
    try:
        veri=veriyi_hazirla(cikti/'kaynak.csv',cikti,makine_sutunu,urun_sutunu,hedef_sutun,ayirac,kodlama)
        tablolar=karsilastirmalari_hazirla(veri,minimum,katsayi,tolerans)
        veri['uzun'].to_csv(cikti/'ham_olcumler.csv',index=False,encoding='utf-8-sig')
        for name,table in tablolar.items():
            if isinstance(table,pd.DataFrame):table.to_csv(cikti/f'{name}.csv',index=False,encoding='utf-8-sig')
        if grafik:grafikleri_uret(veri,tablolar,cikti,detay,maksimum)
        raporu_yaz(veri,tablolar,cikti,minimum,katsayi)
        if excel:
            try:
                import openpyxl
            except ImportError:
                mesaj='openpyxl yok: Excel atlandı; bütün CSV tabloları, rapor ve grafikler hazır.'
                meta['uyarilar'].append(mesaj);warnings.warn(mesaj)
            else:
                with pd.ExcelWriter(cikti/'analiz_tablolari.xlsx',engine='openpyxl') as writer:
                    for name,table in tablolar.items():
                        if isinstance(table,pd.DataFrame):table.to_excel(writer,sheet_name=name[:31],index=False)
                    veri['kalite'].to_excel(writer,sheet_name='veri_kalitesi',index=False)
                    veri['uzun'].to_excel(writer,sheet_name='ham_olcumler',index=False)
        meta.update(durum='tamamlandi',kaynak_satiri=veri['kaynak_satir_sayisi'],sayisal_olcum=len(veri['uzun']),
            giris_elemani=int(veri['kalite'].giris_adedi.sum()),eksik_eleman=int(veri['kalite'].eksik_eleman_adedi.sum()),
            gercek_sifir=int((veri['uzun'].deger==0).sum()),
            adet_uyusmazligi=int((veri['kalite'].adet_durumu=='uyusmazlik').sum()),
            urun=len(tablolar['urun_karar_ozeti']),makine=veri['kapsam'].makine.nunique(),
            cozulen_sutunlar=dict(makine=veri['makine_sutunu'],urun=veri['urun_sutunu'],hedef=veri['hedefler']))
        kaydet()
    except Exception as e:
        meta.update(durum='hata',hata=f'{type(e).__name__}: {e}');kaydet();raise
    print(f'Tamamlandı: {len(veri["uzun"])} ölçüm; {len(tablolar["urun_karar_ozeti"])} ürün.\nRapor: {cikti / "Rapor.md"}')
    return dict(cikti_klasoru=cikti,veri=veri,tablolar=tablolar,kayit=meta)



if __name__ == '__main__':
    sonuc = analizi_calistir(
        CSV_DOSYA_ADI, OZEL_CIKTI_KLASORU, MAKINE_SUTUNU, URUN_SUTUNU, HEDEF_SUTUN,
        minimum=MIN_GUVENILIR_ADET, katsayi=CEZA_KATSAYISI, tolerans=SKOR_ESITLIK_TOLERANSI,
        ayirac=CSV_AYRACI, kodlama=CSV_KODLAMA, grafik=GRAFIK_URET, detay=DETAY_GRAFIK_URET,
        maksimum=MAKSIMUM_DETAY_GRAFIK, excel=EXCEL_URET,
    )
    print(sonuc['tablolar']['urun_karar_ozeti'].to_string(index=False))
