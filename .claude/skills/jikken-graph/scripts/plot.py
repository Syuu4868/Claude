#!/usr/bin/env python3
"""実験レポート用グラフ（日本語ラベル・誤差棒・近似直線）。

使い方:
  python3 plot.py data.csv -o fig.pdf --xlabel "周期の2乗 $T^2$" --xunit "s^2" \
      --ylabel "長さ $L$" --yunit "m" [--fit linear|origin] [--logx] [--logy]
    data.csv : 列 x, y（, sy（, sx））。先頭行が見出しでもよい
    -o       : 出力。.pdf（LaTeX 用・推奨）または .png
軸ラベルは「量 / 単位」の形で書く。fit を付けると近似式と係数を凡例と標準出力に出す。
"""
import argparse
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

JP_FONTS = ["IPAexGothic", "IPAexMincho", "Noto Sans CJK JP", "Hiragino Sans", "Yu Gothic"]


def setup_font():
    have = {f.name for f in font_manager.fontManager.ttflist}
    for name in JP_FONTS:
        if name in have:
            plt.rcParams["font.family"] = name
            break
    plt.rcParams.update({
        "mathtext.fontset": "cm",
        "axes.unicode_minus": False,
        "font.size": 11,
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "pdf.fonttype": 42,
    })


def label(q, u):
    if not q:
        return ""
    return f"{q} / ${u}$" if u else q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("-o", "--out", default="fig.pdf")
    ap.add_argument("--xlabel", default="")
    ap.add_argument("--xunit", default="")
    ap.add_argument("--ylabel", default="")
    ap.add_argument("--yunit", default="")
    ap.add_argument("--fit", choices=["linear", "origin"], default=None)
    ap.add_argument("--logx", action="store_true")
    ap.add_argument("--logy", action="store_true")
    ap.add_argument("--size", default="12,8.5", help="cm 単位 幅,高さ")
    a = ap.parse_args()

    setup_font()
    raw = np.genfromtxt(a.csv, delimiter=",", dtype=float)
    raw = raw[~np.isnan(raw).any(axis=1)]
    x, y = raw[:, 0], raw[:, 1]
    sy = raw[:, 2] if raw.shape[1] > 2 else None
    sx = raw[:, 3] if raw.shape[1] > 3 else None

    w, h = (float(v) / 2.54 for v in a.size.split(","))
    fig, ax = plt.subplots(figsize=(w, h))
    ax.errorbar(x, y, yerr=sy, xerr=sx, fmt="o", ms=4, color="black",
                ecolor="black", elinewidth=0.8, capsize=2.5, label="測定値")

    if a.fit:
        wts = 1 / sy ** 2 if sy is not None else np.ones_like(y)
        if a.fit == "linear":
            A = np.vstack([x, np.ones_like(x)]).T
        else:
            A = x[:, None]
        W = np.diag(wts)
        cov = np.linalg.inv(A.T @ W @ A)
        p = cov @ A.T @ W @ y
        if sy is None:
            r = y - A @ p
            cov *= float(r @ r) / max(len(x) - len(p), 1)
        err = np.sqrt(np.diag(cov))
        xx = np.linspace(min(0, x.min()) if a.fit == "origin" else x.min(), x.max(), 200)
        yy = p[0] * xx + (p[1] if a.fit == "linear" else 0)
        lab = f"$y={p[0]:.4g}x" + (f"{p[1]:+.3g}$" if a.fit == "linear" else "$")
        ax.plot(xx, yy, "-", color="0.35", lw=1, label=lab)
        print("傾き   a = %.6g ± %.2g" % (p[0], err[0]))
        if a.fit == "linear":
            print("切片   b = %.6g ± %.2g" % (p[1], err[1]))

    if a.logx:
        ax.set_xscale("log")
    if a.logy:
        ax.set_yscale("log")
    ax.set_xlabel(label(a.xlabel, a.xunit))
    ax.set_ylabel(label(a.ylabel, a.yunit))
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(a.out, dpi=300)
    print("保存:", a.out)


if __name__ == "__main__":
    main()
