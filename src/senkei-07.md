線形代数学第二 第7回　和空間の次元と直和
線形代数学第二（クラス1・10）　第7回　教科書 §V.19　（11/26（木）　遠隔）

# 第7回　和空間の次元と直和

第7回は、第5回で講義できなかった「和空間の次元」と「直和」（§19）、「生成系を \(N(?)\) の形に直す問題」（3節）の解説、数学演習第二 中間統一試験の過去問研究の回です。配布された講義ノートには定義や定理が載っていないため、以下の数学の内容は標準的な形で書いたものです（教科書・動画とは未照合）。

## 1　和空間とその次元

定義（和空間と共通部分）

\(W_1, W_2\) をベクトル空間 \(V\) の部分空間とする。次の集合を \(W_1\) と \(W_2\) の和空間と呼ぶ。

\[ W_1 + W_2 = \{\, \mathbf{x}_1 + \mathbf{x}_2 \mid \mathbf{x}_1 \in W_1,\ \mathbf{x}_2 \in W_2 \,\} \]

\(W_1 + W_2\) と \(W_1 \cap W_2\) は、どちらも \(V\) の部分空間である。


注意（和集合とは違う）

\(W_1 + W_2\) は和集合 \(W_1 \cup W_2\) ではありません。例えば \(\mathbb{R}^2\) の \(x\) 軸と \(y\) 軸の和集合は十字の形で部分空間になりませんが、和空間は \(\mathbb{R}^2\) 全体です。


命題（和空間の生成系）

\[ \langle \mathbf{a}_1, \dots, \mathbf{a}_r \rangle + \langle \mathbf{b}_1, \dots, \mathbf{b}_s \rangle = \langle \mathbf{a}_1, \dots, \mathbf{a}_r, \mathbf{b}_1, \dots, \mathbf{b}_s \rangle \]


したがって和空間の次元は、生成するベクトルを全部並べた行列の階数として計算できます。

定理（和空間の次元）

\(W_1, W_2\) が有限次元のとき

\[ \dim(W_1 + W_2) = \dim W_1 + \dim W_2 - \dim(W_1 \cap W_2) \]

が成り立つ。


### 証明

ステップ1　共通部分の基底を延長する

\(W_1 \cap W_2\) の基底を \(\mathbf{c}_1, \dots, \mathbf{c}_k\) とします。これにベクトルを付け足して、\(W_1\) の基底と \(W_2\) の基底をそれぞれ作ります。

\[ W_1 : \ \mathbf{c}_1, \dots, \mathbf{c}_k, \mathbf{a}_1, \dots, \mathbf{a}_p \]

\[ W_2 : \ \mathbf{c}_1, \dots, \mathbf{c}_k, \mathbf{b}_1, \dots, \mathbf{b}_q \]

ステップ2　全部合わせると和空間を生成する

上の命題より、次の \(k + p + q\) 個のベクトルが \(W_1 + W_2\) を生成します。

\[ \mathbf{c}_1, \dots, \mathbf{c}_k,\ \mathbf{a}_1, \dots, \mathbf{a}_p,\ \mathbf{b}_1, \dots, \mathbf{b}_q \]

ステップ3　1次独立であることを示す

次の1次関係があるとします。

\[ \sum_{i=1}^{k} \gamma_i \mathbf{c}_i + \sum_{i=1}^{p} \alpha_i \mathbf{a}_i + \sum_{i=1}^{q} \beta_i \mathbf{b}_i = \mathbf{0} \]

\(\mathbf{b}_i\) の項だけを移項します。

\[ \sum_{i=1}^{q} \beta_i \mathbf{b}_i = -\sum_{i=1}^{k} \gamma_i \mathbf{c}_i - \sum_{i=1}^{p} \alpha_i \mathbf{a}_i \]

左辺は \(W_2\) に、右辺は \(W_1\) に入るので、このベクトルは \(W_1 \cap W_2\) に入り、\(\mathbf{c}_1, \dots, \mathbf{c}_k\) の1次結合で書けます。

\[ \sum_{i=1}^{q} \beta_i \mathbf{b}_i = \sum_{i=1}^{k} \delta_i \mathbf{c}_i \]

\(\mathbf{c}_i\) と \(\mathbf{b}_i\) を合わせたものは \(W_2\) の基底で1次独立なので、\(\beta_i\) はすべて \(0\) です。すると最初の関係式は \(W_1\) の基底の1次関係になり、\(\gamma_i\) と \(\alpha_i\) もすべて \(0\) です。

ステップ4　個数を数える

\[ \dim(W_1 + W_2) = k + p + q = (k + p) + (k + q) - k \]

右辺は \(\dim W_1 + \dim W_2 - \dim(W_1 \cap W_2)\) です。（証明終）

例題（和空間と共通部分の次元）

\(\mathbb{R}^4\) の次の部分空間を考える。

\[ W_1 = \langle \mathbf{a}_1, \mathbf{a}_2 \rangle,\qquad W_2 = \langle \mathbf{b}_1, \mathbf{b}_2 \rangle \]

ただし、各ベクトルは次のとおりとする。

\[ \mathbf{a}_1 = \begin{bmatrix} 1 \\ 0 \\ 1 \\ 0 \end{bmatrix},\quad \mathbf{a}_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \\ 1 \end{bmatrix},\quad \mathbf{b}_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix},\quad \mathbf{b}_2 = \begin{bmatrix} 0 \\ 0 \\ 1 \\ 1 \end{bmatrix} \]

\(W_1 + W_2\) と \(W_1 \cap W_2\) の次元を求めよ。また \(W_1 \cap W_2\) の基底を1組求めよ。


### 解答

ステップ1　和空間の次元を階数で求める

4本のベクトルを並べて行基本変形します。

\[ \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 1 \end{bmatrix} \to \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 \end{bmatrix} \to \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix} \]

階数は \(3\) なので \(\dim(W_1 + W_2) = 3\) です。

ステップ2　共通部分の次元を公式で求める

\(\mathbf{a}_1, \mathbf{a}_2\) も \(\mathbf{b}_1, \mathbf{b}_2\) も1次独立なので、\(W_1, W_2\) はどちらも2次元です。

\[ \dim(W_1 \cap W_2) = 2 + 2 - 3 = 1 \]

ステップ3　共通部分の基底を求める

ステップ1の第3列から \(\mathbf{b}_1 = \mathbf{a}_1 + \mathbf{a}_2\) と分かります。よって \(\mathbf{b}_1\) は \(W_1\) と \(W_2\) の両方に入ります。共通部分は1次元なので、\(\mathbf{b}_1\) だけで基底になります。

答え

\[ \dim(W_1 + W_2) = 3,\qquad \dim(W_1 \cap W_2) = 1 \]

\[ W_1 \cap W_2 \text{ の基底}:\ \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix} \]

## 2　直和

定義（直和）

\(W_1 \cap W_2 = \{\mathbf{0}\}\) のとき、和空間 \(W_1 + W_2\) は \(W_1\) と \(W_2\) の直和であるといい、\(W_1 \oplus W_2\) と書く。


定理（直和の言い換え）

有限次元の部分空間 \(W_1, W_2\) について、次の3つは同値である。

- (1) \(W_1 \cap W_2 = \{\mathbf{0}\}\)
- (2) \(W_1 + W_2\) の各ベクトルは、\(\mathbf{x}_1 + \mathbf{x}_2\)（\(\mathbf{x}_1 \in W_1,\ \mathbf{x}_2 \in W_2\)）の形にただ1通りに書ける
- (3) \(\dim(W_1 + W_2) = \dim W_1 + \dim W_2\)


### 証明

ステップ1　(1) と (3) が同値であること

和空間の次元の定理より、(3) は \(\dim(W_1 \cap W_2) = 0\) と同じことです。これは (1) を意味します。

ステップ2　(1) ならば (2) であること

2通りに書けたとします。

\[ \mathbf{x}_1 + \mathbf{x}_2 = \mathbf{y}_1 + \mathbf{y}_2 \qquad (\mathbf{x}_1, \mathbf{y}_1 \in W_1,\ \mathbf{x}_2, \mathbf{y}_2 \in W_2) \]

移項すると次のようになります。

\[ \mathbf{x}_1 - \mathbf{y}_1 = \mathbf{y}_2 - \mathbf{x}_2 \]

左辺は \(W_1\)、右辺は \(W_2\) に入るので、両辺とも \(W_1 \cap W_2 = \{\mathbf{0}\}\) に入ります。よって \(\mathbf{x}_1 = \mathbf{y}_1\)、\(\mathbf{x}_2 = \mathbf{y}_2\) です。

ステップ3　(2) ならば (1) であること

\(\mathbf{z} \in W_1 \cap W_2\) とします。\(\mathbf{0}\) は次の2通りに書けます。

\[ \mathbf{0} = \mathbf{0} + \mathbf{0} = \mathbf{z} + (-\mathbf{z}) \]

書き方はただ1通りなので \(\mathbf{z} = \mathbf{0}\) です。（証明終）

例（直和になる場合とならない場合）

\(\mathbb{R}^2\) は次の2つの直線の直和である。

\[ \mathbb{R}^2 = \left\langle \begin{bmatrix} 1 \\ 0 \end{bmatrix} \right\rangle \oplus \left\langle \begin{bmatrix} 1 \\ 1 \end{bmatrix} \right\rangle \]

実際、どのベクトルも次の形にただ1通りに分かれる。

\[ \begin{bmatrix} x \\ y \end{bmatrix} = (x - y)\begin{bmatrix} 1 \\ 0 \end{bmatrix} + y\begin{bmatrix} 1 \\ 1 \end{bmatrix} \]

一方、1節の例題の \(W_1 + W_2\) は、共通部分が1次元なので直和ではない。


## 3　生成系で表された空間を N(A) の形に直す

講義ノートの見出しでは、次の形の問題と呼ばれています。

\[ \langle \mathbf{a}_1, \mathbf{a}_2, \cdots \rangle = N(?) \]

ベクトルで生成された空間が与えられたとき、それを解空間に持つ行列を求める問題と読んで書いています（未確認）。

手順（? に入る行列の求め方）

- (1) \(\mathbf{x}\) が \(\mathbf{a}_1, \dots, \mathbf{a}_r\) の生成する空間に入ることを、\(\mathbf{a}_1, \dots, \mathbf{a}_r\) を列に並べた行列を係数行列、\(\mathbf{x}\) を右辺とする連立1次方程式が解を持つことと言い換える。
- (2) その拡大係数行列を、\(\mathbf{x}\) の成分を文字のまま行基本変形する。
- (3) 左側がすべて \(0\) になった行の右端を \(= 0\) と置く。これが解を持つ条件である。
- (4) その条件の係数を並べた行列が、求める行列である。


例題（生成系から行列を求める）

次の2つのベクトル \(\mathbf{a}_1, \mathbf{a}_2\) が生成する空間が \(N(A)\) と一致するような行列 \(A\) を1つ求めよ。

\[ \mathbf{a}_1 = \begin{bmatrix} 1 \\ 2 \\ 1 \\ 3 \end{bmatrix},\qquad \mathbf{a}_2 = \begin{bmatrix} 2 \\ 5 \\ 1 \\ 4 \end{bmatrix} \]


### 解答

ステップ1　拡大係数行列を作り、第1列を掃き出す

\[ \left[\begin{array}{cc|c} 1 & 2 & x_1 \\ 2 & 5 & x_2 \\ 1 & 1 & x_3 \\ 3 & 4 & x_4 \end{array}\right] \to \left[\begin{array}{cc|c} 1 & 2 & x_1 \\ 0 & 1 & -2x_1 + x_2 \\ 0 & -1 & -x_1 + x_3 \\ 0 & -2 & -3x_1 + x_4 \end{array}\right] \]

ステップ2　第2列を掃き出す

第3行に第2行を、第4行に第2行の2倍を足します。

\[ \to \left[\begin{array}{cc|c} 1 & 2 & x_1 \\ 0 & 1 & -2x_1 + x_2 \\ 0 & 0 & -3x_1 + x_2 + x_3 \\ 0 & 0 & -7x_1 + 2x_2 + x_4 \end{array}\right] \]

ステップ3　解を持つ条件を行列で書く

解を持つ条件は次の2式です。

\[ \begin{aligned} -3x_1 + x_2 + x_3 &= 0 \\ -7x_1 + 2x_2 + x_4 &= 0 \end{aligned} \]

答え

\[ A = \begin{bmatrix} -3 & 1 & 1 & 0 \\ -7 & 2 & 0 & 1 \end{bmatrix} \]

注意（答えは1つに決まらない）

\(A\) に行基本変形をしても解空間は変わらないので、正しい答えはいくつもあります。確かめるときは、\(A\mathbf{a}_1 = \mathbf{0}\)、\(A\mathbf{a}_2 = \mathbf{0}\) と、次元の一致 \(4 - \operatorname{rank} A = 2\) を見ます。


## 4　過去問研究と追加資料

課題：演習として「数学演習第二 中間統一試験（線形代数学の範囲）」の過去問研究に取り組む。

- 2025年度　http://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2025/2025-s-exam1-p.pdf
- 2024年度　http://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam1-p.pdf
- 2023年度　http://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam1-p.pdf
- 2022年度　http://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam1-p.pdf
- 2021年度　http://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2021/2021-s-exam1-p.pdf
- 2020年度　http://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2020/2020-s-exam1-p.pdf

公式の「解答」「解説」とは別に、当クラス独自の解説動画があります。

課題：第11回講義（1/7）までに、教科書 §13「行列の固有値と対角化」を学習・復習する。第11回で扱う §24 の前提になります。「講義ノート」と「まとめ資料」が提供されています。

注意（配布資料の扱い）

教科書第V・VI章の「問」と「演習問題」について、担当教員が独自に作成した解答が提供されています。他の講義資料と同様、他者への提供は一切禁止とされています。
