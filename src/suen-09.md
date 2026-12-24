数学演習第二 第9回 線形写像，核と像
数学演習第二　演習第9回　線形：線形写像，核と像　（2026年12月23日）　出典：演習第9回プリント

# 第9回　線形写像，核と像

\(V, W\) を（\(\mathbb{R}\) 上の）有限次元ベクトル空間とする. また, \(\boldsymbol{0}_V, \boldsymbol{0}_W\) をそれぞれ \(V, W\) の零ベクトルとする.

## 要点 1：線形写像の定義と決定（線形教科書 p. 142,145）

### 線形写像の定義

定義（線形写像の定義）

写像 \(f : V \to W\) が線形写像であるとは

\[ \text{(i)}\quad f(\boldsymbol{x} + \boldsymbol{x}') = f(\boldsymbol{x}) + f(\boldsymbol{x}') \quad (\boldsymbol{x}, \boldsymbol{x}' \in V) \]

\[ \text{(ii)}\quad f(k\boldsymbol{x}) = k f(\boldsymbol{x}) \quad (\boldsymbol{x} \in V,\ k \in \mathbb{R}) \]

の 2 条件 (線形性) を満たすことをいう. 特に \(V = W\) のとき \(f\) を \(V\) の線形変換とよぶことがある.


解説（零ベクトルの行き先）

(ii) で \(k = 0\) とすると \(f(\boldsymbol{0}_V) = \boldsymbol{0}_W\) が得られます。したがって、\(f(\boldsymbol{0}_V) \neq \boldsymbol{0}_W\) である写像は線形写像ではありません。逆は成り立たず、\(f(\boldsymbol{0}_V) = \boldsymbol{0}_W\) であっても線形写像とは限りません（問題 1 (2) がその例です）。


### 線形写像の決定

定理（線形写像の決定）

\(V\) の基底 \(\mathcal{A} = (\boldsymbol{a}_1, \ldots, \boldsymbol{a}_n)\) と \(\boldsymbol{b}_1, \ldots, \boldsymbol{b}_n \in W\) を与えると，

\[ f(\boldsymbol{a}_1) = \boldsymbol{b}_1,\ \ldots,\ f(\boldsymbol{a}_n) = \boldsymbol{b}_n \]

を満たす線形写像 \(f : V \to W\) がただ１つ存在する. \(\boldsymbol{v} \in V\) を

\[ \boldsymbol{v} = c_1\boldsymbol{a}_1 + \cdots + c_n\boldsymbol{a}_n \]

と表すと，\(f\) の線形性から，

\[ \begin{aligned} f(\boldsymbol{v}) &= f(c_1\boldsymbol{a}_1 + \cdots + c_n\boldsymbol{a}_n) \\ &= c_1 f(\boldsymbol{a}_1) + \cdots + c_n f(\boldsymbol{a}_n) \\ &= c_1\boldsymbol{b}_1 + \cdots + c_n\boldsymbol{b}_n \quad \cdots\cdots (*) \end{aligned} \]

となる．


解説（この定理の使い方）

基底の行き先だけが分かっていれば、すべてのベクトルの行き先が決まる、という定理です。\(f(\boldsymbol{v})\) を求めるには、まず \(\boldsymbol{v}\) を基底で表して係数 \(c_1, \ldots, c_n\) を求め、次に \((*)\) に代入します。


### 列ベクトル空間の間の線形写像

定理（列ベクトル空間の間の線形写像）

\(m \times n\) 行列 \(A\) に対して, 写像 \(f_A : \mathbb{R}^n \to \mathbb{R}^m\) を \(f_A(\boldsymbol{x}) = A\boldsymbol{x}\) で定義すれば,

\[ f_A(\boldsymbol{x} + \boldsymbol{x}') = A(\boldsymbol{x} + \boldsymbol{x}') = A\boldsymbol{x} + A\boldsymbol{x}' = f_A(\boldsymbol{x}) + f_A(\boldsymbol{x}') \]

\[ f_A(k\boldsymbol{x}) = A(k\boldsymbol{x}) = kA\boldsymbol{x} = k f_A(\boldsymbol{x}) \]

により，\(f_A\) は線形写像である (\(f_A\) を行列 \(A\) の定める線形写像とよぶ). 逆に, \(f : \mathbb{R}^n \to \mathbb{R}^m\) が線形写像のとき, \((*)\) を

\[ \boldsymbol{x} = x_1\boldsymbol{e}_1 + \cdots + x_n\boldsymbol{e}_n \]

に適用すれば，

\[ f(\boldsymbol{x}) = x_1 f(\boldsymbol{e}_1) + \cdots + x_n f(\boldsymbol{e}_n) = [f(\boldsymbol{e}_1), \ldots, f(\boldsymbol{e}_n)]\,\boldsymbol{x} \]

となるので，

\[ A = [f(\boldsymbol{e}_1)\ \cdots\ f(\boldsymbol{e}_n)] \quad (\boldsymbol{e}_1, \ldots, \boldsymbol{e}_n \text{ は } \mathbb{R}^n \text{ の基本ベクトル (標準基底)}) \]

と定義することで, \(f(\boldsymbol{x}) = f_A(\boldsymbol{x})\) が成り立つ (\(f\) は行列 \(A\) の定める線形写像 \(f_A\) と一致する). 従って, 列ベクトル空間の間の線形写像はすべて「行列の掛け算」として表示できる.


### 例 1

例 1

\[ f\!\left(\begin{bmatrix} 1 \\ 1 \end{bmatrix}\right) = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix},\quad f\!\left(\begin{bmatrix} 1 \\ 2 \end{bmatrix}\right) = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \]

を満たす線形写像 \(f : \mathbb{R}^2 \to \mathbb{R}^3\) を求める.


### 解答（方法 1：基底に関する座標を求める）

ステップ1　\(\boldsymbol{x}\) を基底で表す

\(\mathbb{R}^2\) の基底として次をとります。

\[ \boldsymbol{a}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix},\quad \boldsymbol{a}_2 = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \]

次の式を満たす \(c_1, c_2\) を、拡大係数行列の行基本変形で求めます。

\[ \boldsymbol{x} = c_1\boldsymbol{a}_1 + c_2\boldsymbol{a}_2 \]

\[ \left[\begin{array}{cc|c} 1 & 1 & x_1 \\ 1 & 2 & x_2 \end{array}\right] \]

第2行から第1行を引きます（②−①）。

\[ \left[\begin{array}{cc|c} 1 & 1 & x_1 \\ 0 & 1 & x_2 - x_1 \end{array}\right] \]

第1行から第2行を引きます（①−②）。右端は \(x_1 - (x_2 - x_1) = 2x_1 - x_2\) です。

\[ \left[\begin{array}{cc|c} 1 & 0 & 2x_1 - x_2 \\ 0 & 1 & x_2 - x_1 \end{array}\right] \]

したがって次のように表されます。

\[ \boldsymbol{x} = (2x_1 - x_2)\boldsymbol{a}_1 + (-x_1 + x_2)\boldsymbol{a}_2 \]

ステップ2　\((*)\) に代入する

\[ \begin{aligned} f(\boldsymbol{x}) &= (2x_1 - x_2) f(\boldsymbol{a}_1) + (-x_1 + x_2) f(\boldsymbol{a}_2) \\ &= (2x_1 - x_2)\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} + (-x_1 + x_2)\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \end{aligned} \]

成分ごとに計算します。

\[ \begin{aligned} \text{第1成分：}&\ (2x_1 - x_2) + (-x_1 + x_2) = x_1 \\ \text{第2成分：}&\ (2x_1 - x_2) + 2(-x_1 + x_2) = x_2 \\ \text{第3成分：}&\ (2x_1 - x_2) + 3(-x_1 + x_2) = -x_1 + 2x_2 \end{aligned} \]

答え

\[ f(\boldsymbol{x}) = \begin{bmatrix} x_1 \\ x_2 \\ -x_1 + 2x_2 \end{bmatrix} \]

### 解答（方法 2：行列 A を求める）

ステップ1　条件を1つの行列の式にまとめる

\(f\) は \(3 \times 2\) 行列 \(A\) の左からの掛け算として \(f = f_A\) と表されます。2つの条件を横に並べると、次の1つの式になります。

\[ A\begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix} \]

ステップ2　逆行列を右から掛ける

\(1 \cdot 2 - 1 \cdot 1 = 1\) なので、逆行列は次のとおりです。

\[ \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}^{-1} = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} \]

答え

\[ A = \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ -1 & 2 \end{bmatrix} \]


(方法 1) で \((x_1, x_2) = (1, 0), (0, 1)\) とすると

\[ f(\boldsymbol{e}_1) = \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix},\quad f(\boldsymbol{e}_2) = \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix} \]

が得られ，これが (方法 2) で得られた \(A\) の 1 列，2 列に一致しているため，確かに \(A = [f(\boldsymbol{e}_1), f(\boldsymbol{e}_2)]\) となることを確認できる．

## 要点 2：線形写像の核と像（線形教科書 pp. 139–142, 147–154）

### 核と像

定義（核と像）

線形写像 \(f : V \to W\) に対し，

(1) \(f\) の核（\(V\) の部分空間）を次で定める.

\[ \operatorname{Ker} f := \{\, \boldsymbol{x} \in V \mid f(\boldsymbol{x}) = \boldsymbol{0}_W \,\} \]

(2) \(f\) の像（\(W\) の部分空間）を次で定める.

\[ \operatorname{Im} f := f(V) = \{\, f(\boldsymbol{x}) \mid \boldsymbol{x} \in V \,\} \]

次のようにも表せる．

\[ \operatorname{Im} f = \{\, \boldsymbol{w} \in W \mid f(\boldsymbol{v}) = \boldsymbol{w} \text{ となる } \boldsymbol{v} \in V \text{ が存在する．} \} \]


定理（線形写像に対する次元公式）

\[ \dim V = \dim \operatorname{Ker} f + \dim \operatorname{Im} f \]


### 行列の定める線形写像の核と像

定理（行列の定める線形写像の核と像）

特に，\(m \times n\) 行列 \(A = [\boldsymbol{a}_1, \cdots, \boldsymbol{a}_n]\) の定める線形写像 \(f_A : \mathbb{R}^n \to \mathbb{R}^m\) に対して,

(1) 核は \(A\) の零空間である.

\[ \operatorname{Ker} f_A = \{\, \boldsymbol{x} \in \mathbb{R}^n \mid A\boldsymbol{x} = \boldsymbol{0} \,\} = N(A) \subset \mathbb{R}^n \]

(2) 像は \(A\) の列空間である.

\[ \operatorname{Im} f_A = \langle f_A(\boldsymbol{e}_1), \ldots, f_A(\boldsymbol{e}_n) \rangle = \langle \boldsymbol{a}_1, \ldots, \boldsymbol{a}_n \rangle = C(A) \subset \mathbb{R}^m \]

次のようにも表せる．

\[ \operatorname{Im} f_A = \{\, \boldsymbol{b} \in \mathbb{R}^m \mid A\boldsymbol{x} = \boldsymbol{b} \text{ が解 } \boldsymbol{x} \in \mathbb{R}^n \text{ を持つ．} \} \]

従って，次が成り立つ.

\[ \dim \operatorname{Ker} f_A = n - \operatorname{rank} A \]

\[ \dim \operatorname{Im} f_A = \operatorname{rank} A \]

\[ \dim \operatorname{Ker} f_A + \dim \operatorname{Im} f_A = n \]


手順（核と像の基底の求め方）

(1) \(A\) を行基本変形で簡約階段行列にし、主成分のある列を確かめる。主成分の個数が \(\operatorname{rank} A\) である。

(2) 核：主成分のない列の変数を \(s, t, \ldots\) とおいて \(A\boldsymbol{x} = \boldsymbol{0}\) を解く。\(s, t, \ldots\) に掛かるベクトルが \(\operatorname{Ker} f_A\) の基底になる。

(3) 像：主成分のある列と同じ番号の、もとの行列 \(A\) の列をとる。それが \(\operatorname{Im} f_A\) の基底になる。


注意（像の基底はもとの行列からとる）

行基本変形をすると列空間は一般に変わります。変わらないのは列どうしの1次関係です。そのため、像の基底には簡約階段行列の列ではなく、もとの \(A\) の列を使います。


### 全射・単射との関係

定義（単射・全射・全単射）

集合 \(X\) から \(Y\) への写像 \(\varphi : X \to Y\) に対して,

(1) \(\varphi\) が単射であるとは, 任意の \(x, x' \in X\) に対して \(x \neq x' \Rightarrow \varphi(x) \neq \varphi(x')\) が成り立つこと.

(2) \(\varphi\) が全射であるとは, 任意の \(y \in Y\) に対して \(\varphi(x) = y\) となる \(x \in X\) が存在すること.

(3) \(\varphi\) が全射かつ単射であるとき全単射であるという.


定理（線形写像の単射・全射の判定）

線形写像 \(f : V \to W\) に対し，次が成り立つ．

(1) 単射の判定

\[ f \text{ が単射} \iff \operatorname{Ker} f = \{\boldsymbol{0}_V\} \iff \dim \operatorname{Ker} f = 0 \]

(2) 全射の判定

\[ f \text{ が全射} \iff \operatorname{Im} f = W \iff \dim \operatorname{Im} f = \dim W \]


定理（行列の階数による判定）

特に，\(m \times n\) 行列 \(A\) の定める線形写像 \(f_A : \mathbb{R}^n \to \mathbb{R}^m\) に対して，

(1) \(f_A\) が単射 \(\iff \operatorname{rank} A = n\).

(2) \(f_A\) が全射 \(\iff \operatorname{rank} A = m\).

(3) \(A\) が正方行列 (\(m = n\)) のとき, \(f_A\) が単射 \(\iff\) \(f_A\) が全射 \(\iff\) \(A\) が正則.


## 発展：多項式のなすベクトル空間

変数 \(x\) の \(n\) 次以下の実係数多項式全体は，多項式の和と実数倍に関してベクトル空間をなす．これを

\[ \mathbb{R}[x]_n = \{\, a_0 + a_1x + a_2x^2 + \cdots + a_nx^n \mid a_0, a_1, \ldots, a_n \in \mathbb{R} \,\} \]

とかく．（特に零ベクトルは全ての係数 \(a_0, a_1, \ldots, a_n\) が \(0\) である零多項式である．）微分や積分は線形写像の典型的な例である．

例（微分）

写像 \(D : \mathbb{R}[x]_n \to \mathbb{R}[x]_{n-1}\) \((n \geqq 1)\) を \(p(x) \mapsto p'(x)\) によって定めれば, \(D\) は線形写像である. 実際,

\[ \{p(x) + q(x)\}' = p'(x) + q'(x),\quad \{k\,p(x)\}' = k\,p'(x). \]


例（積分）

写像 \(I : \mathbb{R}[x]_n \to \mathbb{R}[x]_{n+1}\) を \(p(x) \mapsto \displaystyle\int_0^x p(t)\,dt\) によって定めれば, \(I\) は線形写像である. 実際,

\[ \int_0^x \{p(t) + q(t)\}\,dt = \int_0^x p(t)\,dt + \int_0^x q(t)\,dt \]

\[ \int_0^x k\,p(t)\,dt = k\int_0^x p(t)\,dt. \]


## 演習問題

【演習中に扱う予定の問題】： 1 (1), 2 (i)(ii)(iii), 3 (2), 4 (3)

### 問題 1

例題 1

次で定義される写像 \(f : \mathbb{R}^3 \to \mathbb{R}^2\) が線形写像ではないことを具体的な反例を挙げて示せ．

\[ (1)\ f\!\left(\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}\right) = \begin{bmatrix} x_1 + x_2 + x_3 + 1 \\ x_1 + x_2 + x_3 + 1 \end{bmatrix} \]

\[ (2)\ f\!\left(\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}\right) = \begin{bmatrix} x_1^2 - x_2^2 \\ x_2x_3 \end{bmatrix} \]


### 解答　1 (1)

ステップ1　条件 (ii) が成り立たない \(\boldsymbol{x}\) と \(k\) を選ぶ

線形写像なら、すべての \(\boldsymbol{x}\) と \(k\) で \(f(k\boldsymbol{x}) = kf(\boldsymbol{x})\) が成り立ちます。成り立たない組を1つ示せば十分です。\(\boldsymbol{x} = \boldsymbol{0},\ k = 0\) とします。

ステップ2　両辺を計算して比べる

\[ f(0\,\boldsymbol{0}) = f(\boldsymbol{0}) = \begin{bmatrix} 0 + 0 + 0 + 1 \\ 0 + 0 + 0 + 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \end{bmatrix} \]

\[ 0\,f(\boldsymbol{0}) = 0\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \]

答え

\[ f(0\,\boldsymbol{0}) \neq 0\,f(\boldsymbol{0}) \]

よって条件 (ii) を満たさないので、\(f\) は線形写像ではありません。

### 解答　1 (2)

ステップ1　反例の候補を選ぶ

この写像は \(f(\boldsymbol{0}) = \boldsymbol{0}\) を満たすので、零ベクトルでは反例になりません。成分が2次式なので、\(\boldsymbol{x}\) を2倍すると値は4倍になります。そこで次のように選びます。

\[ \boldsymbol{x} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix},\quad k = 2 \]

ステップ2　両辺を計算して比べる

\[ f(2\boldsymbol{x}) = f\!\left(\begin{bmatrix} 2 \\ 0 \\ 0 \end{bmatrix}\right) = \begin{bmatrix} 2^2 - 0^2 \\ 0 \cdot 0 \end{bmatrix} = \begin{bmatrix} 4 \\ 0 \end{bmatrix} \]

\[ 2f(\boldsymbol{x}) = 2\begin{bmatrix} 1^2 - 0^2 \\ 0 \cdot 0 \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \end{bmatrix} \]

答え

\[ f(2\boldsymbol{x}) \neq 2f(\boldsymbol{x}) \]

よって条件 (ii) を満たさないので、\(f\) は線形写像ではありません。

### 問題 2

例題 2

\(m \times n\) 行列 \(A\) を次のように定めるとき, それぞれの \(A\) が定める線形写像 \(f_A : \mathbb{R}^n \to \mathbb{R}^m\) について以下の設問 (1),(2),(3) に答えよ. (演習書 問題 12.2.4 類題)

\[ \text{(i)}\ A = \begin{bmatrix} 1 & 3 \\ 1 & -1 \\ 2 & 5 \end{bmatrix} \]

\[ \text{(ii)}\ A = \begin{bmatrix} 1 & 3 & 4 \\ 1 & -1 & 0 \\ 2 & 5 & 6 \end{bmatrix} \]

\[ \text{(iii)}\ A = \begin{bmatrix} 0 & 1 & 2 \\ 1 & 2 & 3 \\ 2 & 3 & 4 \end{bmatrix} \]

\[ \text{(iv)}\ A = \begin{bmatrix} 0 & 0 & 2 & -3 & 1 \\ 2 & 4 & -8 & 8 & -12 \\ 1 & 2 & -3 & 3 & -4 \end{bmatrix} \]

(1) \(\operatorname{Ker} f_A\) の基底と次元を求めよ. (\(\{\boldsymbol{0}\}\) の場合, 基底は無し, 次元は 0 であることに注意)

(2) \(\operatorname{Im} f_A\) の基底と次元を求めよ.

(3) \(f_A\) は単射であるかを調べよ. また, 全射であるかを調べよ.


### 解答　2 (i)

ステップ1　簡約階段行列にする

\[ \begin{bmatrix} 1 & 3 \\ 1 & -1 \\ 2 & 5 \end{bmatrix} \]

②−①、③−2×① を行います。

\[ \begin{bmatrix} 1 & 3 \\ 0 & -4 \\ 0 & -1 \end{bmatrix} \]

②と③を入れ替え、新しい②を \(-1\) 倍します。

\[ \begin{bmatrix} 1 & 3 \\ 0 & 1 \\ 0 & -4 \end{bmatrix} \]

①−3×②、③＋4×② を行います。

\[ \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \end{bmatrix} \]

主成分は第1列と第2列にあり、\(\operatorname{rank} A = 2\) です。

ステップ2　核を求める

\(A\boldsymbol{x} = \boldsymbol{0}\) は \(x_1 = 0,\ x_2 = 0\) となるので、\(\operatorname{Ker} f_A = \{\boldsymbol{0}\}\) です。

ステップ3　像を求める

主成分のある第1列と第2列を、もとの \(A\) からとります。

ステップ4　単射・全射を調べる

\(n = 2,\ m = 3\) です。\(\operatorname{rank} A = 2 = n\) なので単射です。\(\operatorname{rank} A = 2 \neq 3 = m\) なので全射ではありません。

答え

(1) \(\operatorname{Ker} f_A = \{\boldsymbol{0}\}\)。基底は無し、次元は \(0\)。

(2) 次元は \(2\)。基底は次の2つ。

\[ \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix},\quad \begin{bmatrix} 3 \\ -1 \\ 5 \end{bmatrix} \]

(3) 単射であり、全射ではない。

### 解答　2 (ii)

ステップ1　簡約階段行列にする

\[ \begin{bmatrix} 1 & 3 & 4 \\ 1 & -1 & 0 \\ 2 & 5 & 6 \end{bmatrix} \]

②−①、③−2×① を行います。

\[ \begin{bmatrix} 1 & 3 & 4 \\ 0 & -4 & -4 \\ 0 & -1 & -2 \end{bmatrix} \]

②を \(-\dfrac{1}{4}\) 倍します。

\[ \begin{bmatrix} 1 & 3 & 4 \\ 0 & 1 & 1 \\ 0 & -1 & -2 \end{bmatrix} \]

①−3×②、③＋② を行います。

\[ \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & -1 \end{bmatrix} \]

③を \(-1\) 倍し、①−③、②−③ を行います。

\[ \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} \]

主成分は3つの列すべてにあり、\(\operatorname{rank} A = 3\) です。

ステップ2　核を求める

\(A\boldsymbol{x} = \boldsymbol{0}\) の解は \(\boldsymbol{x} = \boldsymbol{0}\) だけなので、\(\operatorname{Ker} f_A = \{\boldsymbol{0}\}\) です。

ステップ3　像を求める

3つの列すべてに主成分があるので、もとの \(A\) の3つの列が基底です。\(\operatorname{Im} f_A\) は \(\mathbb{R}^3\) の3次元の部分空間なので、\(\operatorname{Im} f_A = \mathbb{R}^3\) です。

ステップ4　単射・全射を調べる

\(m = n = 3\) で \(\operatorname{rank} A = 3\) なので、単射であり全射でもあります。

答え

(1) \(\operatorname{Ker} f_A = \{\boldsymbol{0}\}\)。基底は無し、次元は \(0\)。

(2) \(\operatorname{Im} f_A = \mathbb{R}^3\) で、次元は \(3\)。基底は次の3つ。

\[ \begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix},\quad \begin{bmatrix} 3 \\ -1 \\ 5 \end{bmatrix},\quad \begin{bmatrix} 4 \\ 0 \\ 6 \end{bmatrix} \]

(3) 単射であり、全射である（全単射）。

### 解答　2 (iii)

ステップ1　簡約階段行列にする

\[ \begin{bmatrix} 0 & 1 & 2 \\ 1 & 2 & 3 \\ 2 & 3 & 4 \end{bmatrix} \]

①と②を入れ替えます。

\[ \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 2 & 3 & 4 \end{bmatrix} \]

③−2×① を行います。

\[ \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & -1 & -2 \end{bmatrix} \]

①−2×②、③＋② を行います。

\[ \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{bmatrix} \]

主成分は第1列と第2列にあり、\(\operatorname{rank} A = 2\) です。

ステップ2　核を求める

簡約階段行列から次の式が得られます。

\[ x_1 - x_3 = 0,\quad x_2 + 2x_3 = 0 \]

主成分のない第3列の変数を \(x_3 = t\) とおくと、\(x_1 = t,\ x_2 = -2t\) です。

\[ \boldsymbol{x} = t\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix} \quad (t \in \mathbb{R}) \]

ステップ3　像を求める

主成分のある第1列と第2列を、もとの \(A\) からとります。

ステップ4　単射・全射を調べる

\(m = n = 3\) で \(\operatorname{rank} A = 2 \neq 3\) なので、単射でも全射でもありません。

答え

(1) 次元は \(1\)。基底は次の1つ。

\[ \begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix} \]

(2) 次元は \(2\)。基底は次の2つ。

\[ \begin{bmatrix} 0 \\ 1 \\ 2 \end{bmatrix},\quad \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \]

(3) 単射ではなく、全射でもない。

### 解答　2 (iv)

ステップ1　簡約階段行列にする

\[ \begin{bmatrix} 0 & 0 & 2 & -3 & 1 \\ 2 & 4 & -8 & 8 & -12 \\ 1 & 2 & -3 & 3 & -4 \end{bmatrix} \]

①と③を入れ替えます。

\[ \begin{bmatrix} 1 & 2 & -3 & 3 & -4 \\ 2 & 4 & -8 & 8 & -12 \\ 0 & 0 & 2 & -3 & 1 \end{bmatrix} \]

②−2×① を行います。

\[ \begin{bmatrix} 1 & 2 & -3 & 3 & -4 \\ 0 & 0 & -2 & 2 & -4 \\ 0 & 0 & 2 & -3 & 1 \end{bmatrix} \]

②を \(-\dfrac{1}{2}\) 倍します。

\[ \begin{bmatrix} 1 & 2 & -3 & 3 & -4 \\ 0 & 0 & 1 & -1 & 2 \\ 0 & 0 & 2 & -3 & 1 \end{bmatrix} \]

①＋3×②、③−2×② を行います。

\[ \begin{bmatrix} 1 & 2 & 0 & 0 & 2 \\ 0 & 0 & 1 & -1 & 2 \\ 0 & 0 & 0 & -1 & -3 \end{bmatrix} \]

③を \(-1\) 倍し、②＋③ を行います。

\[ \begin{bmatrix} 1 & 2 & 0 & 0 & 2 \\ 0 & 0 & 1 & 0 & 5 \\ 0 & 0 & 0 & 1 & 3 \end{bmatrix} \]

主成分は第1列、第3列、第4列にあり、\(\operatorname{rank} A = 3\) です。

ステップ2　核を求める

簡約階段行列から次の式が得られます。

\[ \begin{aligned} x_1 + 2x_2 + 2x_5 &= 0 \\ x_3 + 5x_5 &= 0 \\ x_4 + 3x_5 &= 0 \end{aligned} \]

主成分のない第2列と第5列の変数を \(x_2 = s,\ x_5 = t\) とおくと、\(x_1 = -2s - 2t,\ x_3 = -5t,\ x_4 = -3t\) です。

\[ \boldsymbol{x} = s\begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \\ 0 \end{bmatrix} + t\begin{bmatrix} -2 \\ 0 \\ -5 \\ -3 \\ 1 \end{bmatrix} \quad (s, t \in \mathbb{R}) \]

ステップ3　像を求める

主成分のある第1列、第3列、第4列を、もとの \(A\) からとります。\(\operatorname{Im} f_A\) は \(\mathbb{R}^3\) の3次元の部分空間なので、\(\operatorname{Im} f_A = \mathbb{R}^3\) です。

ステップ4　単射・全射を調べる

\(n = 5,\ m = 3\) です。\(\operatorname{rank} A = 3 \neq 5 = n\) なので単射ではありません。\(\operatorname{rank} A = 3 = m\) なので全射です。

答え

(1) 次元は \(2\)。基底は次の2つ。

\[ \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \\ 0 \end{bmatrix},\quad \begin{bmatrix} -2 \\ 0 \\ -5 \\ -3 \\ 1 \end{bmatrix} \]

(2) \(\operatorname{Im} f_A = \mathbb{R}^3\) で、次元は \(3\)。基底は次の3つ。

\[ \begin{bmatrix} 0 \\ 2 \\ 1 \end{bmatrix},\quad \begin{bmatrix} 2 \\ -8 \\ -3 \end{bmatrix},\quad \begin{bmatrix} -3 \\ 8 \\ 3 \end{bmatrix} \]

(3) 単射ではなく、全射である。

### 問題 3

例題 3

\(\mathbb{R}^3\) の 3 つの列ベクトルの組

\[ \left( \boldsymbol{a}_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix},\ \boldsymbol{a}_2 = \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix},\ \boldsymbol{a}_3 = \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} \right) \]

は \(\mathbb{R}^3\) の基底である．次の線形写像 \(f\) に対して，

\[ f\!\left(\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}\right) \]

を \(x_1, x_2, x_3\) で表せ．さらに，\(f = f_A\) となる行列 \(A\) を求めよ．

(1) 次で定まる線形写像 \(f : \mathbb{R}^3 \to \mathbb{R}^2\)．

\[ f(\boldsymbol{a}_1) = \begin{bmatrix} -5 \\ 1 \end{bmatrix},\ f(\boldsymbol{a}_2) = \begin{bmatrix} 3 \\ 2 \end{bmatrix},\ f(\boldsymbol{a}_3) = \begin{bmatrix} -1 \\ 1 \end{bmatrix} \]

(2) 次で定まる線形写像 \(f : \mathbb{R}^3 \to \mathbb{R}^3\)．

\[ f(\boldsymbol{a}_1) = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix},\ f(\boldsymbol{a}_2) = \begin{bmatrix} 2 \\ 3 \\ 1 \end{bmatrix},\ f(\boldsymbol{a}_3) = \begin{bmatrix} 3 \\ 1 \\ 2 \end{bmatrix} \]

(3) 次で定まる線形写像 \(f : \mathbb{R}^3 \to \mathbb{R}^4\)．

\[ f(\boldsymbol{a}_1) = \begin{bmatrix} 1 \\ 0 \\ 1 \\ 1 \end{bmatrix},\ f(\boldsymbol{a}_2) = \begin{bmatrix} 0 \\ 1 \\ 1 \\ 1 \end{bmatrix},\ f(\boldsymbol{a}_3) = \begin{bmatrix} 0 \\ 1 \\ 2 \\ 1 \end{bmatrix} \]


### 解答　3 の共通部分（座標を求める）

(1)〜(3) は基底が同じなので、次の式を満たす \(c_1, c_2, c_3\) を先に1回だけ求めます。

\[ \boldsymbol{x} = c_1\boldsymbol{a}_1 + c_2\boldsymbol{a}_2 + c_3\boldsymbol{a}_3 \]

ステップ1　拡大係数行列を行基本変形する

\[ \left[\begin{array}{ccc|c} 1 & 1 & 1 & x_1 \\ 2 & 1 & 1 & x_2 \\ 2 & -1 & 0 & x_3 \end{array}\right] \]

②−2×①、③−2×① を行います。

\[ \left[\begin{array}{ccc|c} 1 & 1 & 1 & x_1 \\ 0 & -1 & -1 & -2x_1 + x_2 \\ 0 & -3 & -2 & -2x_1 + x_3 \end{array}\right] \]

②を \(-1\) 倍します。

\[ \left[\begin{array}{ccc|c} 1 & 1 & 1 & x_1 \\ 0 & 1 & 1 & 2x_1 - x_2 \\ 0 & -3 & -2 & -2x_1 + x_3 \end{array}\right] \]

①−②、③＋3×② を行います。③の右端の計算は次のとおりです。

\[ -2x_1 + x_3 + 3(2x_1 - x_2) = 4x_1 - 3x_2 + x_3 \]

変形後の行列は次のようになります。

\[ \left[\begin{array}{ccc|c} 1 & 0 & 0 & -x_1 + x_2 \\ 0 & 1 & 1 & 2x_1 - x_2 \\ 0 & 0 & 1 & 4x_1 - 3x_2 + x_3 \end{array}\right] \]

②−③ を行います。

\[ \left[\begin{array}{ccc|c} 1 & 0 & 0 & -x_1 + x_2 \\ 0 & 1 & 0 & -2x_1 + 2x_2 - x_3 \\ 0 & 0 & 1 & 4x_1 - 3x_2 + x_3 \end{array}\right] \]

ステップ2　係数を読み取る

\[ \begin{aligned} c_1 &= -x_1 + x_2 \\ c_2 &= -2x_1 + 2x_2 - x_3 \\ c_3 &= 4x_1 - 3x_2 + x_3 \end{aligned} \]

このあとは、どの小問も次の式に代入します。

\[ f(\boldsymbol{x}) = c_1 f(\boldsymbol{a}_1) + c_2 f(\boldsymbol{a}_2) + c_3 f(\boldsymbol{a}_3) \]

### 解答　3 (1)

ステップ1　成分ごとに計算する

第1成分は \(-5c_1 + 3c_2 - c_3\) です。

\[ \begin{aligned} &-5(-x_1 + x_2) + 3(-2x_1 + 2x_2 - x_3) - (4x_1 - 3x_2 + x_3) \\ &= (5 - 6 - 4)x_1 + (-5 + 6 + 3)x_2 + (-3 - 1)x_3 \\ &= -5x_1 + 4x_2 - 4x_3 \end{aligned} \]

第2成分は \(c_1 + 2c_2 + c_3\) です。

\[ \begin{aligned} &(-x_1 + x_2) + 2(-2x_1 + 2x_2 - x_3) + (4x_1 - 3x_2 + x_3) \\ &= (-1 - 4 + 4)x_1 + (1 + 4 - 3)x_2 + (-2 + 1)x_3 \\ &= -x_1 + 2x_2 - x_3 \end{aligned} \]

ステップ2　行列の形に書き直す

各成分の \(x_1, x_2, x_3\) の係数を横に並べたものが \(A\) の行になります。

答え

\[ f(\boldsymbol{x}) = \begin{bmatrix} -5x_1 + 4x_2 - 4x_3 \\ -x_1 + 2x_2 - x_3 \end{bmatrix} \]

\[ A = \begin{bmatrix} -5 & 4 & -4 \\ -1 & 2 & -1 \end{bmatrix} \]

### 解答　3 (2)

ステップ1　成分ごとに計算する

第1成分は \(c_1 + 2c_2 + 3c_3\) です。

\[ \begin{aligned} &(-x_1 + x_2) + 2(-2x_1 + 2x_2 - x_3) + 3(4x_1 - 3x_2 + x_3) \\ &= (-1 - 4 + 12)x_1 + (1 + 4 - 9)x_2 + (-2 + 3)x_3 \\ &= 7x_1 - 4x_2 + x_3 \end{aligned} \]

第2成分は \(2c_1 + 3c_2 + c_3\) です。

\[ \begin{aligned} &2(-x_1 + x_2) + 3(-2x_1 + 2x_2 - x_3) + (4x_1 - 3x_2 + x_3) \\ &= (-2 - 6 + 4)x_1 + (2 + 6 - 3)x_2 + (-3 + 1)x_3 \\ &= -4x_1 + 5x_2 - 2x_3 \end{aligned} \]

第3成分は \(3c_1 + c_2 + 2c_3\) です。

\[ \begin{aligned} &3(-x_1 + x_2) + (-2x_1 + 2x_2 - x_3) + 2(4x_1 - 3x_2 + x_3) \\ &= (-3 - 2 + 8)x_1 + (3 + 2 - 6)x_2 + (-1 + 2)x_3 \\ &= 3x_1 - x_2 + x_3 \end{aligned} \]

ステップ2　行列の形に書き直す

答え

\[ f(\boldsymbol{x}) = \begin{bmatrix} 7x_1 - 4x_2 + x_3 \\ -4x_1 + 5x_2 - 2x_3 \\ 3x_1 - x_2 + x_3 \end{bmatrix} \]

\[ A = \begin{bmatrix} 7 & -4 & 1 \\ -4 & 5 & -2 \\ 3 & -1 & 1 \end{bmatrix} \]

### 解答　3 (3)

ステップ1　成分ごとに計算する

第1成分は \(c_1\) です。

\[ c_1 = -x_1 + x_2 \]

第2成分は \(c_2 + c_3\) です。

\[ (-2x_1 + 2x_2 - x_3) + (4x_1 - 3x_2 + x_3) = 2x_1 - x_2 \]

第3成分は \(c_1 + c_2 + 2c_3\) です。

\[ \begin{aligned} &(-x_1 + x_2) + (-2x_1 + 2x_2 - x_3) + 2(4x_1 - 3x_2 + x_3) \\ &= (-1 - 2 + 8)x_1 + (1 + 2 - 6)x_2 + (-1 + 2)x_3 \\ &= 5x_1 - 3x_2 + x_3 \end{aligned} \]

第4成分は \(c_1 + c_2 + c_3\) です。

\[ \begin{aligned} &(-x_1 + x_2) + (-2x_1 + 2x_2 - x_3) + (4x_1 - 3x_2 + x_3) \\ &= (-1 - 2 + 4)x_1 + (1 + 2 - 3)x_2 + (-1 + 1)x_3 \\ &= x_1 \end{aligned} \]

ステップ2　行列の形に書き直す

答え

\[ f(\boldsymbol{x}) = \begin{bmatrix} -x_1 + x_2 \\ 2x_1 - x_2 \\ 5x_1 - 3x_2 + x_3 \\ x_1 \end{bmatrix} \]

\[ A = \begin{bmatrix} -1 & 1 & 0 \\ 2 & -1 & 0 \\ 5 & -3 & 1 \\ 1 & 0 & 0 \end{bmatrix} \]

### 問題 4

例題 4

行列

\[ A = \begin{bmatrix} 1 & 1 & 2 \\ 1 & 2 & 3 \\ 2 & 3 & 5 \end{bmatrix} \]

の定める \(\mathbb{R}^3\) の線形変換 \(f_A(\boldsymbol{x}) = A\boldsymbol{x}\) について, 次のもの (\(f_A\) による像) を求めよ. ただし, \(\mathbb{R}^3\) の点 \((x, y, z)\) とベクトル

\[ \boldsymbol{x} = \begin{bmatrix} x \\ y \\ z \end{bmatrix} \in \mathbb{R}^3 \]

を同一視する.

(1) 点 \((1, -1, 2)\) の像.

(2) 直線 \(\ell : \dfrac{x-1}{3} = \dfrac{y+1}{-2} = \dfrac{z-2}{4}\) の像. (まず直線の方程式を \(\boldsymbol{x} = \boldsymbol{a} + t\boldsymbol{b}\) の形に表せ.)

(3) 平面 \(\alpha : x + 3y - 2z = 4\) の像. (まず平面の方程式を \(\boldsymbol{x} = \boldsymbol{a} + s\boldsymbol{b} + t\boldsymbol{c}\) の形に表せ.)

(4) \(\mathbb{R}^3\) の像.


### 解答　4 (1)

ステップ1　行列を掛ける

\[ A\begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 - 1 + 4 \\ 1 - 2 + 6 \\ 2 - 3 + 10 \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix} \]

答え

\[ \text{点 } (4, 5, 9) \]

### 解答　4 (2)

ステップ1　直線をベクトルで表す

3つの式の共通の値を \(t\) とおくと、\(x = 1 + 3t,\ y = -1 - 2t,\ z = 2 + 4t\) です。

\[ \boldsymbol{x} = \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix} + t\begin{bmatrix} 3 \\ -2 \\ 4 \end{bmatrix} \quad (t \in \mathbb{R}) \]

ステップ2　線形性を使って \(A\) を掛ける

\[ A(\boldsymbol{a} + t\boldsymbol{b}) = A\boldsymbol{a} + tA\boldsymbol{b} \]

\(A\boldsymbol{a}\) は (1) で求めました。\(A\boldsymbol{b}\) は次のとおりです。

\[ A\begin{bmatrix} 3 \\ -2 \\ 4 \end{bmatrix} = \begin{bmatrix} 3 - 2 + 8 \\ 3 - 4 + 12 \\ 6 - 6 + 20 \end{bmatrix} = \begin{bmatrix} 9 \\ 11 \\ 20 \end{bmatrix} \]

\(A\boldsymbol{b} \neq \boldsymbol{0}\) なので、像は直線になります。

答え

\[ \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix} + t\begin{bmatrix} 9 \\ 11 \\ 20 \end{bmatrix} \quad (t \in \mathbb{R}) \]

すなわち、次の直線です。

\[ \frac{x-4}{9} = \frac{y-5}{11} = \frac{z-9}{20} \]

### 解答　4 (3)

ステップ1　平面をベクトルで表す

\(y = s,\ z = t\) とおくと、\(x = 4 - 3s + 2t\) です。

\[ \boldsymbol{x} = \begin{bmatrix} 4 \\ 0 \\ 0 \end{bmatrix} + s\begin{bmatrix} -3 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix} \quad (s, t \in \mathbb{R}) \]

ステップ2　それぞれに \(A\) を掛ける

\[ A\begin{bmatrix} 4 \\ 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 4 \\ 4 \\ 8 \end{bmatrix} \]

\[ A\begin{bmatrix} -3 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} -3 + 1 \\ -3 + 2 \\ -6 + 3 \end{bmatrix} = \begin{bmatrix} -2 \\ -1 \\ -3 \end{bmatrix} \]

\[ A\begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 + 2 \\ 2 + 3 \\ 4 + 5 \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix} \]

したがって、像は次のように表されます。

\[ \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 4 \\ 4 \\ 8 \end{bmatrix} + s\begin{bmatrix} -2 \\ -1 \\ -3 \end{bmatrix} + t\begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix} \quad (s, t \in \mathbb{R}) \]

ステップ3　平面の方程式に直す

\(s, t\) に掛かる2つのベクトルは互いに他方の実数倍ではないので1次独立で、像は平面です。法線ベクトルを外積で求めます。

\[ \begin{bmatrix} -2 \\ -1 \\ -3 \end{bmatrix} \times \begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix} = \begin{bmatrix} (-1) \cdot 9 - (-3) \cdot 5 \\ (-3) \cdot 4 - (-2) \cdot 9 \\ (-2) \cdot 5 - (-1) \cdot 4 \end{bmatrix} = \begin{bmatrix} 6 \\ 6 \\ -6 \end{bmatrix} \]

これは \((1, 1, -1)\) の6倍です。点 \((4, 4, 8)\) を通るので、平面の方程式は次のようになります。

\[ (x - 4) + (y - 4) - (z - 8) = 0 \]

答え

\[ \text{平面 } x + y - z = 0 \]

### 解答　4 (4)

ステップ1　像を列空間として表す

\(\mathbb{R}^3\) の像は \(\operatorname{Im} f_A\) で、\(A\) の列空間です。\(A\) を行基本変形します。

\[ \begin{bmatrix} 1 & 1 & 2 \\ 1 & 2 & 3 \\ 2 & 3 & 5 \end{bmatrix} \]

②−①、③−2×① を行います。

\[ \begin{bmatrix} 1 & 1 & 2 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix} \]

①−②、③−② を行います。

\[ \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{bmatrix} \]

主成分は第1列と第2列にあるので、もとの \(A\) の第1列と第2列が像の基底です。

\[ \begin{bmatrix} x \\ y \\ z \end{bmatrix} = s\begin{bmatrix} 1 \\ 1 \\ 2 \end{bmatrix} + t\begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \quad (s, t \in \mathbb{R}) \]

ステップ2　平面の方程式に直す

\(x = s + t,\ y = s + 2t,\ z = 2s + 3t\) なので、\(x + y = 2s + 3t = z\) です。原点を通る平面 \(x + y - z = 0\) は2次元の部分空間で、像も2次元なので、両者は一致します。

答え

\[ \text{平面 } x + y - z = 0 \]

注意（(3) と (4) の答えが同じになる理由）

\(\operatorname{rank} A = 2\) なので、\(\mathbb{R}^3\) 全体の像も平面 \(x + y - z = 0\) までしか広がりません。平面 \(\alpha\) の像はこの平面に含まれる平面なので、一致します。


### 問題 5

例題 5

\(V\) は \((\boldsymbol{a}_1, \boldsymbol{a}_2, \boldsymbol{a}_3)\) を基底とする 3 次元ベクトル空間であるとする．線形写像 \(f : V \to V\) を

\[ \begin{aligned} f(\boldsymbol{a}_1) &= 2\boldsymbol{a}_1 + \boldsymbol{a}_2 + \boldsymbol{a}_3, \\ f(\boldsymbol{a}_2) &= \boldsymbol{a}_1 - 2\boldsymbol{a}_2 + 3\boldsymbol{a}_3, \\ f(\boldsymbol{a}_3) &= 4\boldsymbol{a}_1 - \boldsymbol{a}_2 + 5\boldsymbol{a}_3 \end{aligned} \]

で定義する．

\[ \boldsymbol{v} = c_1\boldsymbol{a}_1 + c_2\boldsymbol{a}_2 + c_3\boldsymbol{a}_3 \]

に対し，\(\boldsymbol{v} \in \operatorname{Ker} f\) となる \(c_1, c_2, c_3\) の条件を求め，\(\dim \operatorname{Ker} f\) とその基底を求めよ．また，\(\dim \operatorname{Im} f\) とその基底を求めよ．


### 解答　5

ステップ1　\(f(\boldsymbol{v})\) を基底で整理する

\[ \begin{aligned} f(\boldsymbol{v}) &= c_1 f(\boldsymbol{a}_1) + c_2 f(\boldsymbol{a}_2) + c_3 f(\boldsymbol{a}_3) \\ &= (2c_1 + c_2 + 4c_3)\boldsymbol{a}_1 \\ &\quad + (c_1 - 2c_2 - c_3)\boldsymbol{a}_2 \\ &\quad + (c_1 + 3c_2 + 5c_3)\boldsymbol{a}_3 \end{aligned} \]

\(\boldsymbol{a}_1, \boldsymbol{a}_2, \boldsymbol{a}_3\) は1次独立なので、\(f(\boldsymbol{v}) = \boldsymbol{0}\) となるのは3つの係数がすべて \(0\) のときです。

\[ \begin{aligned} 2c_1 + c_2 + 4c_3 &= 0 \\ c_1 - 2c_2 - c_3 &= 0 \\ c_1 + 3c_2 + 5c_3 &= 0 \end{aligned} \]

ステップ2　連立1次方程式を解く

係数行列を行基本変形します。

\[ \begin{bmatrix} 2 & 1 & 4 \\ 1 & -2 & -1 \\ 1 & 3 & 5 \end{bmatrix} \]

①と②を入れ替えます。

\[ \begin{bmatrix} 1 & -2 & -1 \\ 2 & 1 & 4 \\ 1 & 3 & 5 \end{bmatrix} \]

②−2×①、③−① を行います。

\[ \begin{bmatrix} 1 & -2 & -1 \\ 0 & 5 & 6 \\ 0 & 5 & 6 \end{bmatrix} \]

③−② を行い、②を \(\dfrac{1}{5}\) 倍します。

\[ \begin{bmatrix} 1 & -2 & -1 \\ 0 & 1 & \frac{6}{5} \\ 0 & 0 & 0 \end{bmatrix} \]

①＋2×② を行います。

\[ \begin{bmatrix} 1 & 0 & \frac{7}{5} \\ 0 & 1 & \frac{6}{5} \\ 0 & 0 & 0 \end{bmatrix} \]

したがって、条件は次のようになります。

\[ c_1 = -\frac{7}{5}c_3,\quad c_2 = -\frac{6}{5}c_3 \]

ステップ3　核の基底を求める

分数を避けるため \(c_3 = 5t\) とおくと、\(c_1 = -7t,\ c_2 = -6t\) です。

\[ \boldsymbol{v} = t(-7\boldsymbol{a}_1 - 6\boldsymbol{a}_2 + 5\boldsymbol{a}_3) \quad (t \in \mathbb{R}) \]

ステップ4　像の次元と基底を求める

次元公式より次のようになります。

\[ \dim \operatorname{Im} f = \dim V - \dim \operatorname{Ker} f = 3 - 1 = 2 \]

像は、3つの基底ベクトルの行き先で生成されます。主成分が第1列と第2列にあるので、\(f(\boldsymbol{a}_1)\) と \(f(\boldsymbol{a}_2)\) が1次独立で、像の基底になります。

答え

\(\boldsymbol{v} \in \operatorname{Ker} f\) となる条件は次のとおり。

\[ c_1 = -\frac{7}{5}c_3,\quad c_2 = -\frac{6}{5}c_3 \]

\(\dim \operatorname{Ker} f = 1\)、基底は次の1つ。

\[ -7\boldsymbol{a}_1 - 6\boldsymbol{a}_2 + 5\boldsymbol{a}_3 \]

\(\dim \operatorname{Im} f = 2\)、基底は次の2つ。

\[ 2\boldsymbol{a}_1 + \boldsymbol{a}_2 + \boldsymbol{a}_3,\quad \boldsymbol{a}_1 - 2\boldsymbol{a}_2 + 3\boldsymbol{a}_3 \]

### 問題 6

例題 6

変数 \(x\) の \(n\) 次以下の実係数多項式全体のなすベクトル空間を \(\mathbb{R}[x]_n\) とかく．

(1) \(T(p(x)) = p(x+1)\) で定義される写像 \(T : \mathbb{R}[x]_n \to \mathbb{R}[x]_n\) が線形写像であることを示せ．

(2) ２つの線形写像 \(D : \mathbb{R}[x]_3 \to \mathbb{R}[x]_2\), \(M : \mathbb{R}[x]_3 \to \mathbb{R}[x]_3\) をそれぞれ

\[ D(p(x)) = p'(x),\quad M(p(x)) = \frac{1}{x}\int_0^x p(t)\,dt \]

で定義する.

(i) \(\operatorname{Ker}(M \circ D)\) の基底と次元を求めよ.

(ii) \(\operatorname{Im}(D \circ M)\) の基底と次元を求めよ.


### 解答　6 (1)

ステップ1　\(T\) の行き先を確かめる

\(p(x)\) が \(n\) 次以下の多項式なら、\(p(x+1)\) も展開すると \(n\) 次以下の多項式です。よって \(T\) は \(\mathbb{R}[x]_n\) から \(\mathbb{R}[x]_n\) への写像です。

ステップ2　条件 (i) を確かめる

\(p(x), q(x) \in \mathbb{R}[x]_n\) とし、\(r(x) = p(x) + q(x)\) とおきます。

\[ \begin{aligned} T(p(x) + q(x)) &= r(x+1) \\ &= p(x+1) + q(x+1) \\ &= T(p(x)) + T(q(x)) \end{aligned} \]

ステップ3　条件 (ii) を確かめる

\(k \in \mathbb{R}\) とします。

\[ T(k\,p(x)) = k\,p(x+1) = k\,T(p(x)) \]

答え

2つの条件 (i), (ii) を満たすので、\(T\) は線形写像です。

### 解答　6 (2) の準備（M の計算）

次の多項式をとります。

\[ p(x) = a_0 + a_1x + a_2x^2 + a_3x^3 \]

\(0\) から \(x\) まで積分してから \(x\) で割ります。

\[ \int_0^x p(t)\,dt = a_0x + \frac{a_1}{2}x^2 + \frac{a_2}{3}x^3 + \frac{a_3}{4}x^4 \]

\[ M(p(x)) = a_0 + \frac{a_1}{2}x + \frac{a_2}{3}x^2 + \frac{a_3}{4}x^3 \]

\(M\) は \(x^k\) の係数を \(\dfrac{1}{k+1}\) 倍する写像です。積分の結果はどの項も \(x\) で割り切れるので、\(M(p(x))\) は多項式になります。

### 解答　6 (2)(i)

ステップ1　\((M \circ D)(p(x))\) を計算する

先に \(D\)、次に \(M\) を行います。\(D(p(x))\) は \(\mathbb{R}[x]_2\) の元ですが、\(\mathbb{R}[x]_2 \subset \mathbb{R}[x]_3\) なので \(M\) を行えます。

\[ D(p(x)) = a_1 + 2a_2x + 3a_3x^2 \]

\(x^k\) の係数を \(\dfrac{1}{k+1}\) 倍します。

\[ (M \circ D)(p(x)) = a_1 + a_2x + a_3x^2 \]

ステップ2　\(0\) になる条件を求める

これが零多項式になるのは \(a_1 = a_2 = a_3 = 0\) のときです。\(a_0\) は任意なので、\(p(x) = a_0\)（定数）です。

\[ \operatorname{Ker}(M \circ D) = \{\, a_0 \mid a_0 \in \mathbb{R} \,\} = \langle 1 \rangle \]

答え

\[ \text{基底は } 1 \text{（定数多項式）},\quad \dim \operatorname{Ker}(M \circ D) = 1 \]

### 解答　6 (2)(ii)

ステップ1　\((D \circ M)(p(x))\) を計算する

先に \(M\)、次に \(D\) を行います。準備で求めた \(M(p(x))\) を微分します。

\[ (D \circ M)(p(x)) = \frac{a_1}{2} + \frac{2a_2}{3}x + \frac{3a_3}{4}x^2 \]

ステップ2　像を求める

\(a_1, a_2, a_3\) は任意の実数なので、3つの係数もそれぞれ任意の実数をとります。したがって像は2次以下の多項式全体です。

\[ \operatorname{Im}(D \circ M) = \langle 1, x, x^2 \rangle = \mathbb{R}[x]_2 \]

答え

\[ \text{基底は } 1,\ x,\ x^2,\quad \dim \operatorname{Im}(D \circ M) = 3 \]

## 演習第 9 回　レポート問題

課題：演習第 9 回 レポート問題 (1), (2)

### レポート問題 (1)

例題（レポート (1)）

\[ A = \begin{bmatrix} 1 & 2 & 1 & -3 & 2 \\ 3 & 6 & 4 & 2 & -1 \\ 5 & 10 & 6 & -4 & 3 \\ 2 & 4 & 1 & -17 & 11 \end{bmatrix} \]

で定まる線形写像 \(f_A : \mathbb{R}^5 \to \mathbb{R}^4\)，すなわち \(f_A(\boldsymbol{x}) = A\boldsymbol{x}\) \((\boldsymbol{x} \in \mathbb{R}^5)\) を考える．\(f_A\) の核 \(\operatorname{Ker} f_A\) の次元と基底を求めよ．さらに，\(f_A\) の像 \(\operatorname{Im} f_A\) の次元と基底を求めよ．


### 解答　レポート (1)

ステップ1　簡約階段行列にする

\[ \begin{bmatrix} 1 & 2 & 1 & -3 & 2 \\ 3 & 6 & 4 & 2 & -1 \\ 5 & 10 & 6 & -4 & 3 \\ 2 & 4 & 1 & -17 & 11 \end{bmatrix} \]

②−3×①、③−5×①、④−2×① を行います。

\[ \begin{bmatrix} 1 & 2 & 1 & -3 & 2 \\ 0 & 0 & 1 & 11 & -7 \\ 0 & 0 & 1 & 11 & -7 \\ 0 & 0 & -1 & -11 & 7 \end{bmatrix} \]

①−②、③−②、④＋② を行います。

\[ \begin{bmatrix} 1 & 2 & 0 & -14 & 9 \\ 0 & 0 & 1 & 11 & -7 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{bmatrix} \]

主成分は第1列と第3列にあり、\(\operatorname{rank} A = 2\) です。

ステップ2　核を求める

簡約階段行列から次の式が得られます。

\[ \begin{aligned} x_1 + 2x_2 - 14x_4 + 9x_5 &= 0 \\ x_3 + 11x_4 - 7x_5 &= 0 \end{aligned} \]

主成分のない列の変数を \(x_2 = s,\ x_4 = t,\ x_5 = u\) とおきます。

\[ \boldsymbol{x} = s\begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \\ 0 \end{bmatrix} + t\begin{bmatrix} 14 \\ 0 \\ -11 \\ 1 \\ 0 \end{bmatrix} + u\begin{bmatrix} -9 \\ 0 \\ 7 \\ 0 \\ 1 \end{bmatrix} \quad (s, t, u \in \mathbb{R}) \]

ステップ3　像を求める

主成分のある第1列と第3列を、もとの \(A\) からとります。次元は \(3 + 2 = 5 = n\) となり、次元公式に合います。

答え

\(\dim \operatorname{Ker} f_A = 3\)、基底は次の3つ。

\[ \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \\ 0 \end{bmatrix},\quad \begin{bmatrix} 14 \\ 0 \\ -11 \\ 1 \\ 0 \end{bmatrix},\quad \begin{bmatrix} -9 \\ 0 \\ 7 \\ 0 \\ 1 \end{bmatrix} \]

\(\dim \operatorname{Im} f_A = 2\)、基底は次の2つ。

\[ \begin{bmatrix} 1 \\ 3 \\ 5 \\ 2 \end{bmatrix},\quad \begin{bmatrix} 1 \\ 4 \\ 6 \\ 1 \end{bmatrix} \]

### レポート問題 (2)

例題（レポート (2)）

\(a\) を実数とする．線形写像 \(f : \mathbb{R}^3 \to \mathbb{R}^3\) を

\[ f\!\left(\begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix}\right) = \begin{bmatrix} 1 + a \\ 2 + 2a \\ 5 + a \end{bmatrix} \]

\[ f\!\left(\begin{bmatrix} -4 \\ -3 \\ -1 \end{bmatrix}\right) = \begin{bmatrix} a \\ 6 + 2a \\ a \end{bmatrix} \]

\[ f\!\left(\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix}\right) = \begin{bmatrix} 5 \\ 4 \\ 1 \end{bmatrix} \]

で定義する．

(i) \(f = f_A\) となる行列 \(A\) を \(a\) を用いて表せ．

(ii) \(f\) が単射とならないための \(a\) の条件を求めよ．またそのときの \(\dim \operatorname{Ker} f\) と \(\operatorname{Ker} f\) の基底を求めよ．


### 解答　レポート (2)(i)

ステップ1　条件を1つの行列の式にまとめる

例 1 の方法 2 と同じように、3つの条件を横に並べます。

\[ A\begin{bmatrix} 1 & -4 & 1 \\ 0 & -3 & -1 \\ -1 & -1 & 0 \end{bmatrix} = \begin{bmatrix} 1 + a & a & 5 \\ 2 + 2a & 6 + 2a & 4 \\ 5 + a & a & 1 \end{bmatrix} \]

左辺の \(A\) の右側の行列を \(P\)、右辺の行列を \(Q\) とおくと、\(AP = Q\) なので \(A = QP^{-1}\) です。

ステップ2　\(P^{-1}\) を求める

\[ \left[\begin{array}{ccc|ccc} 1 & -4 & 1 & 1 & 0 & 0 \\ 0 & -3 & -1 & 0 & 1 & 0 \\ -1 & -1 & 0 & 0 & 0 & 1 \end{array}\right] \]

③＋① を行います。

\[ \left[\begin{array}{ccc|ccc} 1 & -4 & 1 & 1 & 0 & 0 \\ 0 & -3 & -1 & 0 & 1 & 0 \\ 0 & -5 & 1 & 1 & 0 & 1 \end{array}\right] \]

③＋② を行います。

\[ \left[\begin{array}{ccc|ccc} 1 & -4 & 1 & 1 & 0 & 0 \\ 0 & -3 & -1 & 0 & 1 & 0 \\ 0 & -8 & 0 & 1 & 1 & 1 \end{array}\right] \]

③を \(-\dfrac{1}{8}\) 倍し、②と③を入れ替えます。

\[ \left[\begin{array}{ccc|ccc} 1 & -4 & 1 & 1 & 0 & 0 \\ 0 & 1 & 0 & -\frac{1}{8} & -\frac{1}{8} & -\frac{1}{8} \\ 0 & -3 & -1 & 0 & 1 & 0 \end{array}\right] \]

①＋4×②、③＋3×② を行います。

\[ \left[\begin{array}{ccc|ccc} 1 & 0 & 1 & \frac{1}{2} & -\frac{1}{2} & -\frac{1}{2} \\ 0 & 1 & 0 & -\frac{1}{8} & -\frac{1}{8} & -\frac{1}{8} \\ 0 & 0 & -1 & -\frac{3}{8} & \frac{5}{8} & -\frac{3}{8} \end{array}\right] \]

①＋③ を行い、③を \(-1\) 倍します。

\[ \left[\begin{array}{ccc|ccc} 1 & 0 & 0 & \frac{1}{8} & \frac{1}{8} & -\frac{7}{8} \\ 0 & 1 & 0 & -\frac{1}{8} & -\frac{1}{8} & -\frac{1}{8} \\ 0 & 0 & 1 & \frac{3}{8} & -\frac{5}{8} & \frac{3}{8} \end{array}\right] \]

\[ P^{-1} = \frac{1}{8}\begin{bmatrix} 1 & 1 & -7 \\ -1 & -1 & -1 \\ 3 & -5 & 3 \end{bmatrix} \]

ステップ3　\(A = QP^{-1}\) を計算する

第1行は次のようになります。

\[ \begin{aligned} \tfrac{1}{8}\{(1 + a) - a + 15\} &= 2 \\ \tfrac{1}{8}\{(1 + a) - a - 25\} &= -3 \\ \tfrac{1}{8}\{-7(1 + a) - a + 15\} &= 1 - a \end{aligned} \]

第2行は次のようになります。

\[ \begin{aligned} \tfrac{1}{8}\{(2 + 2a) - (6 + 2a) + 12\} &= 1 \\ \tfrac{1}{8}\{(2 + 2a) - (6 + 2a) - 20\} &= -3 \\ \tfrac{1}{8}\{-7(2 + 2a) - (6 + 2a) + 12\} &= -1 - 2a \end{aligned} \]

第3行は次のようになります。

\[ \begin{aligned} \tfrac{1}{8}\{(5 + a) - a + 3\} &= 1 \\ \tfrac{1}{8}\{(5 + a) - a - 5\} &= 0 \\ \tfrac{1}{8}\{-7(5 + a) - a + 3\} &= -4 - a \end{aligned} \]

答え

\[ A = \begin{bmatrix} 2 & -3 & 1 - a \\ 1 & -3 & -1 - 2a \\ 1 & 0 & -4 - a \end{bmatrix} \]

### 解答　レポート (2)(ii)

ステップ1　単射とならない条件を行列式で表す

\(A\) は正方行列なので、\(f_A\) が単射であることと \(A\) が正則であることは同値です。したがって、単射とならない条件は \(\det A = 0\) です。

ステップ2　行列式を計算する

第3行で余因子展開します。第3行第2列の成分は \(0\) なので、2つの項だけが残ります。

\[ \det A = 1 \cdot \begin{vmatrix} -3 & 1 - a \\ -3 & -1 - 2a \end{vmatrix} + (-4 - a) \cdot \begin{vmatrix} 2 & -3 \\ 1 & -3 \end{vmatrix} \]

それぞれの2次の行列式を計算します。

\[ \begin{vmatrix} -3 & 1 - a \\ -3 & -1 - 2a \end{vmatrix} = (3 + 6a) + (3 - 3a) = 6 + 3a \]

\[ \begin{vmatrix} 2 & -3 \\ 1 & -3 \end{vmatrix} = -6 + 3 = -3 \]

\[ \det A = (6 + 3a) - 3(-4 - a) = 18 + 6a = 6(a + 3) \]

よって \(\det A = 0\) となるのは \(a = -3\) のときです。

ステップ3　\(a = -3\) のときの核を求める

\(a = -3\) を代入した \(A\) を行基本変形します。

\[ \begin{bmatrix} 2 & -3 & 4 \\ 1 & -3 & 5 \\ 1 & 0 & -1 \end{bmatrix} \]

①と③を入れ替えます。

\[ \begin{bmatrix} 1 & 0 & -1 \\ 1 & -3 & 5 \\ 2 & -3 & 4 \end{bmatrix} \]

②−①、③−2×① を行います。

\[ \begin{bmatrix} 1 & 0 & -1 \\ 0 & -3 & 6 \\ 0 & -3 & 6 \end{bmatrix} \]

③−② を行い、②を \(-\dfrac{1}{3}\) 倍します。

\[ \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & -2 \\ 0 & 0 & 0 \end{bmatrix} \]

\(x_1 = x_3,\ x_2 = 2x_3\) となるので、\(x_3 = t\) とおきます。

\[ \boldsymbol{x} = t\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} \quad (t \in \mathbb{R}) \]

答え

\[ a = -3 \]

このとき \(\dim \operatorname{Ker} f = 1\)、基底は次の1つ。

\[ \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} \]
