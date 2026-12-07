import hashlib
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .veri import guvenli_dosya_adi


def _renkler(kategoriler):
    sabit = {"C1": "#537a9a", "C2": "#21876b", "C3": "#b87b39", "C4": "#8b6ca8"}
    return {
        c: sabit.get(c, plt.get_cmap("tab20")(int(hashlib.sha256(c.encode()).hexdigest()[:8], 16) % 20))
        for c in kategoriler
    }


def _ecdf(ax, a, renk, etiket):
    x = np.sort(a)
    if len(x):
        # İlk ölçümden önce F=0, en büyük değerde F=1.
        ax.step(
            np.r_[np.nextafter(x[0], -np.inf), x],
            np.r_[0, np.arange(1, len(x) + 1) / len(x)],
            where="post",
            color=renk,
            label=etiket,
        )


def _kaydet(fig, yol):
    fig.savefig(yol, dpi=140, bbox_inches="tight")
    plt.close(fig)


def grafikleri_uret(veri, tablolar, cikti, detay=True, maksimum=None, tolerans=1e-9):
    cikti = Path(cikti)
    (cikti / "grafikler").mkdir(exist_ok=True)
    uzun = veri["uzun"]
    s = tablolar["urun_makine_c_siralamasi"]
    cats = veri["kategoriler"]
    renk = _renkler(cats)
    if uzun.empty:
        return
    bins = np.histogram_bin_edges(uzun.deger, bins=18)
    # Her çalıştırmada ortak ölçüm aralığı; sıfırlar ve uçlar kırpılmaz.
    lo, hi = uzun.deger.min(), uzun.deger.max()
    pad = max((hi - lo) * 0.04, 1)
    fig, axs = plt.subplots(1, 3, figsize=(16, 5), layout="constrained")
    for c in cats:
        a = uzun.loc[uzun.kategori == c, "deger"].to_numpy()
        if not len(a):
            continue
        axs[0].hist(
            a,
            bins=bins,
            weights=np.full(len(a), 100 / len(a)),
            histtype="step",
            color=renk[c],
            label=f"{c} n={len(a)}",
        )
        _ecdf(axs[1], a, renk[c], c)
        g = s[(s.kategori == c) & (s.adet > 0)]
        axs[2].scatter(g.medyan, g.iqr, color=renk[c], label=c, alpha=0.7)
    for ax in axs:
        ax.legend()
        ax.grid(alpha=0.2)
    axs[0].set(
        title="Kategori içinde normalize histogram",
        xlabel="Ölçüm",
        ylabel="Kategori içi pay (%)",
        xlim=(lo - pad, hi + pad),
    )
    axs[1].set(title="Genel ECDF", xlabel="Ölçüm", ylabel="Birikimli pay", xlim=(lo - pad, hi + pad))
    axs[2].set(title="Her nokta bir makine–ürün–C", xlabel="Medyan", ylabel="IQR")
    fig.suptitle("Düşük skor = daha iyi. Medyan ve IQR açıklayıcı ölçülerdir.")
    _kaydet(fig, cikti / "grafikler/01_genel_kesif.png")
    # Sayı, medyan ve skorun aynı çiftler üzerinden okunması.
    pivots = [
        s.pivot(index=["makine", "urun"], columns="kategori", values=k).reindex(columns=cats)
        for k in ["adet", "medyan", "istikrar_skoru"]
    ]
    if len(pivots[0]) <= 80:
        fig, axs = plt.subplots(1, 3, figsize=(16, max(5, len(pivots[0]) * 0.25)), layout="constrained")
        for ax, p, title in zip(axs, pivots, ["Ölçüm adedi", "Medyan", "Skor (düşük tercih edilir)"]):
            arr = p.to_numpy(dtype=float)
            im = ax.imshow(
                np.ma.masked_invalid(arr),
                aspect="auto",
                cmap="Blues"
                if title == "Ölçüm adedi"
                else ("RdYlGn_r" if title.startswith("Skor") else "Blues"),
            )
            ax.set_xticks(range(len(cats)), cats)
            ax.set_yticks(range(len(p)), [f"{m} / {u}" for m, u in p.index], fontsize=7)
            ax.set_title(title)
            fig.colorbar(im, ax=ax, shrink=0.65)
            for i in range(len(p)):
                for j in range(len(cats)):
                    if np.isfinite(arr[i, j]):
                        ax.text(
                            j,
                            i,
                            f"{arr[i, j]:.0f}" if title == "Ölçüm adedi" else f"{arr[i, j]:.1f}",
                            ha="center",
                            va="center",
                            fontsize=6,
                            color="black",
                            bbox=dict(facecolor="white", alpha=0.5, edgecolor="none", pad=0.1),
                        )
        _kaydet(fig, cikti / "grafikler/02_kapsam_medyan_skor.png")
    karar = tablolar["grup_karar_tablosu"]
    grup = tablolar["grup_analizi"]
    fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
    winners = [sum(c in str(x).split("; ") for x in karar.SECILEN_KATEGORI) for c in cats]
    ax.bar(cats, winners, color=[renk[c] for c in cats])
    ax.set(title="Grup bazında en düşük skorlu aday sayısı (eşitler dahil)", ylabel="Grup sayısı")
    for i, n in enumerate(winners):
        ax.text(i, n, str(n), ha="center", va="bottom")
    _kaydet(fig, cikti / "grafikler/03_kategori_birincilikleri.png")
    if len(karar) <= 80:
        p = grup.pivot(
            index=[c for c in grup if c.startswith("grup_") and c != "grup_etiketi"],
            columns="kategori",
            values="medyan",
        ).reindex(columns=cats)
        fig, ax = plt.subplots(figsize=(9, max(4, len(p) * 0.25)), layout="constrained")
        arr = p.to_numpy(dtype=float)
        im = ax.imshow(np.ma.masked_invalid(arr), aspect="auto", cmap="Blues")
        ax.set_xticks(range(len(cats)), cats)
        ax.set_yticks(range(len(p)), [str(x) for x in p.index], fontsize=7)
        for (satir, sutun), medyan in np.ndenumerate(arr):
            if np.isfinite(medyan):
                etiket = f"{medyan:.6g}".replace(".", ",")
                renkli_zemin = im.cmap(im.norm(medyan))
                parlaklik = np.dot(renkli_zemin[:3], [0.2126, 0.7152, 0.0722])
                yazi_rengi = "white" if parlaklik < 0.45 else "black"
            else:
                etiket, yazi_rengi = "—", "dimgray"
            ax.text(sutun, satir, etiket, ha="center", va="center", fontsize=8, color=yazi_rengi)
        ax.set_title("Seçilen gruplamada kategori medyanları")
        ax.set_xlabel("Kategori (— ölçüm yok)")
        fig.colorbar(im, ax=ax, label="Medyan")
        _kaydet(fig, cikti / "grafikler/04_grup_medyanlari.png")
    fig, axs = plt.subplots(1, 2, figsize=(13, max(4, min(len(karar), 25) * 0.25)), layout="constrained")
    nonempty = grup[grup.adet > 0]
    for j, c in enumerate(cats):
        x = nonempty.loc[nonempty.kategori == c, "istikrar_skoru"].to_numpy()
        if len(x):
            axs[0].scatter(np.full(len(x), j), x, color=renk[c], alpha=0.7)
    axs[0].set_xticks(range(len(cats)), cats)
    axs[0].set(title="Grup–kategori skor dağılımı", ylabel="Skor")
    gaps = (
        karar.dropna(subset=["MAX_MIN_SKOR_FARKI"])
        .sort_values("MAX_MIN_SKOR_FARKI", ascending=False)
        .head(25)
    )
    axs[1].barh(range(len(gaps)), gaps.MAX_MIN_SKOR_FARKI, color="#b87b39")
    axs[1].set_yticks(range(len(gaps)), gaps.grup_etiketi)
    axs[1].invert_yaxis()
    axs[1].set(title="Uygun adaylar arasındaki max−min farkı", xlabel="Skor farkı; güven ölçüsü değildir")
    _kaydet(fig, cikti / "grafikler/05_skor_dagilimi_ve_farklar.png")
    fig, ax = plt.subplots(figsize=(10, 4.5), layout="constrained")
    for c in cats:
        _ecdf(ax, uzun.loc[uzun.kategori == c, "deger"].to_numpy(), renk[c], c)
    ax.set(
        title="Kategorilerin genel ECDF karşılaştırması",
        xlabel="Ölçüm",
        ylabel="Birikimli pay",
        xlim=(lo - pad, hi + pad),
    )
    ax.legend()
    ax.grid(alpha=0.2)
    _kaydet(fig, cikti / "grafikler/06_genel_ecdf.png")
    if not detay:
        return
    urunler = uzun.groupby("urun").size().sort_values(ascending=False).index.tolist()
    if maksimum is not None:
        urunler = urunler[:maksimum]
    for u in urunler:
        g = s[s.urun == u]
        ms = sorted(g.makine.unique())
        fig, axs = plt.subplots(2, 3, figsize=(16, 9), layout="constrained")
        for c in cats:
            cg = g[g.kategori == c].set_index("makine").reindex(ms)
            for ax, k in zip(axs.flat[:3], ["medyan", "iqr", "p90"]):
                ax.plot(range(len(ms)), cg[k], marker="o", label=c, color=renk[c])
        for ax, title in zip(axs.flat[:3], ["Medyan", "IQR", "P90"]):
            ax.set_xticks(range(len(ms)), ms)
            ax.set_title(title)
            ax.grid(alpha=0.2)
        axs[0, 0].legend(ncol=2)
        # Skor tablosunda eksik boş, eşik altı yıldızlıdır.
        p = g.pivot(index="makine", columns="kategori", values="istikrar_skoru").reindex(
            index=ms, columns=cats
        )
        n = g.pivot(index="makine", columns="kategori", values="adet").reindex(index=ms, columns=cats)
        e = g.pivot(index="makine", columns="kategori", values="adet_esigi_saglandi").reindex(
            index=ms, columns=cats
        )
        axs[1, 0].axis("off")
        texts = [
            [
                (
                    "—"
                    if pd.isna(p.loc[m, c])
                    else f"{p.loc[m, c]:.2f} (n={int(n.loc[m, c])})" + (" *" if not e.loc[m, c] else "")
                )
                for c in cats
            ]
            for m in ms
        ]
        t = axs[1, 0].table(cellText=texts, rowLabels=ms, colLabels=cats, loc="center")
        t.auto_set_font_size(False)
        t.set_fontsize(8)
        t.scale(1, 1.6)
        axs[1, 0].set_title("Skor ve adet (* eşik altı; — veri yok)")
        for c in cats:
            cg = tablolar["ayni_c_makine_siralamasi"]
            cg = cg[(cg.urun == u) & (cg.kategori == c) & cg.adet_esigi_saglandi]
            if len(cg) < 2:
                continue
            ref = cg.sort_values(["istikrar_skoru", "makine"]).iloc[0]
            for _, row in cg.iterrows():
                referans = row.makine == ref.makine
                axs[1, 1].scatter(
                    row.medyan - ref.medyan,
                    row.p90 - ref.p90,
                    color=renk[c],
                    marker="o",
                    label=f"{c}: ref. {ref.makine}" if referans else None,
                )
                if not referans:
                    axs[1, 1].annotate(
                        f"{row.makine}/{c}",
                        (row.medyan - ref.medyan, row.p90 - ref.p90),
                        fontsize=7,
                        xytext=(3, 3),
                        textcoords="offset points",
                    )
        axs[1, 1].axhline(0, color="gray", lw=0.8)
        axs[1, 1].axvline(0, color="gray", lw=0.8)
        axs[1, 1].set(
            title="Aynı C içinde en düşük skora göre fark", xlabel="Medyan farkı", ylabel="P90 farkı"
        )
        axs[1, 1].margins(0.2)
        handles, labels = axs[1, 1].get_legend_handles_labels()
        if handles:
            axs[1, 1].legend(handles, labels, fontsize=7, loc="upper left")
        ranked = g[g.adet_esigi_saglandi].sort_values(["istikrar_skoru", "makine", "kategori"])
        if len(ranked):
            best = ranked.istikrar_skoru.min()
            worst = ranked.istikrar_skoru.max()
            bar_colors = [
                "#21876b"
                if abs(v - best) <= tolerans
                else "#bb4747"
                if abs(v - worst) <= tolerans
                else "#9aa9b4"
                for v in ranked.istikrar_skoru
            ]
            axs[1, 2].barh(range(len(ranked)), ranked.istikrar_skoru, color=bar_colors)
            axs[1, 2].set_yticks(range(len(ranked)), ranked.makine + " / " + ranked.kategori, fontsize=8)
            axs[1, 2].invert_yaxis()
            for j, (_, r) in enumerate(ranked.iterrows()):
                suffix = (
                    " EN İYİ"
                    if abs(r.istikrar_skoru - best) <= tolerans
                    else (" EN KÖTÜ" if abs(r.istikrar_skoru - worst) <= tolerans else "")
                )
                axs[1, 2].text(
                    r.istikrar_skoru, j, f" {r.istikrar_skoru:.2f}" + suffix, va="center", fontsize=7
                )
            low = min(0, float(ranked.istikrar_skoru.min()))
            high = max(0, float(ranked.istikrar_skoru.max()))
            axs[1, 2].set_xlim(low - abs(low) * 0.05, high + max(high - low, 1) * 0.55)
        else:
            axs[1, 2].text(
                0.5, 0.5, "Adet eşiğini sağlayan aday yok", transform=axs[1, 2].transAxes, ha="center"
            )
        axs[1, 2].set(title="Karar sırası: en düşük skor en üstte", xlabel="Skor — düşük daha iyi")
        fig.suptitle(
            f"{u}: EN İYİ = EN DÜŞÜK SKOR; EN KÖTÜ = EN YÜKSEK SKOR. Yeşil: en iyi, kırmızı: en kötü."
        )
        _kaydet(fig, cikti / "grafikler" / f"urun_{guvenli_dosya_adi(u)}.png")
    # Önceki altı panel korunur; tüm panellerde aynı aday kapsamı kullanılır.
    grupcols = [f"grup_{i}" for i in range(len(veri["hedefler"]))]
    grouped = list(uzun.groupby(grupcols, dropna=False, sort=True))
    grouped.sort(key=lambda z: len(z[1]), reverse=True)
    if maksimum is not None:
        grouped = grouped[:maksimum]
    for key, g in grouped:
        if not isinstance(key, tuple):
            key = (key,)
        label = " | ".join(map(str, key))
        oz = tablolar["grup_analizi"]
        for col, v in zip(grupcols, key):
            oz = oz[oz[col] == v]
        ok = oz[oz.adet_esigi_saglandi]
        ref = ok.istikrar_skoru.min() if len(ok) else np.nan
        fig, axs = plt.subplots(2, 3, figsize=(16, 9), layout="constrained")
        for j, c in enumerate(cats):
            a = g.loc[g.kategori == c, "deger"].to_numpy()
            row = oz[oz.kategori == c].iloc[0]
            if not len(a):
                axs[0, 1].text(j, (lo + hi) / 2, "Veri yok", rotation=90, ha="center", color="gray")
                continue
            axs[0, 0].hist(
                a, bins=bins, weights=np.full(len(a), 100 / len(a)), histtype="step", color=renk[c], label=c
            )
            vals, counts = np.unique(a, return_counts=True)
            for val, count in zip(vals, counts):
                axs[0, 1].scatter(
                    j + np.arange(count) * 0.035, np.repeat(val, count), s=14, color=renk[c], alpha=0.65
                )
            axs[0, 1].plot([j, j], [row.q25, row.q75], color=renk[c], lw=5, alpha=0.5)
            axs[0, 1].scatter(j, row.medyan, marker="D", color=renk[c], edgecolor="black", s=35)
            axs[0, 2].bar(j, row.taban_konumu, color="#537a9a")
            axs[0, 2].bar(j, row.agirlikli_ceza, bottom=row.taban_konumu, color="#b87b39")
            _ecdf(axs[1, 0], a, renk[c], f"{c} n={len(a)}")
            axs[1, 1].errorbar(
                j,
                row.medyan,
                yerr=[[row.medyan - row.q25], [row.q75 - row.medyan]],
                fmt="o",
                color=renk[c],
                capsize=5,
            )
            if row.adet_esigi_saglandi:
                axs[1, 2].barh(j, row.istikrar_skoru - ref, color=renk[c])
                axs[1, 2].text(
                    row.istikrar_skoru - ref, j, f"  +{row.istikrar_skoru - ref:.2f}", va="center", fontsize=8
                )
            else:
                axs[1, 2].text(0, j, "Adet eşiği altında", fontsize=8, va="center")
        for ax in [axs[0, 1], axs[0, 2], axs[1, 1]]:
            ax.set_xticks(range(len(cats)), cats)
        axs[1, 2].set_yticks(range(len(cats)), cats)
        titles = [
            "Histogram (kategori içi %)",
            "Gerçek noktalar, Q25–Q75 ve medyan",
            "Skor = taban (mavi) + ağırlıklı ceza (turuncu)",
            "ECDF",
            "Medyan ve Q25–Q75 (güven aralığı değil)",
            "Uygun adayların en düşük skoruna fark",
        ]
        for ax, title in zip(axs.flat, titles):
            ax.set_title(title, fontsize=10)
            ax.grid(alpha=0.15)
        for ax in [axs[0, 0], axs[1, 0]]:
            ax.set_xlim(lo - pad, hi + pad)
            ax.legend(fontsize=8)
        for ax in [axs[0, 1], axs[1, 1]]:
            ax.set_ylim(lo - pad, hi + pad)
        baslik = f"{' / '.join(veri['hedefler'])} = {label}  (n={len(g)})"
        cift = g[["makine", "urun"]].drop_duplicates()
        if len(cift) == 1 and "kategori_onerileri" in tablolar:
            makine, urun = cift.iloc[0]
            oneriler = tablolar["kategori_onerileri"]
            karar = oneriler[(oneriler["Makine"] == makine) & (oneriler["Ürün"] == urun)].iloc[0]
            baslik += f"\n{makine} / {urun} · {karar['Karar']} · {karar['Gerekçe']}"
        fig.suptitle(baslik, fontsize=12, wrap=True)
        _kaydet(fig, cikti / "grafikler" / f"grup_{guvenli_dosya_adi(repr(key))}.png")
