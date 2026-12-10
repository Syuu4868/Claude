---
name: jikken-graph
description: 実験レポートや教材用のグラフを matplotlib で作る（日本語ラベル、誤差棒、近似直線、両対数・片対数、LaTeX に貼れる PDF 出力）。「グラフを書いて」「プロットして」「図を作って」と言われたとき、実験データを図にするときに使う。jikken スキルと組み合わせて使う。
---

# 実験グラフの作成

## 基本
スクリプトはこのスキルのフォルダの `scripts/plot.py`。下の例のパスはリポジトリに置いた場合のもので、claude.ai などほかの場所に入れたときは読み替える。
日本語フォントが無い環境（日本語が四角で表示される）では、`apt-get install -y fonts-ipaexfont` か `pip install japanize-matplotlib` で入れ、`rm -rf ~/.cache/matplotlib` してから描き直す。

```bash
python3 .claude/skills/jikken-graph/scripts/plot.py data.csv -o fig.pdf \
  --xlabel '電流 $I$' --xunit '\mathrm{A}' \
  --ylabel '電圧 $V$' --yunit '\mathrm{V}' --fit linear
```
- CSV は `x,y[,sy[,sx]]`。誤差の列があれば誤差棒を描く。
- `--fit linear`（$y=ax+b$）か `--fit origin`（$y=ax$）。傾き・切片と標準誤差を標準出力に出す。
- `--logx` `--logy` で対数軸。`--size 12,8.5`（cm）で大きさを指定する。
- 出力は LaTeX 用には `.pdf`、チャットで見せるときは `.png`。

## 体裁のルール
- 軸ラベルは「量の記号 / 単位」（例：電圧 $V$ / V）。単位は立体（`\mathrm{}`）。
- 測定値は黒丸と誤差棒、近似線は灰色の実線。色は白黒印刷でも区別できるものにする。
- 目盛りは内向き、四辺に付ける（スクリプトの既定）。
- 1 つの図に複数系列を載せるときは、スクリプトを元に Python を直接書き、マーカーの形（o, s, ^）で区別する。

## LaTeX への貼り込み（uplatex + dvipdfmx）
```latex
\usepackage[dvipdfmx]{graphicx}
...
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.75\linewidth]{fig.pdf}
  \caption{電流 $I$ と電圧 $V$ の関係}
  \label{fig:IV}
\end{figure}
```
作ったグラフは、渡す前に画像として開いて、ラベルの文字化けや重なりがないか目で確かめる。
