#!/usr/bin/env python3
"""誤差伝播の計算（独立な誤差を仮定した一次近似）。

使い方:
  python3 errprop.py "4*pi**2*L/T**2" L=0.500:0.001 T=1.419:0.005
    式          : SymPy で読める式
    名前=値:誤差 : 各変数の測定値と標準不確かさ
出力: 値、合成標準不確かさ、相対不確かさ、各変数の寄与（偏微分 df/dx と寄与 |df/dx|*u_x）
"""
import sys
import sympy as sp


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    expr = sp.sympify(argv[0])
    vals, uncs = {}, {}
    for a in argv[1:]:
        name, rest = a.split("=", 1)
        v, u = rest.split(":") if ":" in rest else (rest, "0")
        s = sp.Symbol(name)
        vals[s], uncs[s] = float(v), float(u)
    missing = expr.free_symbols - set(vals)
    if missing:
        print("値が与えられていない変数:", ", ".join(map(str, missing)))
        return 1
    f = float(expr.subs(vals).evalf())
    print(f"式      : {expr}")
    print(f"値      : {f:.6g}")
    total2 = 0.0
    rows = []
    for s in sorted(expr.free_symbols, key=str):
        d = sp.diff(expr, s)
        dv = float(d.subs(vals).evalf())
        c = abs(dv) * uncs[s]
        total2 += c * c
        rows.append((s, d, dv, c))
    u = total2 ** 0.5
    print(f"不確かさ: {u:.3g}")
    if f != 0:
        print(f"相対    : {abs(u / f) * 100:.3g} %")
    print("\n変数ごとの寄与:")
    for s, d, dv, c in rows:
        share = (c * c / total2 * 100) if total2 else 0
        print(f"  {s}: df/d{s} = {d} = {dv:.4g},  寄与 {c:.3g}  ({share:.1f} %)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
