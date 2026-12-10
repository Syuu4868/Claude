#!/bin/bash
# クラウドセッション開始時に uplatex 環境と計算・グラフ用 Python ライブラリを入れる
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

export DEBIAN_FRONTEND=noninteractive

# 日本語 TeX Live（uplatex, dvipdfmx）と日本語フォント
if ! command -v uplatex >/dev/null 2>&1 || ! fc-list | grep -qi ipaex; then
  apt-get update -qq
  apt-get install -y -qq --no-install-recommends \
    texlive-lang-japanese texlive-latex-recommended texlive-latex-extra \
    texlive-fonts-recommended texlive-science fonts-ipaexfont >/dev/null
fi

# 計算検証・グラフ作成用
python3 -c "import numpy, scipy, sympy, matplotlib" 2>/dev/null || \
  pip install -q --root-user-action=ignore numpy scipy sympy matplotlib

# matplotlib のフォントキャッシュを作り直す（IPAex を認識させる）
rm -rf ~/.cache/matplotlib
