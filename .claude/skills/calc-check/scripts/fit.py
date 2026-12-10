#!/usr/bin/env python3
"""最小二乗フィット（重み付き対応）。

使い方:
  python3 fit.py data.csv [--model linear|origin|"a*exp(-b*x)"] [--p0 1,0.1]
    data.csv : 列 x, y（, sy 省略可）。先頭行が見出しでもよい
    --model  : linear  -> y = a x + b
               origin  -> y = a x
               それ以外 -> SymPy 式（変数 x, パラメータは a,b,c,... の英字1文字）
出力: パラメータ ± 標準誤差、カイ二乗/自由度、決定係数
"""
import sys
import argparse
import numpy as np
import sympy as sp
from scipy.optimize import curve_fit


def load(path):
    raw = np.genfromtxt(path, delimiter=",", dtype=float)
    raw = raw[~np.isnan(raw).any(axis=1)]
    x, y = raw[:, 0], raw[:, 1]
    sy = raw[:, 2] if raw.shape[1] > 2 else None
    return x, y, sy


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--model", default="linear")
    ap.add_argument("--p0", default=None)
    a = ap.parse_args()
    x, y, sy = load(a.csv)

    if a.model == "linear":
        expr_s = "a*x + b"
    elif a.model == "origin":
        expr_s = "a*x"
    else:
        expr_s = a.model
    expr = sp.sympify(expr_s)
    xs = sp.Symbol("x")
    params = sorted([s for s in expr.free_symbols if s != xs], key=str)
    f = sp.lambdify([xs] + params, expr, "numpy")
    p0 = [float(v) for v in a.p0.split(",")] if a.p0 else [1.0] * len(params)

    popt, pcov = curve_fit(lambda xx, *p: f(xx, *p), x, y, p0=p0,
                           sigma=sy, absolute_sigma=sy is not None)
    perr = np.sqrt(np.diag(pcov))
    resid = y - f(x, *popt)
    dof = max(len(x) - len(params), 1)
    ss_res = float(np.sum(resid ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))

    print(f"モデル: y = {expr}   (データ {len(x)} 点)")
    for p, v, e in zip(params, popt, perr):
        print(f"  {p} = {v:.6g} ± {e:.2g}")
    if sy is not None:
        chi2 = float(np.sum((resid / sy) ** 2))
        print(f"  chi^2/dof = {chi2:.3g}/{dof} = {chi2 / dof:.3g}")
    if ss_tot > 0:
        print(f"  R^2 = {1 - ss_res / ss_tot:.6f}")


if __name__ == "__main__":
    main()
