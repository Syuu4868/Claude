# このリポジトリでの約束

## 応答
- 敬語で書き、絵文字は使わない。
- PDF・Word・PowerPoint を作ってと言われない限り、資料は作らずチャットで答える。
- 資料を作るときは、まず中身の最終確認をとり、了承を得てから作り始める。
- PDF や Word を作るときは、最初に用紙サイズを聞き、作るときの余白も伝える。
- 現状ではできないことでも、スキルやプラグインなどで可能になる、または性能が上がるなら、その方法を分かりやすく説明する。

## 数式
- 微分はラグランジュ記法とライプニッツ記法のうち、分かりやすいほうで書く。
- 関数は基本的に関数記法で書く。
- 多変数の積分は、計算の前に積分範囲・順序・座標系を確認する。
- 数値や式の答えは `calc-check` スキル（.claude/skills/calc-check）で検算してから示す。

## LaTeX
- すべて uplatex で書く：`\documentclass[uplatex,...]{jsarticle}`
- コンパイルは `uplatex → dvipdfmx`（2 回目の uplatex で参照を解決する）。
- グラフは `jikken-graph` スキル（.claude/skills/jikken-graph）で PDF として作り、`\usepackage[dvipdfmx]{graphicx}` で貼る。

## 環境
- クラウドセッションの開始時に `.claude/hooks/session-start.sh` が TeX Live（日本語）、IPAex フォント、numpy・scipy・sympy・matplotlib を入れる。初回は 1〜2 分かかる。

## 既存のツール
- `tools/check_tracks.py`、`tools/make_video.py`：Suno の曲の選別と BGM 動画の作成。
