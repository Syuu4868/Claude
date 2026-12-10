---
name: calc-check
description: 数式計算・誤差伝播・最小二乗フィットを Python（SymPy/SciPy）で検算する。実験レポートの数値計算、物理・化学・数学の問題の答え、微分積分や方程式の解、教材（臨海など）の解答を出すときは、暗算や推論だけで済ませずこのスキルで確かめる。
---

# 計算の検算

答えを示す前に、計算は必ずコードで確かめる。推論だけで出した数値はそのまま出さない。

## 使い分け

| やること | 方法 |
|---|---|
| 誤差伝播（間接測定の不確かさ） | `scripts/errprop.py` |
| 直線・任意関数へのフィット | `scripts/fit.py` |
| 微分・積分・方程式・極限・級数 | SymPy をその場で書く（下の例） |

スクリプトはこのスキルのフォルダの `scripts/` にある。下の例のパスはリポジトリに置いた場合のもので、claude.ai などほかの場所に入れたときは、このスキルのフォルダの `scripts/` に読み替える。
numpy・scipy・sympy が無ければ `pip install numpy scipy sympy` で入れる。

### 誤差伝播
```bash
python3 .claude/skills/calc-check/scripts/errprop.py "4*pi**2*L/T**2" L=0.500:0.001 T=1.419:0.005
```
値、合成標準不確かさ、相対不確かさ、変数ごとの偏微分と寄与の割合を出す。
寄与の割合は「どの測定を改善すべきか」の考察にそのまま使える。

### フィット
```bash
python3 .claude/skills/calc-check/scripts/fit.py data.csv --model linear
python3 .claude/skills/calc-check/scripts/fit.py data.csv --model "a*exp(-b*x)" --p0 1,0.1
```
CSV は `x,y[,sy]`。`sy` があれば重み付きで、chi^2/dof も出す。

### 記号計算の例
```python
import sympy as sp
x = sp.symbols('x')
f = sp.Function('f')
print(sp.diff(sp.sin(x)**2, x))
print(sp.integrate(sp.exp(-x**2), (x, -sp.oo, sp.oo)))
print(sp.solve(x**2 - 3*x + 2, x))
print(sp.dsolve(f(x).diff(x, 2) + f(x), f(x)))
```

## 書き方のルール

- 微分はラグランジュ記法 $f'(x)$ とライプニッツ記法 $\dfrac{dy}{dx}$ のうち、分かりやすいほうで書く。
- 関数は関数記法 $f(x)$ で書く。
- 多変数の積分は、積分範囲・順序・座標系を計算前にユーザーに確認する。
- 有効数字：不確かさは 1〜2 桁に丸め、値の末尾の桁を不確かさの桁にそろえる（例 $9.80 \pm 0.07\ \mathrm{m/s^2}$）。
- 検算結果と手計算の答えが食い違ったら、どちらが誤りか原因を特定してから答える。
