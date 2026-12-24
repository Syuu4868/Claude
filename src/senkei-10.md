線形代数学第二 第10回　基底の変換と表現行列
線形代数学第二（クラス1・10）　第10回　教科書 §23　（12/24（木）　遠隔）

# 第10回　基底の変換と表現行列

講義ノートには定義や定理が載っていないため、以下の数学の内容は標準的な形で書いたものです（教科書・動画とは未照合）。

## 1　表現行列の復習

以下、\(V\) を \(n\) 次元、\(W\) を \(m\) 次元のベクトル空間、\(f : V \to W\) を線形写像とします。ベクトルを横に並べたものに行列を右から掛ける書き方を使います。例えば \((\mathbf{v}_1, \mathbf{v}_2)\) に右から行列を掛けると、行列の各列を係数とする1次結合が並びます。

\[ (\mathbf{v}_1, \mathbf{v}_2)\begin{bmatrix} a & b \\ c & d \end{bmatrix} = (a\mathbf{v}_1 + c\mathbf{v}_2,\ b\mathbf{v}_1 + d\mathbf{v}_2) \]

定義（表現行列）

\(V\) の基底 \(\mathbf{v}_1, \dots, \mathbf{v}_n\) と \(W\) の基底 \(\mathbf{w}_1, \dots, \mathbf{w}_m\) に対し、

\[ (f(\mathbf{v}_1), \dots, f(\mathbf{v}_n)) = (\mathbf{w}_1, \dots, \mathbf{w}_m)\,A \]

を満たす \(m \times n\) 行列 \(A\) を、この基底に関する \(f\) の表現行列と呼ぶ。


\(A\) の第 \(j\) 列は、\(f(\mathbf{v}_j)\) を \(\mathbf{w}_1, \dots, \mathbf{w}_m\) で表したときの係数です。基底を替えれば係数も変わるので、表現行列も変わります。

## 2　基底の変換行列

定義（基底の変換行列）

\(V\) の2組の基底 \(\mathbf{v}_1, \dots, \mathbf{v}_n\)（旧）と \(\mathbf{v}'_1, \dots, \mathbf{v}'_n\)（新）に対し、

\[ (\mathbf{v}'_1, \dots, \mathbf{v}'_n) = (\mathbf{v}_1, \dots, \mathbf{v}_n)\,P \]

を満たす \(n\) 次正方行列 \(P\) を、旧い基底から新しい基底への変換行列と呼ぶ。


命題（変換行列は正則）

基底の変換行列 \(P\) は正則であり、新しい基底から旧い基底への変換行列は \(P^{-1}\) である。


### 証明

新しい基底から旧い基底への変換行列を \(P'\) とします。2つの関係を続けて使うと次のようになります。

\[ (\mathbf{v}_1, \dots, \mathbf{v}_n) = (\mathbf{v}'_1, \dots, \mathbf{v}'_n)\,P' = (\mathbf{v}_1, \dots, \mathbf{v}_n)\,PP' \]

\(\mathbf{v}_1, \dots, \mathbf{v}_n\) は1次独立なので係数を比べることができ、\(PP' = E\) です。\(P\) は正方行列なので正則で、\(P' = P^{-1}\) です。（証明終）

定理（座標の変換）

ベクトル \(\mathbf{u} \in V\) の旧い基底に関する座標を \(\mathbf{x}\)、新しい基底に関する座標を \(\mathbf{x}'\) とすると

\[ \mathbf{x} = P\mathbf{x}',\qquad \mathbf{x}' = P^{-1}\mathbf{x} \]

が成り立つ。


### 証明

\(\mathbf{u}\) を新しい基底で書き、変換行列の定義を代入します。

\[ \mathbf{u} = (\mathbf{v}'_1, \dots, \mathbf{v}'_n)\,\mathbf{x}' = (\mathbf{v}_1, \dots, \mathbf{v}_n)\,P\mathbf{x}' \]

一方、旧い基底で書くと次のとおりです。

\[ \mathbf{u} = (\mathbf{v}_1, \dots, \mathbf{v}_n)\,\mathbf{x} \]

座標はただ1通りなので \(\mathbf{x} = P\mathbf{x}'\) です。（証明終）

注意（向きが逆になる）

基底は「旧に \(P\) を掛けると新」ですが、座標は「新に \(P\) を掛けると旧」です。混乱したら、必ず次の式に戻って確かめます。

\[ (\mathbf{v}'_1, \dots, \mathbf{v}'_n) = (\mathbf{v}_1, \dots, \mathbf{v}_n)\,P \]


## 3　新しい表現行列と旧い表現行列の関係

定理（基底の変換と表現行列）

線形写像 \(f : V \to W\) の、旧い基底に関する表現行列を \(A\)、新しい基底に関する表現行列を \(B\) とする。\(V\) の基底の変換行列を \(P\)、\(W\) の基底の変換行列を \(Q\) とする。

\[ (\mathbf{v}'_1, \dots, \mathbf{v}'_n) = (\mathbf{v}_1, \dots, \mathbf{v}_n)\,P \]

\[ (\mathbf{w}'_1, \dots, \mathbf{w}'_m) = (\mathbf{w}_1, \dots, \mathbf{w}_m)\,Q \]

このとき

\[ B = Q^{-1}AP \]

が成り立つ。


### 証明

ステップ1　新しい基底の像を、旧い基底の像で表す

\(P\) の \((i, j)\) 成分を \(p_{ij}\) とすると、\(f\) の線形性から次が成り立ちます。

\[ f(\mathbf{v}'_j) = f\!\left( \sum_{i=1}^{n} p_{ij}\mathbf{v}_i \right) = \sum_{i=1}^{n} p_{ij} f(\mathbf{v}_i) \]

並べて書くと次のとおりです。

\[ (f(\mathbf{v}'_1), \dots, f(\mathbf{v}'_n)) = (f(\mathbf{v}_1), \dots, f(\mathbf{v}_n))\,P \]

ステップ2　\(A\) を使って旧い終域の基底で表す

\[ (f(\mathbf{v}_1), \dots, f(\mathbf{v}_n))\,P = (\mathbf{w}_1, \dots, \mathbf{w}_m)\,AP \]

ステップ3　新しい終域の基底に直す

\(Q\) は正則なので、旧い基底は新しい基底で次のように書けます。

\[ (\mathbf{w}_1, \dots, \mathbf{w}_m) = (\mathbf{w}'_1, \dots, \mathbf{w}'_m)\,Q^{-1} \]

これをステップ2の式に代入します。

\[ (f(\mathbf{v}'_1), \dots, f(\mathbf{v}'_n)) = (\mathbf{w}'_1, \dots, \mathbf{w}'_m)\,Q^{-1}AP \]

表現行列の定義と見比べると \(B = Q^{-1}AP\) です。（証明終）

系（線形変換の場合）

\(f : V \to V\) を線形変換とし、定義域と終域に同じ基底を使う。基底の変換行列を \(P\) とすると \(Q = P\) となるので

\[ B = P^{-1}AP \]

が成り立つ。


補足（次回とのつながり）

線形変換では、基底をうまく選んで \(P^{-1}AP\) を対角行列にできるかどうかが問題になります。これが §13 と、第11回の §24 で扱う「固有値と対角化」です。


手順（新しい表現行列の求め方）

- (1) 旧い基底に関する表現行列 \(A\) を求める。
- (2) 新しい基底を旧い基底で表し、係数を列に並べて \(P\) と \(Q\) を作る。
- (3) \(Q^{-1}\) を求める。
- (4) \(B = Q^{-1}AP\) を計算する。
- (5) \(f(\mathbf{v}'_j)\) を直接計算し、\(B\) の第 \(j\) 列を係数とする \(\mathbf{w}'_1, \dots, \mathbf{w}'_m\) の1次結合と一致するか確かめる。


例題（表現行列の計算）

線形写像 \(f : \mathbb{R}^3 \to \mathbb{R}^2\) を次で定める。

\[ f(\mathbf{x}) = A\mathbf{x},\qquad A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \end{bmatrix} \]

\(\mathbb{R}^3\) の基底 \(\mathbf{v}'_1, \mathbf{v}'_2, \mathbf{v}'_3\) と \(\mathbb{R}^2\) の基底 \(\mathbf{w}'_1, \mathbf{w}'_2\) を次のように取るとき、これらに関する \(f\) の表現行列 \(B\) を求めよ。

\[ \mathbf{v}'_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix},\quad \mathbf{v}'_2 = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix},\quad \mathbf{v}'_3 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} \]

\[ \mathbf{w}'_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\quad \mathbf{w}'_2 = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \]


### 解答

ステップ1　\(P\) と \(Q\) を作る

旧い基底は標準基底です。標準基底に関する \(f\) の表現行列は \(A\) そのもので、変換行列は新しい基底をそのまま列に並べたものになります。

\[ P = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{bmatrix},\qquad Q = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix} \]

ステップ2　\(Q^{-1}\) を求める

\(\det Q = 1 \cdot 2 - 1 \cdot 1 = 1\) なので、次のとおりです。

\[ Q^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} \]

ステップ3　\(AP\) を計算する

\[ AP = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 3 & 2 \\ 1 & 1 & 2 \end{bmatrix} \]

ステップ4　\(B = Q^{-1}AP\) を計算する

\[ B = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 3 & 2 \\ 1 & 1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 5 & 2 \\ 0 & -2 & 0 \end{bmatrix} \]

ステップ5　定義に戻って確かめる

\(B\) の第2列は \(5, -2\) なので、次の式が成り立つはずです。

\[ f(\mathbf{v}'_2) = 5\mathbf{w}'_1 - 2\mathbf{w}'_2 \]

右辺を計算します。

\[ 5\begin{bmatrix} 1 \\ 1 \end{bmatrix} - 2\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 1 \end{bmatrix} \]

これは \(AP\) の第2列、つまり \(f(\mathbf{v}'_2)\) と一致します。

答え

\[ B = \begin{bmatrix} 1 & 5 & 2 \\ 0 & -2 & 0 \end{bmatrix} \]

## 4　連絡

課題：提出課題を 2027年1月8日 正午（WebClass サーバ時刻）までに WebClass で提出する。

課題：第11回講義（1/7）までに、教科書 §13「行列の固有値と対角化」を学習・復習する（第7回講義ノート【4】¶3 の指示）。
