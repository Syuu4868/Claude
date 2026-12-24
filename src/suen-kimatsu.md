数学演習第二 期末統一試験対策
数学演習第二　期末統一試験（2027年2月3日 3限・90分・20問）　過去問 2020〜2025年度をもとに作成

# 数学演習第二 期末統一試験対策

期末は毎年20問・90分で、解答用紙には答えだけを書きます。前半10問が微積、後半10問が線形です。6年分を分野ごとに数えると、問題数はほぼ一定です。

| 分野 | 問題数 | 2022〜2024年度の番号 | 2025年度の番号 | このページの項目 |
|---|---|---|---|---|
| 重積分 | 6問 | (1)〜(6) | (5)〜(10) | B1〜B6 |
| 陰関数、条件付き極値 | 4問 | (7)〜(10) | (1)〜(4) | A1〜A4 |
| 核と像 | 3問 | (11)〜(13) | (11)〜(13) | C1〜C3 |
| 表現行列、基底変換 | 4問 | (14)〜(17) | (14)〜(17) | D1〜D4 |
| 固有値、対角化 | 3問 | (18)〜(20) | (18)〜(20) | E1〜E4 |

2020年度と2021年度は、陰関数が先頭の (1)〜(4) で、線形の後半の順番と問題数が少し違います。詳しくは「過去問」の表にまとめました。

### 解答欄の書き方

解答用紙には答えだけを書くので、指定された形に合わせます。過去問の問題文での指定は次のとおりです。

| 答えるもの | 書き方 | 年度 |
|---|---|---|
| 陰関数の極値 | 「\(x=a\) で極大値（または極小値）\(b\) をとる」 | 2025 (2)、2023 (8)、2022 (8) |
| 条件付き極値 | 「点 \((c,d)\) で極大値（または極小値）\(m\) をとる」 | 6年とも |
| 核や固有空間の基底 | 成分がすべて整数のベクトルを選ぶ指定が多い | 2025 (12)、2024 (12)(19)、2023 (12)(19) |
| 行列 \(B\) の簡約行列 | 先頭の成分を1にした形 | 2025 (13) |
| 対角化の判定 | 可能なら対角行列、可能でなければ固有空間の次元の和 | 2020 (16) |


## 番号ごとの解き方

同じ大問の中では、前の小問の結果を次の小問で使います。そのため、例題も A、C、D、E ではそれぞれ同じ関数・行列を続けて使います。年度のあとの番号は、その年の問題番号です。

### A1　陰関数の導関数と接線

出題：2025 (1)、2024 (7)(8)、2023 (7)、2022 (7)、2021 (1)(2)(3)、2020 (1)(2)(3)

例題 A1

\(g(x,y)=x^2+xy+y^2-3\) とし、\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) とする。\(\varphi'(x)\) を \(x,y\) の有理式で表せ。また、点 \((1,1)\) における接線の方程式を求めよ。

手順 A1

1. \(g_x(x,y)\) と \(g_y(x,y)\) を求める。
2. \(\varphi'(x)=-\dfrac{g_x(x,y)}{g_y(x,y)}\) に代入し、約分する。
3. 接線は、点の座標を代入した値を傾きにして \(y=\varphi'(a)(x-a)+b\) とする。

#### 解答

ステップ1　偏微分する

\[ g_x(x,y)=2x+y,\qquad g_y(x,y)=x+2y \]

ステップ2　公式に代入する

\[ \varphi'(x)=-\frac{2x+y}{x+2y} \]

ステップ3　接線を求める

点 \((1,1)\) では \(\varphi'(1)=-\dfrac{3}{3}=-1\) です。

\[ y=-(x-1)+1=-x+2 \]

答え

\[ \varphi'(x)=-\frac{2x+y}{x+2y},\qquad y=-x+2 \]

注意する点

マイナスの付け忘れと、分子と分母の取り違えに注意します。分子が \(g_x\)、分母が \(g_y\) です。

\(g(x,y)=0\) を2次方程式として解き、陰関数を具体的な式で答える問題もあります（2021 (1)、2020 (1)）。解の公式で出した式の分子と分母に同じ式を掛けて、根号を分母に移します。根号の前の符号は、通る点の座標を代入して選びます（演習6 で練習します）。


### A2　陰関数の極値

出題：2025 (2)、2023 (8)、2022 (8)

例題 A2

例題 A1 の \(\varphi(x)\) の極値をすべて求めよ。

手順 A2

1. \(g_x(x,y)=0\) と \(g(x,y)=0\) を連立して、候補の点を求める。
2. 各点で \(g_y(x,y)\neq 0\) を確かめる。\(g_y(x,y)=0\) の点は候補から除く。
3. \(\varphi'(a)=0\) となる点では次の式が成り立つので、その符号で判定する。正なら極小、負なら極大。

\[ \varphi''(a)=-\frac{g_{xx}(a,b)}{g_y(a,b)} \]

#### 解答

ステップ1　候補を求める

\(g_x(x,y)=2x+y=0\) から \(y=-2x\) です。これを \(g(x,y)=0\) に代入します。

\[ x^2-2x^2+4x^2-3=3x^2-3=0 \]

よって \(x=\pm1\) で、候補は \((1,-2)\) と \((-1,2)\) です。

ステップ2　2次導関数の符号を調べる

\(g_{xx}(x,y)=2\)、\(g_y(x,y)=x+2y\) です。

\[ \varphi''(1)=-\frac{2}{1-4}=\frac23>0,\qquad \varphi''(-1)=-\frac{2}{-1+4}=-\frac23<0 \]

答え

\[ x=1\ \text{で極小値}\ -2,\qquad x=-1\ \text{で極大値}\ 2 \]

注意する点

極値として答えるのは \(y\) の値です。上の短い式は \(\varphi'(a)=0\) の点でだけ使えます。A4 の判定には使えません。

\(g(x,y)\) が3次式の年は、候補が全部は残りません。2023 (8) では、\(x=0\) の候補は原点で \(g_y(0,0)=0\) となるので除きます。2022 (8) では、\(x=0\) に対応する実数の \(y\) がありません。


### A3　ラグランジュの未定乗数法で候補を求める

出題：2025 (3)、2024 (9)、2023 (9)、2022 (9)

例題 A3

\(g(x,y)=x^2+xy+y^2-3\)、\(f(x,y)=x+y\) とし、\(F(x,y,\lambda)=f(x,y)-\lambda g(x,y)\) とおく。次の連立方程式の解 \((x,y,\lambda)\) をすべて求めよ。

\[ F_x(x,y,\lambda)=0,\qquad F_y(x,y,\lambda)=0,\qquad g(x,y)=0 \]

手順 A3

1. \(F_x=0\)、\(F_y=0\) を \(f_x=\lambda g_x\)、\(f_y=\lambda g_y\) の形で書く。
2. 2式から \(\lambda\) を消して、\(x\) と \(y\) の関係式を作る。積の形に因数分解できたら、因数ごとに場合分けする。
3. その関係式を \(g(x,y)=0\) に代入して点を求める。
4. \(\lambda\) を聞かれているときは、元の式に戻して求める。

#### 解答

ステップ1　式を書く

\[ 1=\lambda(2x+y),\qquad 1=\lambda(x+2y) \]

ステップ2　\(\lambda\) を消す

左辺が \(1\) なので \(\lambda\neq0\) です。2式の右辺が等しいので \(2x+y=x+2y\)、つまり \(y=x\) です。

ステップ3　条件に代入する

\[ x^2+x^2+x^2-3=0 \]

よって \(x=\pm1\) です。\(1=3\lambda x\) から \(\lambda=\dfrac{1}{3x}\) と求まります。

答え

\[ (x,y,\lambda)=\left(1,1,\frac13\right),\ \left(-1,-1,-\frac13\right) \]

注意する点

\(\lambda\) で割る前に \(\lambda\neq0\) を確かめます。答えの形が \((x,y)\) だけの年（2025・2024年度）と、\((x,y,\lambda)\) の年（2023・2022年度）があります。

2023 (9) では \((x-y)(x+y-1)=0\)、2022 (9) では \(y(x-1)=0\) となり、2つの場合を両方調べます。片方の因数で割ると、解を落とします。\(f_x(x,y)=0\) となる式があるときは、\(\lambda=0\) の場合も調べます（2020 (4)）。


### A4　条件付き極値の判定

出題：2025 (4)、2024 (10)、2023 (10)、2022 (10)、2021 (4)、2020 (4)

例題 A4

条件 \(x^2+xy+y^2-3=0\) の下で、\(f(x,y)=x+y\) の極値をすべて求めよ。

手順 A4

1. A3 で候補の点を求め、\(g_y\neq0\) を確かめる。
2. \(h(x)=f(x,\varphi(x))\) とおき、\(h''(x)\) を \(\varphi''(x)\) で表す。
3. \(g(x,\varphi(x))=0\) を \(x\) で2回微分して、候補の点での \(\varphi''\) の値を求める。
4. \(h''\) が正なら極小、負なら極大。

#### 解答

ステップ1　1変数の関数に直す

候補は \((1,1)\) と \((-1,-1)\) で、\(g_y\) の値は \(3\) と \(-3\) です。\(h(x)=x+\varphi(x)\) とおくと、\(h''(x)=\varphi''(x)\) です。

ステップ2　条件の式を2回微分する

\(y=\varphi(x)\) として1回微分します。

\[ 2x+y+(x+2y)y'=0 \]

もう1回微分します。

\[ 2+y'+(1+2y')y'+(x+2y)y''=0 \]

\[ 2+2y'+2(y')^2+(x+2y)y''=0 \]

ステップ3　候補の点を代入する

どちらの点でも \(y'=-1\) なので、\(2-2+2=2\) から次の式になります。

\[ y''=-\frac{2}{x+2y} \]

\((1,1)\) では \(y''=-\dfrac23<0\)、\((-1,-1)\) では \(y''=\dfrac23>0\) です。

答え

\[ \text{点}\ (1,1)\ \text{で極大値}\ 2,\qquad \text{点}\ (-1,-1)\ \text{で極小値}\ -2 \]

注意する点

候補が2点あっても、値の大小だけでは極大・極小は決まりません。2025年度 (4) は双曲線の上の問題で、極小値が \(2\)、極大値が \(-2\) でした。必ず \(h''\) の符号で判定します。条件が楕円のように有界な閉曲線なら、最大・最小が必ず存在するので、値の比較で検算できます。

\(f(x,y)=y^2\) のように1次式でないときは、積の微分をして \(h''\) を求めます（2020 (4)）。

\[ h(x)=\{\varphi(x)\}^2,\qquad h''(x)=2\{\varphi'(x)\}^2+2\varphi(x)\varphi''(x) \]

2021 (4) と 2020 (4) は「極大値をとる点をすべて」という問題で、曲線の対称性から2点を答えます。極小になる原点は答えに含めません。


### B1　累次積分で計算する

出題：2025 (7)(8)、2024 (1)(2)、2023 (1)(2)、2022 (1)(2)、2021 (5)(7)、2020 (5)

例題 B1

次の重積分の値を求めよ。

\[ \iint_D (x+2y)\,dxdy,\qquad D:\ x^2\leqq y\leqq x \]

手順 B1

1. \(D\) の図をかき、境界の交点を求める。
2. 先に積分する変数を決め、\(D\) を「\(a\leqq x\leqq b\)、\(\varphi_1(x)\leqq y\leqq\varphi_2(x)\)」の形に書く。\(x\) と \(y\) の役割は逆でもよい。
3. 内側の積分から順に計算する。

#### 解答

ステップ1　範囲を書く

\(x^2=x\) から \(x=0,1\) です。\(D\) は \(0\leqq x\leqq1\)、\(x^2\leqq y\leqq x\) と書けます。

ステップ2　内側を計算する

\[ \int_{x^2}^{x}(x+2y)\,dy=\Bigl[xy+y^2\Bigr]_{y=x^2}^{y=x}=2x^2-x^3-x^4 \]

ステップ3　外側を計算する

\[ \int_0^1(2x^2-x^3-x^4)\,dx=\frac23-\frac14-\frac15=\frac{13}{60} \]

答え

\[ \frac{13}{60} \]

注意する点

外側の積分の端は必ず定数です。\(e^{x^2}\) のように原始関数が初等関数で書けない式が内側に来たら、積分する順番を入れ替えます。\(\min\) や絶対値が付くときは、式が変わる境界で \(D\) を分けます（2020 (5)）。3重積分の累次積分でも、内側から順に計算します（2021 (7)）。


### B2　積分順序の交換

出題：2025 (5)、2023 (5)、2022 (5)、2021 (8)、2020 (8)

例題 B2

連続関数 \(f(x,y)\) に対して、次の等式の空所ア〜ウに入る数値または数式を答えよ。

\[ \int_0^1 dy\int_{y^2}^{2-y}f(x,y)\,dx=\int_0^{ア}dx\int_0^{イ}f(x,y)\,dy+\int_{ア}^{2}dx\int_0^{ウ}f(x,y)\,dy \]

手順 B2

1. 与えられた範囲を不等式で書く。
2. 境界の曲線を \(x=\cdots\) から \(y=\cdots\) に解き直し、交点を求める。
3. 図をかいて、\(x\) を固定したときの \(y\) の下端と上端を読む。
4. 上端または下端の式が変わる \(x\) で積分を分ける。

#### 解答

ステップ1　範囲を不等式で書く

\[ 0\leqq y\leqq1,\qquad y^2\leqq x\leqq 2-y \]

ステップ2　\(y\) について解く

\(x\geqq y^2\) は \(y\leqq\sqrt x\)、\(x\leqq2-y\) は \(y\leqq2-x\) です。2つの曲線は \(x=1\)、\(y=1\) で交わります。

ステップ3　\(x\) を固定して \(y\) の範囲を読む

\(0\leqq x\leqq1\) では \(0\leqq y\leqq\sqrt x\)、\(1\leqq x\leqq2\) では \(0\leqq y\leqq2-x\) です。

答え

\[ ア=1,\qquad イ=\sqrt x,\qquad ウ=2-x \]

注意する点

\(y=x^2\) を \(x\) について解くと \(x=\pm\sqrt y\) です。どちらの枝かを図で確かめます。\(y\leqq\sqrt x\) を \(x\geqq y^2\) と直せるのは \(y\geqq0\) のときだけです。\(y<0\) では \(x\geqq0\) がそのまま残ります（2023 (5)）。

\(0\leqq x\leqq\pi\) で \(y\leqq\sin x\) を \(x\) について解くと、次の範囲になります（2020 (8)）。

\[ \operatorname{Sin}^{-1}y\leqq x\leqq\pi-\operatorname{Sin}^{-1}y \]

検算には \(f(x,y)=1\) を入れて、両辺の面積が等しいことを見ます。この例題ではどちらも \(\dfrac76\) です。


### B3　1次式による変数変換

出題：2025 (9)、2024 (4)、2023 (3)、2022 (4)、2021 (9)(10)、2020 (6)

例題 B3

次の重積分の値を求めよ。

\[ \iint_D\frac{(x+y)^2}{1+(x-y)^2}\,dxdy,\qquad D:\ 0\leqq x+y\leqq1,\ 0\leqq x-y\leqq1 \]

手順 B3

1. 範囲や被積分関数に繰り返し出てくる1次式を \(u,v\) とおく。
2. \(\dfrac{\partial(u,v)}{\partial(x,y)}\) を計算し、その逆数を \(\dfrac{\partial(x,y)}{\partial(u,v)}\) とする。
3. \(D\) を \(u,v\) の範囲に書き直す。
4. ヤコビアンの絶対値を掛けて積分する。

#### 解答

ステップ1　変数変換する

\(u=x+y\)、\(v=x-y\) とおきます。

\[ \frac{\partial(u,v)}{\partial(x,y)}=\begin{vmatrix}1&1\\1&-1\end{vmatrix}=-2,\qquad \frac{\partial(x,y)}{\partial(u,v)}=-\frac12 \]

ステップ2　積分する

範囲は \(0\leqq u\leqq1\)、\(0\leqq v\leqq1\) です。

\[ \iint_D\frac{(x+y)^2}{1+(x-y)^2}\,dxdy=\frac12\int_0^1u^2\,du\int_0^1\frac{dv}{1+v^2}=\frac12\cdot\frac13\cdot\frac{\pi}{4} \]

答え

\[ \frac{\pi}{24} \]

注意する点

ヤコビアンそのものを聞かれたら符号を付けて答え、積分では絶対値を使います（2021 (9) の答えは \(-\dfrac12\)）。\(v\) の範囲に \(u\) が残るときは、\(v\) を先に積分します（2024 (4)、2023 (3)、2022 (4)）。

被積分関数の絶対値は、ヤコビアンの絶対値とは別に、範囲を分けて外します（2020 (6)）。\((u+v)e^{uv}\) のような和は、項ごとに積分しやすい変数から計算します（2021 (10)）。


### B4　極座標への変換

出題：2024 (3)(5)、2023 (4)、2022 (3)、2021 (6)、2020 (7)(9)

例題 B4

次の重積分の値を求めよ。

\[ \iint_D x\,dxdy,\qquad D:\ x^2+y^2\leqq2x,\ y\geqq0 \]

手順 B4

1. \(x=r\cos\theta\)、\(y=r\sin\theta\) を範囲の式に代入する。
2. \(r\) の範囲を求める。円が原点を通るときは、\(r\) の上端が \(\theta\) の式になる。
3. \(\theta\) の範囲は、\(r\) の下端が上端以下になる条件と、\(x,y\) の符号の条件から決める。
4. \(dxdy=r\,drd\theta\) として積分する。

#### 解答

ステップ1　範囲を直す

\(x^2+y^2\leqq2x\) は \(r^2\leqq2r\cos\theta\)、つまり \(0\leqq r\leqq2\cos\theta\) です。\(y\geqq0\) と \(\cos\theta\geqq0\) から \(0\leqq\theta\leqq\dfrac{\pi}{2}\) です。

ステップ2　積分する

\[ \iint_Dx\,dxdy=\int_0^{\pi/2}d\theta\int_0^{2\cos\theta}r\cos\theta\cdot r\,dr=\frac83\int_0^{\pi/2}\cos^4\theta\,d\theta \]

\[ \int_0^{\pi/2}\cos^4\theta\,d\theta=\frac34\cdot\frac12\cdot\frac{\pi}{2}=\frac{3\pi}{16} \]

答え

\[ \frac83\cdot\frac{3\pi}{16}=\frac{\pi}{2} \]

注意する点

\(dxdy\) を \(drd\theta\) と書いて \(r\) を落とさないようにします。2024 (5) では、この \(r\) がそのまま空所になりました。

\(\theta\) の範囲は、\(x+y\leqq0\) のような条件にも対応できるようにします。2023 (4) では \(\cos\theta+\sin\theta\leqq0\) から \(\dfrac{3\pi}{4}\leqq\theta\leqq\dfrac{7\pi}{4}\) です。\(r\) の積分では、\(s=r^2\) とおく置換（2021 (6)）と部分積分（2022 (3)）が出ています。


### B5　球座標による3重積分

出題：2025 (10)、2022 (6)、2020 (10)

例題 B5

次の3重積分の値を求めよ。

\[ \iiint_V z\,dxdydz,\qquad V:\ x^2+y^2+z^2\leqq1,\ z\geqq0 \]

手順 B5

1. 次のようにおく。\(\theta\) は \(z\) 軸の正の向きから測る角である。

\[ x=r\sin\theta\cos\varphi,\qquad y=r\sin\theta\sin\varphi,\qquad z=r\cos\theta \]

2. ヤコビアンは \(r^2\sin\theta\) である。
3. 全体なら \(0\leqq\theta\leqq\pi\)、\(0\leqq\varphi\leqq2\pi\)。\(z\geqq0\) や \(x\geqq0\) の条件で範囲を減らす。
4. 変数ごとの積に分けて計算する。

#### 解答

ステップ1　範囲を直す

\(z\geqq0\) から \(0\leqq\theta\leqq\dfrac{\pi}{2}\) です。\(r\) と \(\varphi\) は \(0\leqq r\leqq1\)、\(0\leqq\varphi\leqq2\pi\) です。

ステップ2　積分する

\[ \iiint_Vz\,dxdydz=\int_0^{2\pi}d\varphi\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta\int_0^1r^3\,dr=2\pi\cdot\frac12\cdot\frac14 \]

答え

\[ \frac{\pi}{4} \]

注意する点

\(z\leqq0\) のときの \(\theta\) は \(\dfrac{\pi}{2}\leqq\theta\leqq\pi\) です（2022 (6)）。\(x\geqq0\) は \(\cos\varphi\geqq0\) なので、\(-\dfrac{\pi}{2}\leqq\varphi\leqq\dfrac{\pi}{2}\) です（2020 (10)）。\(\sin\theta\) を落とさないようにします。


### B6　指定された変換の空所を埋める

出題：2025 (6)、2024 (6)、2023 (6)

例題 B6

重積分

\[ I=\iint_D e^{\frac{y}{x+y}}\,dxdy,\qquad D:\ x\geqq0,\ y\geqq0,\ 0<x+y\leqq1 \]

を、変数変換 \(x+y=s\)、\(y=st\) を使って計算する。ヤコビアン \(\dfrac{\partial(x,y)}{\partial(s,t)}\)、\(t\) の範囲、\(I\) の値を求めよ。

手順 B6

1. もとの変数を新しい変数で表す。
2. ヤコビアンを計算する。
3. もとの不等式に代入し、新しい変数の範囲を求める。
4. 被積分関数も書き直し、ヤコビアンの絶対値を掛けて積分する。

#### 解答

ステップ1　\(x,y\) を \(s,t\) で表す

\[ x=s-st=s(1-t),\qquad y=st \]

ステップ2　ヤコビアンを計算する

\[ \frac{\partial(x,y)}{\partial(s,t)}=\begin{vmatrix}1-t&-s\\t&s\end{vmatrix}=s(1-t)+st=s \]

ステップ3　範囲を求める

\(s>0\) なので、\(x\geqq0\) は \(t\leqq1\)、\(y\geqq0\) は \(t\geqq0\) です。

ステップ4　積分する

\(\dfrac{y}{x+y}=t\) です。

\[ I=\int_0^1s\,ds\int_0^1e^t\,dt=\frac12(e-1) \]

答え

\[ \frac{\partial(x,y)}{\partial(s,t)}=s,\qquad 0\leqq t\leqq1,\qquad I=\frac{e-1}{2} \]

注意する点

新しい変数がもとの変数の式で与えられ、逆に解きにくいときは、\(\dfrac{\partial(s,t,u)}{\partial(x,y,z)}\) を計算して逆数をとります（2023 (6)）。\(s=x\)、\(t=xy\)、\(u=xyz\) のように順に解けるときは、三角行列になるので対角成分の積で求まります（2024 (6)）。


### C1　像の次元と文字の条件

出題：2025 (11)、2023 (11)(13)、2022 (11)(12)、2021 (11)(12)、2020 (11)

例題 C1

\(a,b\) を実数とし、線形写像 \(f:\mathbb R^4\to\mathbb R^3\) を \(f(\boldsymbol x)=A\boldsymbol x\) で定める。\(\dim(\operatorname{Im}f)=3\) となるための \(a,b\) の条件を求めよ。

\[ A=\begin{bmatrix}1&2&0&1\\2&5&1&4\\1&1&a&b\end{bmatrix} \]

手順 C1

1. \(A\) を行基本変形で階段行列にする。文字を含む行は最後まで残す。
2. \(\dim(\operatorname{Im}f)=\operatorname{rank}A\)、\(\dim(\operatorname{Ker}f)=n-\operatorname{rank}A\) を使う。\(n\) は列の数である。
3. 文字を含む行が零行になるかどうかで条件を書く。文字を含む行が2つ残ったら、両方が零行になる条件を連立する。

#### 解答

ステップ1　第1列を掃き出す（②−2×①、③−①）

\[ \begin{bmatrix}1&2&0&1\\0&1&1&2\\0&-1&a&b-1\end{bmatrix} \]

ステップ2　第2列を掃き出す（③＋②）

\[ \begin{bmatrix}1&2&0&1\\0&1&1&2\\0&0&a+1&b+1\end{bmatrix} \]

ステップ3　階数が3になる条件を読む

第3行が零行でなければ階数は3です。

答え

\[ a\neq-1\ \text{または}\ b\neq-1 \]

注意する点

「かつ」と「または」を取り違えないようにします。階数が2になる条件は「\(a=-1\) かつ \(b=-1\)」で、その否定が上の答えです。

2023 (11) は \(4\times3\) 行列で、文字を含む行が2つ残りました。2021 (11) の「核と像の次元が等しい」は、次元公式から階数が \(4\div2=2\) という条件です。正方行列で \(\dim(\operatorname{Ker}f)\neq0\) を聞かれたら、\(\det A=0\) を解きます（2020 (11)）。


### C2　核の基底

出題：2025 (12)、2024 (12)、2023 (12)、2022 (13)、2020 (12)

例題 C2

例題 C1 で \(a=-1\)、\(b\neq-1\) とする。\(\operatorname{Ker}f\) の基底を1組求めよ。ただし、成分がすべて整数のものを選ぶこと。

手順 C2

1. \(A\) を簡約行列まで変形する。
2. 主成分のない列の変数を任意の数とおく。
3. 残りの変数をその数で表し、ベクトルの1次結合の形に書く。
4. 分数があれば分母を払って整数にする。

#### 解答

ステップ1　簡約行列にする

\(b+1\neq0\) なので第3行を \(b+1\) で割り、第4列を掃き出します。続けて ①−2×② を行います。

\[ \begin{bmatrix}1&2&0&1\\0&1&1&2\\0&0&0&b+1\end{bmatrix}\to\begin{bmatrix}1&2&0&0\\0&1&1&0\\0&0&0&1\end{bmatrix}\to\begin{bmatrix}1&0&-2&0\\0&1&1&0\\0&0&0&1\end{bmatrix} \]

ステップ2　解を書く

\(x_3=c\) とおくと、\(x_1=2c\)、\(x_2=-c\)、\(x_4=0\) です。

答え

\[ \left(\begin{bmatrix}2\\-1\\1\\0\end{bmatrix}\right) \]

注意する点

求めたベクトルを \(A\) に掛けて \(\boldsymbol0\) になることを確かめます。答えには基底のベクトルを書き、「\(c\) は任意」の形のままにはしません。


### C3　像に入る条件、像を零空間で表す

出題：2025 (13)、2024 (11)(13)、2021 (13)、2020 (13)

例題 C3

例題 C1 で \(a=b=-1\) とする。

(1) \({}^t(1,k,2)\in\operatorname{Im}f\) となる \(k\) の値を求めよ。

(2) \(\operatorname{Im}f=N(B)\) をみたす \(1\times3\) 行列 \(B\) の簡約行列を求めよ。

手順 C3

1. 右辺を文字 \({}^t(p,q,r)\) にして、\([A\mid\boldsymbol b]\) を行基本変形する。
2. 左側が零行になった行の右側を \(0\) とおく。これが \(\operatorname{Im}f\) に入る条件である。
3. その条件の係数を並べた行列が \(B\) である。先頭の成分を1にして簡約行列にする。

#### 解答

ステップ1　右辺を文字にして変形する（②−2×①、③−①、③＋②）

\[ \left[\begin{array}{rrrr|r}1&2&0&1&p\\2&5&1&4&q\\1&1&-1&-1&r\end{array}\right]\to\left[\begin{array}{rrrr|r}1&2&0&1&p\\0&1&1&2&q-2p\\0&0&0&0&-3p+q+r\end{array}\right] \]

ステップ2　条件を読む

\({}^t(p,q,r)\in\operatorname{Im}f\) は \(-3p+q+r=0\) と同値です。

ステップ3　それぞれに答える

(1) は \(-3+k+2=0\) から \(k=1\) です。(2) は \(B=\begin{bmatrix}-3&1&1\end{bmatrix}\) とでき、\(-3\) で割ります。

答え

\[ k=1,\qquad \begin{bmatrix}1&-\dfrac13&-\dfrac13\end{bmatrix} \]

注意する点

「簡約行列を求めよ」とあるときは、先頭の成分を1にするところまで行います。\(\dim(\operatorname{Im}g\cap\operatorname{Ker}f)\) を聞かれたら、\(\operatorname{Im}g\) の基底を並べた行列 \(G\) を使い、\(AG\boldsymbol c=\boldsymbol0\) の解空間の次元を求めます（2024 (13)）。

前の小問の条件が次の小問にも付くかどうかは、問題文で確かめます。2024 (13) には「(11) の条件を満たすとき」という指定がなく、答えは (11) で除いた \(\alpha=3\) のほうでした。


### D1　標準基底に関する表現行列

出題：2025 (14)、2023 (16)

例題 D1

\(\mathbb R^3\) の基底 \(\mathcal A=(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)\) を次で定める。

\[ \boldsymbol a_1=\begin{bmatrix}1\\1\\0\end{bmatrix},\qquad \boldsymbol a_2=\begin{bmatrix}0\\1\\1\end{bmatrix},\qquad \boldsymbol a_3=\begin{bmatrix}0\\0\\1\end{bmatrix} \]

線形変換 \(f:\mathbb R^3\to\mathbb R^3\) を次で定めるとき、標準基底に関する \(f\) の表現行列 \(F\) を求めよ。

\[ f(\boldsymbol a_1)=\begin{bmatrix}1\\2\\1\end{bmatrix},\qquad f(\boldsymbol a_2)=\begin{bmatrix}0\\1\\1\end{bmatrix},\qquad f(\boldsymbol a_3)=\begin{bmatrix}1\\0\\1\end{bmatrix} \]

手順 D1

1. \(f(\boldsymbol x)\) が \(x_1,x_2,x_3\) の式で与えられていれば、係数を並べるだけでよい。
2. 基底の像が与えられているときは、次の式を立てる。

\[ F\,[\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3]=[f(\boldsymbol a_1)\ f(\boldsymbol a_2)\ f(\boldsymbol a_3)] \]

3. 右から \([\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3]^{-1}\) を掛ける。

#### 解答

ステップ1　\(\boldsymbol e_1,\boldsymbol e_2,\boldsymbol e_3\) を基底で表す

\[ \boldsymbol e_3=\boldsymbol a_3,\qquad \boldsymbol e_2=\boldsymbol a_2-\boldsymbol a_3,\qquad \boldsymbol e_1=\boldsymbol a_1-\boldsymbol a_2+\boldsymbol a_3 \]

これは逆行列を求めることと同じです。

\[ \begin{bmatrix}1&0&0\\1&1&0\\0&1&1\end{bmatrix}^{-1}=\begin{bmatrix}1&0&0\\-1&1&0\\1&-1&1\end{bmatrix} \]

ステップ2　掛ける

\[ F=\begin{bmatrix}1&0&1\\2&1&0\\1&1&1\end{bmatrix}\begin{bmatrix}1&0&0\\-1&1&0\\1&-1&1\end{bmatrix} \]

答え

\[ F=\begin{bmatrix}2&-1&1\\1&1&0\\1&0&1\end{bmatrix} \]

注意する点

逆行列は右から掛けます。\(F\boldsymbol a_1=f(\boldsymbol a_1)\) が成り立つことで検算します。


### D2　基底変換行列と座標

出題：2025 (16)、2024 (16)、2023 (15)、2022 (15)(16)、2020 (19)

例題 D2

\(\mathcal A\) を例題 D1 の基底とし、\(\mathcal B=(\boldsymbol b_1,\boldsymbol b_2,\boldsymbol b_3)\) を次で定める。\(\mathcal A\) から \(\mathcal B\) への基底変換行列 \(P\) を求めよ。

\[ \boldsymbol b_1=\begin{bmatrix}1\\2\\1\end{bmatrix},\qquad \boldsymbol b_2=\begin{bmatrix}1\\1\\1\end{bmatrix},\qquad \boldsymbol b_3=\begin{bmatrix}0\\1\\2\end{bmatrix} \]

手順 D2

1. 「\(\mathcal A\) から \(\mathcal B\) への」なら次の式を書く。

\[ [\boldsymbol b_1\ \boldsymbol b_2\ \boldsymbol b_3]=[\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3]P \]

2. 次の拡大係数行列を行基本変形し、左側を単位行列にする。右側が \(P\) である。

\[ [\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3\mid\boldsymbol b_1\ \boldsymbol b_2\ \boldsymbol b_3] \]

#### 解答

ステップ1　拡大係数行列を作り、変形する（②−①、③−②）

\[ \left[\begin{array}{rrr|rrr}1&0&0&1&1&0\\1&1&0&2&1&1\\0&1&1&1&1&2\end{array}\right]\to\left[\begin{array}{rrr|rrr}1&0&0&1&1&0\\0&1&0&1&0&1\\0&1&1&1&1&2\end{array}\right]\to\left[\begin{array}{rrr|rrr}1&0&0&1&1&0\\0&1&0&1&0&1\\0&0&1&0&1&1\end{array}\right] \]

答え

\[ P=\begin{bmatrix}1&1&0\\1&0&1\\0&1&1\end{bmatrix} \]

注意する点

左に置くのは「から」の側の基底です。標準基底への変換行列は \([\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3]^{-1}\) になります（2025 (16)）。座標の関係は \([\boldsymbol v]_{\mathcal A}=P\,[\boldsymbol v]_{\mathcal B}\) で、向きが逆に見えることに注意します。


### D3　与えられた基底に関する表現行列

出題：2025 (17)、2024 (14)、2023 (17)、2021 (18)(19)、2020 (17)(18)

例題 D3

例題 D1 の \(f\) について、基底 \(\mathcal A\) に関する表現行列 \(R\) を求めよ。

手順 D3

1. 出発側の基底の像を順に計算する。
2. 到着側の基底の1次結合で表す。
3. 係数を縦に並べて列にする。

同じことを行列で書くと、\([\text{到着側の基底}\mid\text{像}]\) の左側を単位行列にする計算になる。

#### 解答

ステップ1　\(\mathcal A\) を左、像を右に並べて変形する（②−①、③−②）

\[ \left[\begin{array}{rrr|rrr}1&0&0&1&0&1\\1&1&0&2&1&0\\0&1&1&1&1&1\end{array}\right]\to\left[\begin{array}{rrr|rrr}1&0&0&1&0&1\\0&1&0&1&1&-1\\0&1&1&1&1&1\end{array}\right]\to\left[\begin{array}{rrr|rrr}1&0&0&1&0&1\\0&1&0&1&1&-1\\0&0&1&0&0&2\end{array}\right] \]

答え

\[ R=\begin{bmatrix}1&0&1\\1&1&-1\\0&0&2\end{bmatrix} \]

注意する点

係数は横ではなく縦に並べます。\(R\) の第1列は \(f(\boldsymbol a_1)=\boldsymbol a_1+\boldsymbol a_2\) を表しています。

2025年度は、\(f\) を部分空間 \(V=\langle\boldsymbol a_1,\boldsymbol a_2\rangle\) に制限した \(g:V\to\mathbb R^3\) が出ました。列にするのは \(V\) の基底の像だけなので、表現行列は \(3\times2\) です（2025 (17)）。写像が内積の式で与えられた年もありますが、基底の像を計算して並べることは同じです（2020 (17)(18)）。


### D4　部分空間の基底と、基底を替えたときの表現行列

出題：2025 (15)、2024 (15)(17)、2023 (14)、2022 (14)(17)、2021 (20)、2020 (20)

例題 D4

\(\boldsymbol c_1={}^t(1,2,1)\)、\(\boldsymbol c_2={}^t(0,1,1)\)、\(W=\langle\boldsymbol c_1,\boldsymbol c_2\rangle\)、\(\mathcal C=(\boldsymbol c_1,\boldsymbol c_2)\) とし、線形写像 \(f:\mathbb R^3\to W\) を次で定める。

\[ f(\boldsymbol x)=(x_1+x_2)\boldsymbol c_1+(x_2-x_3)\boldsymbol c_2 \]

(1) 例題 D1 の基底 \(\mathcal A\) と \(\mathcal C\) に関する \(f\) の表現行列を求めよ。

(2) \(\boldsymbol d_1={}^t(1,3,2)\)、\(\boldsymbol d_2={}^t(1,4,k)\) について、\(\mathcal D=(\boldsymbol d_1,\boldsymbol d_2)\) が \(W\) の基底になる \(k\) の値を求めよ。

(3) (2) の \(k\) に対し、\(\mathcal A,\mathcal D\) に関する \(f\) の表現行列を求めよ。

手順 D4

1. 部分空間 \(W\) の基底になるのは、ベクトルが \(W\) に入り、個数が \(\dim W\) に等しく、1次独立のときである。
2. \([\boldsymbol c_1\ \boldsymbol c_2\mid\boldsymbol d_1\ \boldsymbol d_2]\) を変形し、零行の右側を \(0\) とおく。残りの行が基底変換行列 \(P\) になる。
3. 到着側の基底を \(\mathcal C\) から \(\mathcal D\) に替えると、表現行列は左から \(P^{-1}\) を掛けたものになる。

#### 解答

ステップ1　(1) 像の係数を縦に並べる

\(\boldsymbol a_1={}^t(1,1,0)\) では \(x_1+x_2=2\)、\(x_2-x_3=1\) です。同じように \(\boldsymbol a_2\) は \(1,0\)、\(\boldsymbol a_3\) は \(0,-1\) です。

\[ \begin{bmatrix}2&1&0\\1&0&-1\end{bmatrix} \]

ステップ2　(2) 拡大係数行列を変形する（②−2×①、③−①、③−②）

\[ \left[\begin{array}{rr|rr}1&0&1&1\\2&1&3&4\\1&1&2&k\end{array}\right]\to\left[\begin{array}{rr|rr}1&0&1&1\\0&1&1&2\\0&0&0&k-3\end{array}\right] \]

\(\boldsymbol d_2\in W\) となるのは \(k=3\) のときです。\(\boldsymbol d_1,\boldsymbol d_2\) は1次独立なので、このとき基底になります。

ステップ3　(3) \(P^{-1}\) を左から掛ける

\[ P=\begin{bmatrix}1&1\\1&2\end{bmatrix},\qquad P^{-1}=\begin{bmatrix}2&-1\\-1&1\end{bmatrix} \]

\[ P^{-1}\begin{bmatrix}2&1&0\\1&0&-1\end{bmatrix}=\begin{bmatrix}3&2&1\\-1&-1&-1\end{bmatrix} \]

答え

\[ (1)\ \begin{bmatrix}2&1&0\\1&0&-1\end{bmatrix},\qquad (2)\ k=3,\qquad (3)\ \begin{bmatrix}3&2&1\\-1&-1&-1\end{bmatrix} \]

注意する点

表現行列の大きさは「到着側の次元 × 出発側の次元」です。\(W\) が \(\mathbb R^3\) の2次元部分空間なら、行の数は3ではなく2です。

\(\mathbb R^3\) の3本のベクトルが基底になる条件は、並べた行列の行列式が \(0\) でないことです（2023 (14)）。

\(V=\langle\boldsymbol a_1,\boldsymbol a_2\rangle\) からの写像 \(g\) の像の次元は、\(g(\boldsymbol a_1),g(\boldsymbol a_2)\) の1次独立な本数です（2025 (15)）。

出発側の基底も替えるときは、右から基底変換行列を掛けて \(Q^{-1}RP\) とします（2021 (20)、2020 (20)）。


### E1　固有値を求める

出題：2025 (18)、2024 (18)、2023 (18)、2022 (18)、2021 (14)、2020 (14)

例題 E1

次の行列 \(A\) の固有値をすべて求めよ。

\[ A=\begin{bmatrix}1&1&-1\\-1&3&-1\\-1&1&1\end{bmatrix} \]

手順 E1

1. \(\det(\lambda E-A)\) を書く。
2. 行や列を足し引きして、共通因数をくくり出す。
3. 因数分解した式から固有値を読む。

#### 解答

ステップ1　固有多項式を書く

\[ \det(\lambda E-A)=\begin{vmatrix}\lambda-1&-1&1\\1&\lambda-3&1\\1&-1&\lambda-1\end{vmatrix} \]

ステップ2　共通因数を作る（①−③）

第1行は \((\lambda-2,\ 0,\ 2-\lambda)\) になるので、\(\lambda-2\) をくくり出します。

\[ (\lambda-2)\begin{vmatrix}1&0&-1\\1&\lambda-3&1\\1&-1&\lambda-1\end{vmatrix} \]

ステップ3　第1行で展開する

\[ (\lambda-2)\bigl\{(\lambda-3)(\lambda-1)+1-(-1-(\lambda-3))\bigr\}=(\lambda-2)(\lambda^2-3\lambda+2) \]

\[ \det(\lambda E-A)=(\lambda-1)(\lambda-2)^2 \]

答え

\[ 1,\ 2 \]

注意する点

固有値の和は対角成分の和に等しいので検算できます。重複度も含めて \(1+2+2=5\)、対角成分の和も \(1+3+1=5\) です。


### E2　固有空間の基底

出題：2025 (19)、2024 (19)、2023 (19)、2022 (19)、2021 (15)、2020 (15)

例題 E2

例題 E1 の \(A\) について、各固有値に対する固有空間の基底を1組ずつ求めよ。

手順 E2

1. \(A-\lambda E\) に固有値を代入する。
2. 簡約行列にして、\((A-\lambda E)\boldsymbol x=\boldsymbol0\) を C2 と同じ手順で解く。

#### 解答

ステップ1　固有値1（②−③、③−①のあと行を整理）

\[ A-E=\begin{bmatrix}0&1&-1\\-1&2&-1\\-1&1&0\end{bmatrix}\to\begin{bmatrix}1&0&-1\\0&1&-1\\0&0&0\end{bmatrix} \]

\(x_1=x_2=x_3\) なので、基底は \(\left(\begin{bmatrix}1\\1\\1\end{bmatrix}\right)\) です。

ステップ2　固有値2

\[ A-2E=\begin{bmatrix}-1&1&-1\\-1&1&-1\\-1&1&-1\end{bmatrix}\to\begin{bmatrix}1&-1&1\\0&0&0\\0&0&0\end{bmatrix} \]

\(x_1=x_2-x_3\) なので、基底は次の2つです。

答え

\[ \text{固有値}1:\left(\begin{bmatrix}1\\1\\1\end{bmatrix}\right),\qquad \text{固有値}2:\left(\begin{bmatrix}1\\1\\0\end{bmatrix},\begin{bmatrix}-1\\0\\1\end{bmatrix}\right) \]

注意する点

簡約行列の階数が3になったら、固有値か計算が誤っています。固有ベクトルは \(A\) を掛けて \(\lambda\) 倍になることで検算します。「最大の」「最小の」固有値のどちらを聞かれているかも確かめます。


### E3　対角化できるかどうかの判定

出題：2025 (20)、2021 (16)、2020 (16)

例題 E3

\(k\) を実数とする。次の行列 \(B\) が対角化可能であるための \(k\) の条件を求めよ。

\[ B=\begin{bmatrix}1&k-2&2\\0&1&2\\0&0&3\end{bmatrix} \]

手順 E3

1. 固有値と重複度を求める。
2. 重複度が2以上の固有値だけ、固有空間の次元 \(n-\operatorname{rank}(B-\lambda E)\) を求める。
3. すべての固有値で次元と重複度が等しければ対角化可能である。

#### 解答

ステップ1　固有値を求める

上三角行列なので、固有値は対角成分の \(1,1,3\) です。\(1\) の重複度は2です。

ステップ2　固有値1の固有空間を調べる

\[ B-E=\begin{bmatrix}0&k-2&2\\0&0&2\\0&0&2\end{bmatrix}\to\begin{bmatrix}0&k-2&0\\0&0&1\\0&0&0\end{bmatrix} \]

固有空間の次元が2になるのは、階数が1のとき、つまり \(k-2=0\) のときです。

答え

\[ k=2 \]

注意する点

固有値がすべて異なれば、調べなくても対角化可能です。重複度1の固有値は、固有空間の次元が必ず1なので確認は不要です。対角化したあとの \(P^{-1}M^2P\) は、固有値を2乗して並べたものです（2025 (20)）。


### E4　行列の \(n\) 乗、極限、微分方程式

出題：2024 (20)、2023 (20)、2022 (20)、2021 (17)

例題 E4

例題 E1 の \(A\) について答えよ。ただし \(n\) は自然数とする。

(1) \(A^n\) の \((1,2)\) 成分を求めよ。

(2) \(\displaystyle\lim_{n\to\infty}2^{-n}A^n\) を求めよ。

(3) \(\boldsymbol x'(t)=A\boldsymbol x(t)\)、\(\boldsymbol x(0)={}^t(1,2,3)\) をみたす \(\boldsymbol x(t)\) の第1成分 \(x_1(t)\) を求めよ。

手順 E4

1. 固有ベクトルを並べて \(P\) を作り、\(P^{-1}AP=D\) とする。
2. \(A^n=PD^nP^{-1}\) を計算する。\((i,j)\) 成分だけなら、\(\boldsymbol e_j\) を固有ベクトルの1次結合で書き、\(A^n\) を掛けて第 \(i\) 成分を読んでもよい。
3. 微分方程式は、初期ベクトルを固有ベクトルの1次結合で表し、各項に \(e^{\lambda t}\) を掛ける。

#### 解答

ステップ1　\(P\) と \(P^{-1}\) を求める

\[ P=\begin{bmatrix}1&1&-1\\1&1&0\\1&0&1\end{bmatrix},\qquad P^{-1}=\begin{bmatrix}1&-1&1\\-1&2&-1\\-1&1&0\end{bmatrix},\qquad D=\begin{bmatrix}1&0&0\\0&2&0\\0&0&2\end{bmatrix} \]

ステップ2　(1) 第1行と第2列だけを使う

\(P\) の第1行は \((1,1,-1)\)、\(P^{-1}\) の第2列は \({}^t(-1,2,1)\) です。

\[ 1\cdot1\cdot(-1)+1\cdot2^n\cdot2+(-1)\cdot2^n\cdot1=2^n-1 \]

ステップ3　(2) \(2^{-n}D^n\) の極限をとる

\(2^{-n}D^n\) は対角成分が \(0,1,1\) の行列に近づきます。

\[ P\begin{bmatrix}0&0&0\\0&1&0\\0&0&1\end{bmatrix}P^{-1}=\begin{bmatrix}0&1&-1\\-1&2&-1\\-1&1&0\end{bmatrix} \]

ステップ4　(3) 初期ベクトルを分解する

\(P^{-1}\,{}^t(1,2,3)={}^t(2,0,1)\) なので、次のように表せます。

\[ \begin{bmatrix}1\\2\\3\end{bmatrix}=2\begin{bmatrix}1\\1\\1\end{bmatrix}+\begin{bmatrix}-1\\0\\1\end{bmatrix} \]

\[ \boldsymbol x(t)=2e^{t}\begin{bmatrix}1\\1\\1\end{bmatrix}+e^{2t}\begin{bmatrix}-1\\0\\1\end{bmatrix} \]

答え

\[ (1)\ 2^n-1,\qquad (2)\ \begin{bmatrix}0&1&-1\\-1&2&-1\\-1&1&0\end{bmatrix},\qquad (3)\ x_1(t)=2e^t-e^{2t} \]

注意する点

(1) は \(n=1\) を代入して \(A\) の成分と比べます。(3) は \(t=0\) を代入して初期値と比べます。

(1) は \(P^{-1}\) を求めずに次のようにも計算できます。\(A^n\) の第2列は \(A^n\boldsymbol e_2\) です。

\[ \boldsymbol e_2=\begin{bmatrix}0\\1\\0\end{bmatrix}=-\begin{bmatrix}1\\1\\1\end{bmatrix}+2\begin{bmatrix}1\\1\\0\end{bmatrix}+\begin{bmatrix}-1\\0\\1\end{bmatrix} \]

\[ A^n\boldsymbol e_2=-\begin{bmatrix}1\\1\\1\end{bmatrix}+2^n\left(2\begin{bmatrix}1\\1\\0\end{bmatrix}+\begin{bmatrix}-1\\0\\1\end{bmatrix}\right) \]

第1成分は \(-1+2^n(2-1)=2^n-1\) です。


## 公式集

### 陰関数と条件付き極値

\(g(x,y)=0\)、\(g_y(a,b)\neq0\) のとき、点 \((a,b)\) の近くで \(y=\varphi(x)\) と表せます。

\[ \varphi'(x)=-\frac{g_x(x,y)}{g_y(x,y)} \]

\[ \varphi'(a)=0\ \text{のとき}\quad \varphi''(a)=-\frac{g_{xx}(a,b)}{g_y(a,b)} \]

一般の点では、\(g(x,\varphi(x))=0\) を2回微分した次の式から \(\varphi''\) を求めます。

\[ g_{xx}+2g_{xy}\varphi'+g_{yy}(\varphi')^2+g_y\varphi''=0 \]

\(h(x)=f(x,\varphi(x))\) について、候補の点では \(h'=0\) です。\(f(x,y)=px+qy\)（\(p,q\) は定数）なら、2次導関数は次の式です。

\[ h''(x)=q\,\varphi''(x) \]

\(F(x,y,\lambda)=f(x,y)-\lambda g(x,y)\) とおくとき、条件付き極値の候補は次の式の解です。

\[ F_x(x,y,\lambda)=0,\qquad F_y(x,y,\lambda)=0,\qquad g(x,y)=0 \]

### 重積分と変数変換

\(D:\ a\leqq x\leqq b,\ \varphi_1(x)\leqq y\leqq\varphi_2(x)\) のとき

\[ \iint_Df(x,y)\,dxdy=\int_a^bdx\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,dy \]

変数変換で \(D\) が \(E\) に対応するとき

\[ \iint_Df(x,y)\,dxdy=\iint_Ef(x(u,v),y(u,v))\left|\frac{\partial(x,y)}{\partial(u,v)}\right|dudv \]

\[ \frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}x_u&x_v\\y_u&y_v\end{vmatrix}=\left(\frac{\partial(u,v)}{\partial(x,y)}\right)^{-1} \]

| 変換 | 式 | 体積要素 |
|---|---|---|
| 極座標 | \(x=r\cos\theta,\ y=r\sin\theta\) | \(dxdy=r\,drd\theta\) |
| 球座標 | \(x=r\sin\theta\cos\varphi,\ y=r\sin\theta\sin\varphi,\ z=r\cos\theta\) | \(dxdydz=r^2\sin\theta\,drd\theta d\varphi\) |

### よく使う1変数の積分

\[ \int\frac{dx}{a^2+x^2}=\frac1a\operatorname{Tan}^{-1}\frac xa,\qquad \int\frac{dx}{\sqrt{a^2-x^2}}=\operatorname{Sin}^{-1}\frac xa\qquad(a>0) \]

\[ \int\frac{x}{1+x^2}\,dx=\frac12\log(1+x^2),\qquad \int\log x\,dx=x\log x-x \]

\[ \int x\cos x\,dx=x\sin x+\cos x,\qquad \int x\sin x\,dx=-x\cos x+\sin x \]

\[ \int_0^{\pi/2}\sin^2\theta\,d\theta=\frac{\pi}{4},\qquad \int_0^{\pi/2}\sin^3\theta\,d\theta=\frac23,\qquad \int_0^{\pi/2}\sin^4\theta\,d\theta=\frac{3\pi}{16} \]

最後の3つは \(\sin\) を \(\cos\) に替えても同じ値です。

\(r\) の積分では次の形がよく出ます。

\[ \int r\sqrt{a^2-r^2}\,dr=-\frac13(a^2-r^2)^{\frac32},\qquad \int\frac{r}{1+r^2}\,dr=\frac12\log(1+r^2) \]

\[ \int\frac{r^2}{1+r^2}\,dr=r-\operatorname{Tan}^{-1}r,\qquad \int\frac{r^2}{1+r^3}\,dr=\frac13\log(1+r^3) \]

\[ \int r\log r\,dr=\frac{r^2}{2}\log r-\frac{r^2}{4},\qquad \int xe^{x^2}\,dx=\frac12e^{x^2} \]

\(\theta\) の範囲が \(\dfrac{\pi}{2}\) の倍数で終わらないときは、次の式で次数を下げます。

\[ \cos^2\theta=\frac{1+\cos2\theta}{2},\qquad \sin^2\theta=\frac{1-\cos2\theta}{2},\qquad \sin\theta\cos\theta=\frac{\sin2\theta}{2} \]

### 線形写像、核と像

\(A\) を \(m\times n\) 行列、\(f(\boldsymbol x)=A\boldsymbol x\) とします。

\[ \dim(\operatorname{Im}f)=\operatorname{rank}A,\qquad \dim(\operatorname{Ker}f)=n-\operatorname{rank}A \]

\[ f\ \text{が単射}\iff\operatorname{rank}A=n,\qquad f\ \text{が全射}\iff\operatorname{rank}A=m \]

\[ \boldsymbol b\in\operatorname{Im}f\iff\operatorname{rank}[A\mid\boldsymbol b]=\operatorname{rank}A \]

\(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3\in\mathbb R^3\) については次が成り立ちます。

\[ (\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)\ \text{が基底}\iff\det[\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3]\neq0 \]

### 基底変換と表現行列

基底を並べた行列も同じ記号 \(\mathcal A,\mathcal B\) で書くと、次のように計算できます。

| 求めるもの | 定義の式 | 計算 |
|---|---|---|
| \(\mathcal A\) から \(\mathcal B\) への基底変換行列 \(P\) | \([\boldsymbol b_1\cdots\boldsymbol b_n]=[\boldsymbol a_1\cdots\boldsymbol a_n]P\) | \([\mathcal A\mid\mathcal B]\to[E\mid P]\) |
| \(\mathcal A,\mathcal B\) に関する \(f\) の表現行列 \(R\) | \([f(\boldsymbol a_1)\cdots f(\boldsymbol a_n)]=[\boldsymbol b_1\cdots\boldsymbol b_m]R\) | \([\mathcal B\mid f(\mathcal A)]\to[E\mid R]\) |

\[ [\boldsymbol v]_{\mathcal A}=P[\boldsymbol v]_{\mathcal B},\qquad [f(\boldsymbol v)]_{\mathcal B}=R[\boldsymbol v]_{\mathcal A} \]

出発側の基底変換行列を \(P\)、到着側の基底変換行列を \(Q\) とすると、新しい表現行列は次の式です。

\[ R'=Q^{-1}RP \]

線形変換で両側に同じ基底を使うなら \(R'=P^{-1}RP\) です。

### 固有値と対角化

\[ \det(\lambda E-A)=0,\qquad V_\lambda=N(A-\lambda E) \]

\[ P=[\boldsymbol p_1\cdots\boldsymbol p_n]\ \text{（固有ベクトル）}\ \Rightarrow\ P^{-1}AP=D \]

\[ A^n=PD^nP^{-1} \]

\(\boldsymbol x(0)=c_1\boldsymbol p_1+\cdots+c_n\boldsymbol p_n\) のとき、\(\boldsymbol x'(t)=A\boldsymbol x(t)\) の解は次の式です。

\[ \boldsymbol x(t)=c_1e^{\lambda_1t}\boldsymbol p_1+\cdots+c_ne^{\lambda_nt}\boldsymbol p_n \]


## 番号別の演習

35問あります。かっこの中は対応する項目です。

### 陰関数、条件付き極値

### 演習 1（A1・A2）

\(g(x,y)=x^2-2xy+2y^2-4\) とし、\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) とする。

(1) \(\varphi'(x)\) を \(x,y\) の有理式で表せ。 (2) 点 \((2,0)\) における接線の方程式を求めよ。 (3) \(\varphi(x)\) の極値をすべて求めよ。

#### 解答

(1) \(g_x(x,y)=2x-2y\)、\(g_y(x,y)=-2x+4y\) です。

\[ \varphi'(x)=-\frac{2x-2y}{-2x+4y}=\frac{x-y}{x-2y} \]

(2) 点 \((2,0)\) での傾きは \(1\) なので \(y=x-2\) です。

(3) \(g_x(x,y)=0\) から \(y=x\) です。条件に代入すると \(x^2=4\) で、候補は \((2,2)\) と \((-2,-2)\) です。

\[ \varphi''(a)=-\frac{2}{4y-2x}=-\frac{1}{2y-x} \]

\((2,2)\) で \(-\dfrac12\)、\((-2,-2)\) で \(\dfrac12\) です。

答え

\[ (1)\ \frac{x-y}{x-2y},\quad (2)\ y=x-2,\quad (3)\ x=2\ \text{で極大値}\ 2,\ x=-2\ \text{で極小値}\ -2 \]


### 演習 2（A3・A4）

演習1の条件 \(g(x,y)=0\) の下で、\(f(x,y)=x-2y\) の極値をすべて求めよ。

#### 解答

\[ 1=\lambda(2x-2y),\qquad -2=\lambda(-2x+4y) \]

第1式の \(-2\) 倍と第2式の右辺が等しいので \(-4x+4y=-2x+4y\)、つまり \(x=0\) です。条件に代入して \(y=\pm\sqrt2\) です。

\(h(x)=x-2\varphi(x)\) とおくと \(h''(x)=-2\varphi''(x)\) です。条件の式を2回微分します。

\[ 2-4y'+4(y')^2+(4y-2x)y''=0 \]

どちらの点でも \(y'=\dfrac{x-y}{x-2y}=\dfrac12\) なので、\(1+4y\,y''=0\) です。

\[ h''=-2y''=\frac{1}{2y} \]

\(y=\sqrt2\) で正、\(y=-\sqrt2\) で負です。

答え

\[ \text{点}\ (0,\sqrt2)\ \text{で極小値}\ -2\sqrt2,\qquad \text{点}\ (0,-\sqrt2)\ \text{で極大値}\ 2\sqrt2 \]


### 演習 3（A3・A4）

条件 \(x^2+4y^2=8\) の下で、\(f(x,y)=xy\) の極値をすべて求めよ。

#### 解答

\(g(x,y)=x^2+4y^2-8\) とおきます。

\[ y=2\lambda x,\qquad x=8\lambda y \]

2式から \(y=16\lambda^2y\) です。\(y=0\) なら \(x=0\) となり条件に反するので、\(\lambda=\pm\dfrac14\) です。このとき \(x=\pm2y\) で、\(8y^2=8\) から \(y=\pm1\) です。

候補は \((\pm2,\pm1)\) の4点で、\(f\) の値は \(2\) か \(-2\) です。楕円は有界な閉曲線なので、最大値と最小値をとる点が存在します。候補での値はこの2つだけなので、値が \(2\) の点は最大、\(-2\) の点は最小で、どちらも極値です。

答え

\[ \text{点}\ (2,1),(-2,-1)\ \text{で極大値}\ 2,\qquad \text{点}\ (2,-1),(-2,1)\ \text{で極小値}\ -2 \]


### 演習 4（A1）

\(g(x,y)=x^3+y^3-2xy\) とし、点 \((1,1)\) のまわりで \(g(x,y)=0\) から定まる陰関数を \(y=\varphi(x)\) とする。

(1) \(\varphi''(1)\) を求めよ。 (2) 次の極限値を求めよ。

\[ \lim_{x\to1}\frac{\varphi(x)-1+(x-1)}{(x-1)^2} \]

#### 解答

(1) 1回微分した式は次のとおりで、点 \((1,1)\) では \(y'=-1\) です。

\[ 3x^2-2y+(3y^2-2x)y'=0 \]

もう1回微分します。

\[ 6x-4y'+6y(y')^2+(3y^2-2x)y''=0 \]

\((1,1)\) と \(y'=-1\) を代入すると \(6+4+6+y''=0\) です。

(2) テイラーの定理を使います。

\[ \varphi(x)=1-(x-1)-8(x-1)^2+o((x-1)^2)\qquad(x\to1) \]

答え

\[ (1)\ -16,\qquad (2)\ -8 \]


### 演習 5（A2・A3・A4）

\(g(x,y)=x^3+y^3-6xy\) とし、\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) とする。

(1) \(\varphi(x)\) の極値をすべて求めよ。 (2) 条件 \(g(x,y)=0\) の下で、\(f(x,y)=x+y\) を考える。\(F(x,y,\lambda)=f(x,y)-\lambda g(x,y)\) とおくとき、\(F_x=F_y=0\)、\(g(x,y)=0\) の解 \((x,y,\lambda)\) をすべて求めよ。 (3) (2) で求めた点で、\(f(x,y)\) が極大値と極小値のどちらをとるか答えよ。

#### 解答

(1) \(g_x(x,y)=3x^2-6y=0\) から \(y=\dfrac{x^2}{2}\) です。条件に代入します。

\[ x^3+\frac{x^6}{8}-3x^3=\frac{x^3}{8}(x^3-16)=0 \]

\(x=0\) のとき点は \((0,0)\) で、\(g_y(0,0)=0\) なので除きます。残るのは \(x=2\sqrt[3]2\)、\(y=2\sqrt[3]4\) です。

\(y^2=\dfrac{x^4}{4}=4x\) なので、\(g_y=3y^2-6x=6x\) です。\(g_{xx}=6x\) と合わせて次の値になります。

\[ \varphi''=-\frac{6x}{6x}=-1<0 \]

(2) 連立する式は次の2つです。

\[ 1=3\lambda(x^2-2y),\qquad 1=3\lambda(y^2-2x) \]

\(\lambda\neq0\) なので \(x^2-2y=y^2-2x\)、つまり次の式です。

\[ (x-y)(x+y+2)=0 \]

\(x+y=-2\) のとき、\(x^3+y^3=(x+y)^3-3xy(x+y)=-8+6xy\) なので \(g(x,y)=-8\neq0\) となり、解はありません。

\(y=x\) のとき、\(2x^3-6x^2=0\) から \(x=0,3\) です。\(x=y=0\) は \(1=0\) となるので解ではありません。\(x=y=3\) では \(1=9\lambda\) です。

(3) 条件の式を1回微分して3で割り、もう1回微分します。

\[ x^2-2y+(y^2-2x)y'=0 \]

\[ 2x-4y'+2y(y')^2+(y^2-2x)y''=0 \]

\((3,3)\) では \(y'=-1\) なので \(6+4+6+3y''=0\) です。\(h(x)=x+\varphi(x)\) とおくと、次のように負になります。

\[ h''(3)=y''=-\frac{16}{3}<0 \]

答え

\[ (1)\ x=2\sqrt[3]2\ \text{で極大値}\ 2\sqrt[3]4,\qquad (2)\ \left(3,3,\frac19\right) \]

\[ (3)\ \text{点}\ (3,3)\ \text{で極大値}\ 6 \]


### 演習 6（A1・A4）

\(g(x,y)=x^2+y^2-2y\) とし、点 \((0,0)\) のまわりで \(g(x,y)=0\) から定まる陰関数を \(y=\varphi(x)\) とする。

(1) \(\varphi(x)\) を、分子が \(x\) の多項式で、分母にだけ根号がある形で表せ。 (2) 次の極限値を求めよ。

\[ \lim_{x\to0}\frac{\varphi(x)}{1-\cos2x} \]

(3) 条件 \(g(x,y)=0\) の下で、\(f(x,y)=y^2\) が極大値をとる点と、その極大値をすべて求めよ。

#### 解答

(1) \(y^2-2y+x^2=0\) を \(y\) について解くと \(y=1\pm\sqrt{1-x^2}\) です。\(\varphi(0)=0\) なので、符号はマイナスです。分子と分母に \(1+\sqrt{1-x^2}\) を掛けます。

\[ \varphi(x)=1-\sqrt{1-x^2}=\frac{1-(1-x^2)}{1+\sqrt{1-x^2}}=\frac{x^2}{1+\sqrt{1-x^2}} \]

(2) (1) の分母は \(x\to0\) で \(2\) に近づくので、次のように表せます。

\[ \varphi(x)=\frac{x^2}{2}+o(x^2),\qquad 1-\cos2x=2x^2+o(x^2)\qquad(x\to0) \]

(3) \(0=2\lambda x\)、\(2y=\lambda(2y-2)\) を解きます。\(\lambda=0\) なら \(y=0\) で、点は \((0,0)\) です。\(\lambda\neq0\) なら \(x=0\) で、\(y=0,2\) です。

\((0,0)\) では \(f(0,0)=0\) で、\(y^2\geqq0\) なので極小です。

\((0,2)\) の近くの陰関数を \(y=\psi(x)\) とします。\(\psi'(0)=0\) で、\(\psi''(0)=-\dfrac{g_{xx}(0,2)}{g_y(0,2)}=-1\) です。\(h(x)=\{\psi(x)\}^2\) とおきます。

\[ h''(0)=2\{\psi'(0)\}^2+2\psi(0)\psi''(0)=-4<0 \]

答え

\[ (1)\ \frac{x^2}{1+\sqrt{1-x^2}},\qquad (2)\ \frac14,\qquad (3)\ \text{点}\ (0,2)\ \text{で極大値}\ 4 \]


### 重積分

### 演習 7（B1）

次の重積分の値を求めよ。

\[ \iint_Dx\sin(x+y)\,dxdy,\qquad D:\ x\geqq0,\ y\geqq0,\ x+y\leqq\pi \]

#### 解答

\(D\) は \(0\leqq x\leqq\pi\)、\(0\leqq y\leqq\pi-x\) です。

\[ \int_0^{\pi}dx\int_0^{\pi-x}x\sin(x+y)\,dy=\int_0^{\pi}x\Bigl[-\cos(x+y)\Bigr]_{y=0}^{y=\pi-x}dx=\int_0^{\pi}x(1+\cos x)\,dx \]

\[ =\left[\frac{x^2}{2}+x\sin x+\cos x\right]_0^{\pi}=\frac{\pi^2}{2}-2 \]

答え

\[ \frac{\pi^2}{2}-2 \]


### 演習 8（B1・B2）

次の重積分の値を求めよ。

\[ \iint_De^{x^2}\,dxdy,\qquad D:\ 0\leqq y\leqq x\leqq1 \]

#### 解答

\(e^{x^2}\) を \(x\) で先に積分することは初等関数ではできないので、\(y\) を先に積分します。

\[ \int_0^1dx\int_0^xe^{x^2}\,dy=\int_0^1xe^{x^2}\,dx=\left[\frac12e^{x^2}\right]_0^1 \]

答え

\[ \frac{e-1}{2} \]


### 演習 9（B2）

次の等式の空所ア〜エに入る数値または数式を答えよ。

\[ \int_{-1}^2dx\int_{x^2}^{x+2}f(x,y)\,dy=\int_0^{ア}dy\int_{イ}^{ウ}f(x,y)\,dx+\int_{ア}^4dy\int_{エ}^{ウ}f(x,y)\,dx \]

#### 解答

\(y=x^2\) と \(y=x+2\) は \((-1,1)\) と \((2,4)\) で交わります。\(y\) を固定すると、右端は放物線の右側の枝 \(x=\sqrt y\) です。左端は、\(0\leqq y\leqq1\) では放物線の左側の枝 \(x=-\sqrt y\)、\(1\leqq y\leqq4\) では直線 \(x=y-2\) です。

答え

\[ ア=1,\qquad イ=-\sqrt y,\qquad ウ=\sqrt y,\qquad エ=y-2 \]


### 演習 10（B3）

次の重積分の値を求めよ。

\[ \iint_D(2x+y)\cos(x-y)\,dxdy,\qquad D:\ 0\leqq2x+y\leqq3,\ |x-y|\leqq\frac{\pi}{2} \]

#### 解答

\(u=2x+y\)、\(v=x-y\) とおくと、\(\dfrac{\partial(u,v)}{\partial(x,y)}=-3\) です。

\[ \frac13\int_0^3u\,du\int_{-\pi/2}^{\pi/2}\cos v\,dv=\frac13\cdot\frac92\cdot2 \]

答え

\[ 3 \]


### 演習 11（B3）

次の重積分の値を求めよ。

\[ \iint_D(x^2-y^2)\,dxdy,\qquad D:\ 0\leqq x-y\leqq1,\ (x-y)^2\leqq x+y\leqq1 \]

#### 解答

\(u=x-y\)、\(v=x+y\) とおくと、\(\dfrac{\partial(u,v)}{\partial(x,y)}=2\) です。範囲は \(0\leqq u\leqq1\)、\(u^2\leqq v\leqq1\) で、\(v\) を先に積分します。

\[ \frac12\int_0^1du\int_{u^2}^1uv\,dv=\frac14\int_0^1(u-u^5)\,du=\frac14\left(\frac12-\frac16\right) \]

答え

\[ \frac1{12} \]


### 演習 12（B4）

次の重積分の値を求めよ。

\[ \iint_D\frac{dxdy}{1+x^2+y^2},\qquad D:\ 1\leqq x^2+y^2\leqq3,\ y\geqq|x| \]

#### 解答

\(y\geqq|x|\) は \(\dfrac{\pi}{4}\leqq\theta\leqq\dfrac{3\pi}{4}\) です。

\[ \int_{\pi/4}^{3\pi/4}d\theta\int_1^{\sqrt3}\frac{r}{1+r^2}\,dr=\frac{\pi}{2}\left[\frac12\log(1+r^2)\right]_1^{\sqrt3}=\frac{\pi}{4}(\log4-\log2) \]

答え

\[ \frac{\pi}{4}\log2 \]


### 演習 13（B4）

次の重積分について、極座標での \(r,\theta\) の範囲と、値を求めよ。

\[ \iint_D\frac{dxdy}{\sqrt{x^2+y^2}},\qquad D:\ 1\leqq x^2+y^2\leqq2y,\ x\geqq0 \]

#### 解答

\(x^2+y^2\leqq2y\) は \(r\leqq2\sin\theta\) なので、\(1\leqq r\leqq2\sin\theta\) です。このような \(r\) があるのは \(\sin\theta\geqq\dfrac12\) のときで、\(x\geqq0\) と合わせて \(\dfrac{\pi}{6}\leqq\theta\leqq\dfrac{\pi}{2}\) です。

\[ \int_{\pi/6}^{\pi/2}d\theta\int_1^{2\sin\theta}\frac1r\cdot r\,dr=\int_{\pi/6}^{\pi/2}(2\sin\theta-1)\,d\theta=\sqrt3-\frac{\pi}{3} \]

答え

\[ 1\leqq r\leqq2\sin\theta,\qquad \frac{\pi}{6}\leqq\theta\leqq\frac{\pi}{2},\qquad \sqrt3-\frac{\pi}{3} \]


### 演習 14（B1）

次の3重積分の値を求めよ。

\[ \iiint_Vy\,dxdydz,\qquad V:\ x\geqq0,\ y\geqq0,\ z\geqq0,\ x+y+z\leqq1 \]

#### 解答

\(y\) を最後に積分します。\(y\) を固定した断面は \(x+z\leqq1-y\) の三角形で、その面積は \(\dfrac{(1-y)^2}{2}\) です。

\[ \int_0^1y\cdot\frac{(1-y)^2}{2}\,dy=\frac12\left(\frac12-\frac23+\frac14\right) \]

答え

\[ \frac1{24} \]


### 演習 15（B5）

次の立体の体積を求めよ。

\[ V:\ x^2+y^2+z^2\leqq4,\ z\geqq\sqrt{x^2+y^2} \]

#### 解答

球座標で \(z\geqq\sqrt{x^2+y^2}\) は \(\cos\theta\geqq\sin\theta\)、つまり \(0\leqq\theta\leqq\dfrac{\pi}{4}\) です。

\[ \int_0^{2\pi}d\varphi\int_0^{\pi/4}\sin\theta\,d\theta\int_0^2r^2\,dr=2\pi\left(1-\frac{\sqrt2}{2}\right)\cdot\frac83 \]

答え

\[ \frac{8\pi}{3}(2-\sqrt2) \]


### 演習 16（B6）

\(V:\ 0\leqq x\leqq x+y\leqq x+y+z\leqq1\) とする。変数変換 \(s=x\)、\(t=x+y\)、\(u=x+y+z\) について、\(\dfrac{\partial(x,y,z)}{\partial(s,t,u)}\) と次の値を求めよ。

\[ I=\iiint_V(x+y+z)\,dxdydz \]

#### 解答

\(x=s\)、\(y=t-s\)、\(z=u-t\) です。

\[ \frac{\partial(x,y,z)}{\partial(s,t,u)}=\begin{vmatrix}1&0&0\\-1&1&0\\0&-1&1\end{vmatrix}=1 \]

範囲は \(0\leqq s\leqq t\leqq u\leqq1\) です。

\[ I=\int_0^1u\,du\int_0^udt\int_0^tds=\int_0^1u\cdot\frac{u^2}{2}\,du \]

答え

\[ \frac{\partial(x,y,z)}{\partial(s,t,u)}=1,\qquad I=\frac18 \]


### 演習 17（B1）

次の重積分の値を求めよ。

\[ \iint_D|y-x^2|\,dxdy,\qquad D:\ 0\leqq x\leqq1,\ 0\leqq y\leqq1 \]

#### 解答

\(y=x^2\) で \(D\) を分けます。\(0\leqq y\leqq x^2\) では \(x^2-y\)、\(x^2\leqq y\leqq1\) では \(y-x^2\) を積分します。

\[ \int_0^{x^2}(x^2-y)\,dy=\frac{x^4}{2},\qquad \int_{x^2}^1(y-x^2)\,dy=\frac{(1-x^2)^2}{2} \]

\[ \int_0^1\left\{\frac{x^4}{2}+\frac{(1-x^2)^2}{2}\right\}dx=\frac1{10}+\frac4{15} \]

答え

\[ \frac{11}{30} \]


### 演習 18（B2）

次の等式の空所ア〜ウに入る数値または数式を答えよ。

\[ \int_0^{\pi}dx\int_0^{\sin x}f(x,y)\,dy=\int_0^{ア}dy\int_{イ}^{ウ}f(x,y)\,dx \]

#### 解答

\(y\) は \(0\) から \(\sin x\) の最大値 \(1\) まで動きます。\(y\) を固定すると、\(\sin x\geqq y\) となる \(x\) は、\(x=\dfrac{\pi}{2}\) について対称な範囲です。左端は \(\operatorname{Sin}^{-1}y\)、右端は \(\pi-\operatorname{Sin}^{-1}y\) です。

答え

\[ ア=1,\qquad イ=\operatorname{Sin}^{-1}y,\qquad ウ=\pi-\operatorname{Sin}^{-1}y \]


### 演習 19（B3）

変数変換 \(u=x+y\)、\(v=x-y\) を使って、次の重積分の値を求めよ。

\[ \iint_D|x|\,dxdy,\qquad D:\ |x+y|\leqq1,\ |x-y|\leqq1 \]

#### 解答

\(x=\dfrac{u+v}{2}\) で、ヤコビアン \(\dfrac{\partial(x,y)}{\partial(u,v)}\) は \(-\dfrac12\) です。

\[ \iint_D|x|\,dxdy=\frac12\int_{-1}^1du\int_{-1}^1\frac{|u+v|}{2}\,dv \]

\(v=-u\) で範囲を分けて絶対値を外します。

\[ \int_{-1}^{-u}(-u-v)\,dv+\int_{-u}^1(u+v)\,dv=\frac{(1-u)^2}{2}+\frac{(1+u)^2}{2}=1+u^2 \]

\[ \frac14\int_{-1}^1(1+u^2)\,du=\frac14\cdot\frac83 \]

答え

\[ \frac23 \]


### 演習 20（B4）

次の重積分の値を求めよ。

\[ (1)\ \iint_D\sqrt{4-x^2-y^2}\,dxdy,\qquad D:\ x^2+y^2\leqq4,\ x+\sqrt3y\geqq0 \]

\[ (2)\ \iint_Ddxdy,\qquad D:\ (x-1)^2+(y-1)^2\leqq2,\ x\geqq0,\ y\geqq0 \]

#### 解答

(1) \(r\) の範囲は \(0\leqq r\leqq2\) です。もう1つの条件から \(\theta\) の範囲を求めます。

\[ \cos\theta+\sqrt3\sin\theta=2\sin\left(\theta+\frac{\pi}{6}\right)\geqq0 \]

\[ -\frac{\pi}{6}\leqq\theta\leqq\frac{5\pi}{6} \]

\[ \int_{-\pi/6}^{5\pi/6}d\theta\int_0^2r\sqrt{4-r^2}\,dr=\pi\left[-\frac13(4-r^2)^{\frac32}\right]_0^2=\pi\cdot\frac83 \]

(2) 円の式を展開すると \(x^2+y^2\leqq2x+2y\) なので、次の範囲になります。

\[ 0\leqq r\leqq2(\cos\theta+\sin\theta),\qquad 0\leqq\theta\leqq\frac{\pi}{2} \]

\[ \int_0^{\pi/2}d\theta\int_0^{2(\cos\theta+\sin\theta)}r\,dr=\int_0^{\pi/2}2(1+\sin2\theta)\,d\theta=\Bigl[2\theta-\cos2\theta\Bigr]_0^{\pi/2} \]

答え

\[ (1)\ \frac{8\pi}{3},\qquad (2)\ \pi+2 \]


### 演習 21（B6）

次の3重積分を、変数変換 \(s=x\)、\(t=\dfrac yx\)、\(u=\dfrac zy\) を使って計算する。\(\dfrac{\partial(x,y,z)}{\partial(s,t,u)}\) を \(s,t,u\) の式で表し、\(I\) の値を求めよ。

\[ I=\iiint_V\frac{z}{xy}\,dxdydz,\qquad V:\ 1\leqq x\leqq2,\ 1\leqq\frac yx\leqq2,\ 1\leqq\frac zy\leqq2 \]

#### 解答

\(x=s\)、\(y=st\)、\(z=stu\) です。三角行列なので、行列式は対角成分の積です。

\[ \frac{\partial(x,y,z)}{\partial(s,t,u)}=\begin{vmatrix}1&0&0\\t&s&0\\tu&su&st\end{vmatrix}=s^2t \]

\(\dfrac{z}{xy}=\dfrac us\) なので、ヤコビアンを掛けると \(stu\) です。

\[ I=\int_1^2s\,ds\int_1^2t\,dt\int_1^2u\,du=\left(\frac32\right)^3 \]

答え

\[ \frac{\partial(x,y,z)}{\partial(s,t,u)}=s^2t,\qquad I=\frac{27}{8} \]


### 核と像

### 演習 22（C1・C2・C3）

次の行列 \(A\) が定める線形写像 \(f(\boldsymbol x)=A\boldsymbol x\) について答えよ。

\[ A=\begin{bmatrix}1&-1&2&3\\2&-1&5&4\\-1&3&0&-7\end{bmatrix} \]

(1) \(\dim(\operatorname{Im}f)\) を求めよ。 (2) \(\operatorname{Ker}f\) の基底を1組求めよ。 (3) \(\operatorname{Im}f=N(B)\) をみたす \(1\times3\) 行列 \(B\) の簡約行列を求めよ。

#### 解答

右辺を \({}^t(p,q,r)\) として、②−2×①、③＋①、③−2×② を行います。

\[ \left[\begin{array}{rrrr|r}1&-1&2&3&p\\2&-1&5&4&q\\-1&3&0&-7&r\end{array}\right]\to\left[\begin{array}{rrrr|r}1&-1&2&3&p\\0&1&1&-2&q-2p\\0&0&0&0&5p-2q+r\end{array}\right] \]

階数は2です。①＋② で左側は次の簡約行列になります。

\[ \begin{bmatrix}1&0&3&1\\0&1&1&-2\\0&0&0&0\end{bmatrix} \]

\(x_3=c\)、\(x_4=d\) とおくと \(x_1=-3c-d\)、\(x_2=-c+2d\) です。(3) は \(5p-2q+r=0\) の係数を並べて5で割ります。

答え

\[ (1)\ 2,\qquad (2)\ \left(\begin{bmatrix}-3\\-1\\1\\0\end{bmatrix},\begin{bmatrix}-1\\2\\0\\1\end{bmatrix}\right),\qquad (3)\ \begin{bmatrix}1&-\dfrac25&\dfrac15\end{bmatrix} \]


### 演習 23（C1・C2）

次の行列 \(A\) が定める線形変換 \(f\) について、\(\dim(\operatorname{Ker}f)\neq0\) となる \(a\) の値をすべて求めよ。また、そのうち最小の \(a\) に対する \(\operatorname{Ker}f\) の基底を1組求めよ。

\[ A=\begin{bmatrix}1&1&a\\1&a&1\\a&1&1\end{bmatrix} \]

#### 解答

正方行列なので、\(\dim(\operatorname{Ker}f)\neq0\) は \(\det A=0\) と同値です。

\[ \det A=-(a-1)^2(a+2) \]

よって \(a=1,-2\) です。\(a=-2\) のとき、行基本変形すると次の行列になります。

\[ \begin{bmatrix}1&1&-2\\1&-2&1\\-2&1&1\end{bmatrix}\to\begin{bmatrix}1&0&-1\\0&1&-1\\0&0&0\end{bmatrix} \]

答え

\[ a=1,\,-2,\qquad \left(\begin{bmatrix}1\\1\\1\end{bmatrix}\right) \]


### 演習 24（C3）

\(\beta\) を実数とし、\(f(\boldsymbol x)=A\boldsymbol x\)、\(g(\boldsymbol x)=G\boldsymbol x\) とする。\(\dim(\operatorname{Im}g\cap\operatorname{Ker}f)=2\) となる \(\beta\) の値を求めよ。

\[ A=\begin{bmatrix}1&1&1&0\\0&1&2&1\end{bmatrix},\qquad G=\begin{bmatrix}1&\beta\\-2&0\\1&1\\0&-2\end{bmatrix} \]

#### 解答

\(G\) の2列は1次独立なので、\(\operatorname{Im}g\) の基底です。したがって、求める次元は \(AG\boldsymbol c=\boldsymbol0\) の解空間の次元に等しくなります。

\[ AG=\begin{bmatrix}0&\beta+1\\0&0\end{bmatrix} \]

解空間が2次元になるのは \(AG\) が零行列のときです。

答え

\[ \beta=-1 \]


### 演習 25（C1・C2）

\(a,b\) を実数とし、\(f:\mathbb R^3\to\mathbb R^4\) を \(f(\boldsymbol x)=A\boldsymbol x\) で定める。

\[ A=\begin{bmatrix}1&1&a\\0&1&b\\2&1&3\\-1&1&-3\end{bmatrix} \]

(1) \(\dim(\operatorname{Im}f)=2\) となる \(a,b\) の値を求めよ。 (2) (1) のとき、\(\operatorname{Ker}f\) の基底を1組求めよ。 (3) \(\dim(\operatorname{Im}f)=3\) となるための \(a,b\) の条件を求めよ。

#### 解答

③−2×①、④＋① のあと、③＋②、④−2×② を行います。

\[ \begin{bmatrix}1&1&a\\0&1&b\\2&1&3\\-1&1&-3\end{bmatrix}\to\begin{bmatrix}1&1&a\\0&1&b\\0&-1&3-2a\\0&2&a-3\end{bmatrix}\to\begin{bmatrix}1&1&a\\0&1&b\\0&0&3-2a+b\\0&0&a-3-2b\end{bmatrix} \]

(1) 第3行と第4行がどちらも零行になることが条件です。

\[ 3-2a+b=0,\qquad a-3-2b=0 \]

第1式から \(b=2a-3\) で、第2式に代入すると \(3-3a=0\) です。

(2) \(a=1\)、\(b=-1\) のとき、第1行は \(x_1+x_2+x_3=0\)、第2行は \(x_2-x_3=0\) です。\(x_3=1\) とおきます。

(3) 階数は2以上3以下なので、(1) の否定です。

答え

\[ (1)\ a=1,\ b=-1,\qquad (2)\ \left(\begin{bmatrix}-2\\1\\1\end{bmatrix}\right),\qquad (3)\ a\neq1\ \text{または}\ b\neq-1 \]


### 表現行列、基底変換

### 演習 26（D1・D3）

\(\boldsymbol a_1={}^t(1,1,1)\)、\(\boldsymbol a_2={}^t(0,1,1)\)、\(\boldsymbol a_3={}^t(0,0,1)\) とし、\(\mathcal A=(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)\) とする。線形変換 \(f\) を次で定める。

\[ f(\boldsymbol a_1)=\begin{bmatrix}2\\0\\1\end{bmatrix},\qquad f(\boldsymbol a_2)=\begin{bmatrix}1\\1\\0\end{bmatrix},\qquad f(\boldsymbol a_3)=\begin{bmatrix}0\\1\\1\end{bmatrix} \]

(1) 標準基底に関する \(f\) の表現行列を求めよ。 (2) 基底 \(\mathcal A\) に関する \(f\) の表現行列を求めよ。

#### 解答

逆行列を求めます。

\[ \begin{bmatrix}1&0&0\\1&1&0\\1&1&1\end{bmatrix}^{-1}=\begin{bmatrix}1&0&0\\-1&1&0\\0&-1&1\end{bmatrix} \]

(1) は右から、(2) は左から掛けます。

\[ \begin{bmatrix}2&1&0\\0&1&1\\1&0&1\end{bmatrix}\begin{bmatrix}1&0&0\\-1&1&0\\0&-1&1\end{bmatrix}=\begin{bmatrix}1&1&0\\-1&0&1\\1&-1&1\end{bmatrix} \]

\[ \begin{bmatrix}1&0&0\\-1&1&0\\0&-1&1\end{bmatrix}\begin{bmatrix}2&1&0\\0&1&1\\1&0&1\end{bmatrix}=\begin{bmatrix}2&1&0\\-2&0&1\\1&-1&0\end{bmatrix} \]

答え

\[ (1)\ \begin{bmatrix}1&1&0\\-1&0&1\\1&-1&1\end{bmatrix},\qquad (2)\ \begin{bmatrix}2&1&0\\-2&0&1\\1&-1&0\end{bmatrix} \]


### 演習 27（D2）

\(\mathbb R^2\) の基底 \(\mathcal A,\mathcal B\) を次で定める。

\[ \mathcal A=\left(\begin{bmatrix}1\\2\end{bmatrix},\begin{bmatrix}1\\3\end{bmatrix}\right),\qquad \mathcal B=\left(\begin{bmatrix}3\\7\end{bmatrix},\begin{bmatrix}2\\5\end{bmatrix}\right) \]

(1) \(\mathcal A\) から \(\mathcal B\) への基底変換行列 \(P\) を求めよ。 (2) \([\boldsymbol v]_{\mathcal B}={}^t(1,-1)\) のとき、\([\boldsymbol v]_{\mathcal A}\) を求めよ。

#### 解答

②−2×①、①−② を行います。

\[ \left[\begin{array}{rr|rr}1&1&3&2\\2&3&7&5\end{array}\right]\to\left[\begin{array}{rr|rr}1&1&3&2\\0&1&1&1\end{array}\right]\to\left[\begin{array}{rr|rr}1&0&2&1\\0&1&1&1\end{array}\right] \]

(2) は \([\boldsymbol v]_{\mathcal A}=P[\boldsymbol v]_{\mathcal B}\) です。どちらの基底で計算しても \(\boldsymbol v={}^t(1,2)\) になります。

答え

\[ (1)\ \begin{bmatrix}2&1\\1&1\end{bmatrix},\qquad (2)\ \begin{bmatrix}1\\0\end{bmatrix} \]


### 演習 28（D3・D4）

\(\mathbb R^3\) の部分空間 \(V\) とその基底 \(\mathcal A,\mathcal B\)、線形変換 \(g:V\to V\) を次で定める。

\[ V=\{\boldsymbol x\in\mathbb R^3\mid x_1+x_2+x_3=0\},\qquad g(\boldsymbol x)=\begin{bmatrix}x_2\\x_3\\x_1\end{bmatrix} \]

\[ \mathcal A=\left(\begin{bmatrix}1\\-1\\0\end{bmatrix},\begin{bmatrix}0\\1\\-1\end{bmatrix}\right),\qquad \mathcal B=\left(\begin{bmatrix}1\\0\\-1\end{bmatrix},\begin{bmatrix}1\\1\\-2\end{bmatrix}\right) \]

(1) \(\mathcal A\) に関する \(g\) の表現行列を求めよ。 (2) \(\mathcal A\) から \(\mathcal B\) への基底変換行列を求めよ。 (3) \(\mathcal B\) に関する \(g\) の表現行列を求めよ。

#### 解答

\(\mathcal A\) の基底を順に \(\boldsymbol a_1,\boldsymbol a_2\) とします。

\[ g(\boldsymbol a_1)=\begin{bmatrix}-1\\0\\1\end{bmatrix}=-\boldsymbol a_1-\boldsymbol a_2,\qquad g(\boldsymbol a_2)=\begin{bmatrix}1\\-1\\0\end{bmatrix}=\boldsymbol a_1 \]

\(\mathcal B\) の基底は順に \(\boldsymbol a_1+\boldsymbol a_2\)、\(\boldsymbol a_1+2\boldsymbol a_2\) です。(3) は \(P^{-1}RP\) を計算します。

\[ \begin{bmatrix}2&-1\\-1&1\end{bmatrix}\begin{bmatrix}-1&1\\-1&0\end{bmatrix}\begin{bmatrix}1&1\\1&2\end{bmatrix}=\begin{bmatrix}1&3\\-1&-2\end{bmatrix} \]

答え

\[ (1)\ \begin{bmatrix}-1&1\\-1&0\end{bmatrix},\qquad (2)\ \begin{bmatrix}1&1\\1&2\end{bmatrix},\qquad (3)\ \begin{bmatrix}1&3\\-1&-2\end{bmatrix} \]


### 演習 29（D2・D3・D4）

\(\boldsymbol a_1={}^t(1,0,1)\)、\(\boldsymbol a_2={}^t(0,1,1)\)、\(\boldsymbol a_3={}^t(0,0,1)\)、\(\mathcal A=(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)\)、\(V=\langle\boldsymbol a_1,\boldsymbol a_2\rangle\) とする。線形写像 \(g:V\to\mathbb R^3\) を次で定める。

\[ g(\boldsymbol x)=\begin{bmatrix}x_1+x_2\\-2x_2+x_3\\x_1+x_3\end{bmatrix}\qquad(\boldsymbol x\in V) \]

(1) \(\dim(\operatorname{Im}g)\) を求めよ。 (2) \(\mathcal A\) から標準基底への基底変換行列を求めよ。 (3) 基底 \(\mathcal B=(\boldsymbol a_1,\boldsymbol a_2)\)、\(\mathcal A\) に関する \(g\) の表現行列を求めよ。

#### 解答

(1) \(V\) の基底の像を計算します。

\[ g(\boldsymbol a_1)=\begin{bmatrix}1\\1\\2\end{bmatrix},\qquad g(\boldsymbol a_2)=\begin{bmatrix}1\\-1\\1\end{bmatrix} \]

この2本は1次独立なので、像の次元は2です。

(2) 求める行列 \(P\) は次の式をみたすので、\(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3\) を並べた行列の逆行列です。

\[ [\boldsymbol e_1\ \boldsymbol e_2\ \boldsymbol e_3]=[\boldsymbol a_1\ \boldsymbol a_2\ \boldsymbol a_3]P \]

(3) \(P\) を左から掛けて、像を \(\mathcal A\) の1次結合で表します。

\[ \begin{bmatrix}1&0&0\\0&1&0\\-1&-1&1\end{bmatrix}\begin{bmatrix}1&1\\1&-1\\2&1\end{bmatrix}=\begin{bmatrix}1&1\\1&-1\\0&1\end{bmatrix} \]

答え

\[ (1)\ 2,\qquad (2)\ \begin{bmatrix}1&0&0\\0&1&0\\-1&-1&1\end{bmatrix},\qquad (3)\ \begin{bmatrix}1&1\\1&-1\\0&1\end{bmatrix} \]


### 演習 30（D3・D4）

\(\boldsymbol b_1={}^t(1,0,1)\)、\(\boldsymbol b_2={}^t(0,1,1)\)、\(W=\langle\boldsymbol b_1,\boldsymbol b_2\rangle\) とし、線形写像 \(f:\mathbb R^2\to W\) を次で定める。

\[ f(\boldsymbol x)=(x_1+x_2)\boldsymbol b_1-x_2\boldsymbol b_2 \]

\(\mathbb R^2\) の基底 \(\mathcal A_1,\mathcal A_2\) と、\(W\) の基底 \(\mathcal B_1,\mathcal B_2\) を次で定める。

\[ \mathcal A_1=\left(\begin{bmatrix}1\\0\end{bmatrix},\begin{bmatrix}1\\1\end{bmatrix}\right),\qquad \mathcal A_2=\left(\begin{bmatrix}2\\1\end{bmatrix},\begin{bmatrix}3\\2\end{bmatrix}\right) \]

\[ \mathcal B_1=(\boldsymbol b_1,\boldsymbol b_2),\qquad \mathcal B_2=\left(\begin{bmatrix}2\\1\\3\end{bmatrix},\begin{bmatrix}1\\1\\2\end{bmatrix}\right) \]

(1) \(\mathcal A_1,\mathcal B_1\) に関する \(f\) の表現行列 \(R\) を求めよ。 (2) \(\mathcal A_1\) から \(\mathcal A_2\) への基底変換行列 \(P\) と、\(\mathcal B_1\) から \(\mathcal B_2\) への基底変換行列 \(Q\) を求めよ。 (3) \(\mathcal A_2,\mathcal B_2\) に関する \(f\) の表現行列を求めよ。

#### 解答

(1) \(f({}^t(1,0))=\boldsymbol b_1\)、\(f({}^t(1,1))=2\boldsymbol b_1-\boldsymbol b_2\) の係数を縦に並べます。

(2) \(\mathcal A_2\) のベクトルは、\(\mathcal A_1\) のベクトルの \(1,1\) 倍の和と \(1,2\) 倍の和です。\(\mathcal B_2\) のベクトルは \(2\boldsymbol b_1+\boldsymbol b_2\) と \(\boldsymbol b_1+\boldsymbol b_2\) です。

(3) \(Q^{-1}RP\) を計算します。\(P\) は右から、\(Q^{-1}\) は左から掛けます。

\[ \begin{bmatrix}1&-1\\-1&2\end{bmatrix}\begin{bmatrix}1&2\\0&-1\end{bmatrix}\begin{bmatrix}1&1\\1&2\end{bmatrix}=\begin{bmatrix}4&7\\-5&-9\end{bmatrix} \]

検算として、\(f({}^t(2,1))=3\boldsymbol b_1-\boldsymbol b_2={}^t(3,-1,2)\) と、\(\mathcal B_2\) の \(4\) 倍と \(-5\) 倍の和が一致します。

答え

\[ (1)\ R=\begin{bmatrix}1&2\\0&-1\end{bmatrix},\qquad (2)\ P=\begin{bmatrix}1&1\\1&2\end{bmatrix},\quad Q=\begin{bmatrix}2&1\\1&1\end{bmatrix},\qquad (3)\ \begin{bmatrix}4&7\\-5&-9\end{bmatrix} \]


### 固有値、対角化

### 演習 31（E1・E2・E3）

次の行列 \(M\) について答えよ。

\[ M=\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix} \]

(1) 固有値をすべて求めよ。 (2) 最小の固有値に対する固有空間の基底を1組求めよ。 (3) \(P^{-1}M^3P\) が対角行列になるとき、その対角行列を1つ求めよ。

#### 解答

(1) \(\det(\lambda E-M)\) の第1行に第2行と第3行を足すと、第1行はすべて \(\lambda-4\) になります。

\[ \det(\lambda E-M)=(\lambda-4)\begin{vmatrix}1&1&1\\-1&\lambda-2&-1\\-1&-1&\lambda-2\end{vmatrix}=(\lambda-4)(\lambda-1)^2 \]

(2) \(M-E\) はすべての成分が1の行列なので、条件は \(x_1+x_2+x_3=0\) です。

(3) \(M\) の固有値を3乗して並べます。並べる順番は \(P\) の列の順番で変わります。

答え

\[ (1)\ 1,\ 4,\qquad (2)\ \left(\begin{bmatrix}-1\\1\\0\end{bmatrix},\begin{bmatrix}-1\\0\\1\end{bmatrix}\right),\qquad (3)\ \begin{bmatrix}64&0&0\\0&1&0\\0&0&1\end{bmatrix} \]


### 演習 32（E4）

次の行列 \(A\) に対し、\(A^n\) を求めよ。ただし \(n\) は自然数とする。

\[ A=\begin{bmatrix}4&-2\\1&1\end{bmatrix} \]

#### 解答

固有多項式は \(\lambda^2-5\lambda+6=(\lambda-2)(\lambda-3)\) です。固有ベクトルは順に \({}^t(1,1)\)、\({}^t(2,1)\) です。

\[ P=\begin{bmatrix}1&2\\1&1\end{bmatrix},\qquad P^{-1}=\begin{bmatrix}-1&2\\1&-1\end{bmatrix} \]

\[ A^n=\begin{bmatrix}1&2\\1&1\end{bmatrix}\begin{bmatrix}2^n&0\\0&3^n\end{bmatrix}\begin{bmatrix}-1&2\\1&-1\end{bmatrix} \]

答え

\[ A^n=\begin{bmatrix}2\cdot3^n-2^n&2^{n+1}-2\cdot3^n\\3^n-2^n&2^{n+1}-3^n\end{bmatrix} \]


### 演習 33（E3）

次の行列 \(A\) が対角化可能かどうかを判定せよ。対角化可能でなければ、すべての固有空間の次元の和を答えよ。

\[ A=\begin{bmatrix}1&1&0\\-1&3&0\\-1&1&1\end{bmatrix} \]

#### 解答

第3列で展開します。

\[ \det(\lambda E-A)=(\lambda-1)\{(\lambda-1)(\lambda-3)+1\}=(\lambda-1)(\lambda-2)^2 \]

重複度2の固有値2を調べます。

\[ A-2E=\begin{bmatrix}-1&1&0\\-1&1&0\\-1&1&-1\end{bmatrix}\to\begin{bmatrix}1&-1&0\\0&0&1\\0&0&0\end{bmatrix} \]

階数が2なので、固有空間の次元は1です。重複度2と一致しません。固有値1の固有空間も1次元です。

答え

\[ \text{対角化可能でない。固有空間の次元の和は}\ 2 \]


### 演習 34（E3）

\(k\) を実数とする。次の行列 \(A\) が対角化可能であるための \(k\) の条件を求めよ。

\[ A=\begin{bmatrix}2&k&1\\0&3&1\\0&0&2\end{bmatrix} \]

#### 解答

固有値は \(2,3,2\) です。固有値2の固有空間が2次元になればよいので、\(\operatorname{rank}(A-2E)=1\) となる条件を求めます。

\[ A-2E=\begin{bmatrix}0&k&1\\0&1&1\\0&0&0\end{bmatrix}\to\begin{bmatrix}0&1&1\\0&0&1-k\\0&0&0\end{bmatrix} \]

答え

\[ k=1 \]


### 演習 35（E4）

演習32の \(A\) に対し、\(\boldsymbol x'(t)=A\boldsymbol x(t)\)、\(\boldsymbol x(0)={}^t(3,2)\) をみたす \(\boldsymbol x(t)\) を求めよ。

#### 解答

初期ベクトルを固有ベクトルの1次結合で表します。

\[ \begin{bmatrix}3\\2\end{bmatrix}=\begin{bmatrix}1\\1\end{bmatrix}+\begin{bmatrix}2\\1\end{bmatrix} \]

答え

\[ \boldsymbol x(t)=e^{2t}\begin{bmatrix}1\\1\end{bmatrix}+e^{3t}\begin{bmatrix}2\\1\end{bmatrix}=\begin{bmatrix}e^{2t}+2e^{3t}\\e^{2t}+e^{3t}\end{bmatrix} \]


## 過去問

問題・解答・解説の PDF は、数学演習のサイトで公開されています。

| 年度 | 実施日 | 問題 | 解答 | 解説 |
|---|---|---|---|---|
| 2025年度 | 2026年1月28日 | [問題](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2025/2025-s-exam2-p.pdf) | [解答](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2025/2025-s-exam2-s.pdf) | [解説](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2025/2025-s-exam2-com.pdf) |
| 2024年度 | 2025年1月29日 | [問題](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam2-p.pdf) | [解答](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam2-s.pdf) | [解説](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam2-com.pdf) |
| 2023年度 | 2024年1月31日 | [問題](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam2-p.pdf) | [解答](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam2-s.pdf) | [解説](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam2-com.pdf) |
| 2022年度 | 2023年2月8日 | [問題](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam2-p.pdf) | [解答](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam2-s.pdf) | [解説](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam2-com.pdf) |
| 2021年度 | 2022年2月2日 | [問題](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2021/2021-s-exam2-p.pdf) | [解答](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2021/2021-s-exam2-s.pdf) | [解説](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2021/2021-s-exam2-com.pdf) |
| 2020年度 | 2021年2月3日 | [問題](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2020/2020-s-exam2-p.pdf) | [解答](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2020/2020-s-exam2-s.pdf) | [解説](https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2020/2020-s-exam2-com.pdf) |

### 分野×年度の表

数字はその年の問題番号です。

| 項目 | 型 | <a href="suen-kimatsu-2020.html">2020</a> | <a href="suen-kimatsu-2021.html">2021</a> | <a href="suen-kimatsu-2022.html">2022</a> | <a href="suen-kimatsu-2023.html">2023</a> | <a href="suen-kimatsu-2024.html">2024</a> | <a href="suen-kimatsu-2025.html">2025</a> |
|---|---|---|---|---|---|---|---|
| A1 | 陰関数の導関数、接線、具体的な式 | (1)(2)(3) | (1)(2)(3) | (7) | (7) | (7)(8) | (1) |
| A2 | 陰関数の極値 | なし | なし | (8) | (8) | なし | (2) |
| A3 | ラグランジュの未定乗数法の候補 | なし | なし | (9) | (9) | (9) | (3) |
| A4 | 条件付き極値 | (4) | (4) | (10) | (10) | (10) | (4) |
| B1 | 累次積分で計算（3重積分を含む） | (5) | (5)(7) | (1)(2) | (1)(2) | (1)(2) | (7)(8) |
| B2 | 積分順序の交換 | (8) | (8) | (5) | (5) | なし | (5) |
| B3 | 1次式による変数変換 | (6) | (9)(10) | (4) | (3) | (4) | (9) |
| B4 | 極座標 | (7)(9) | (6) | (3) | (4) | (3)(5) | なし |
| B5 | 球座標 | (10) | なし | (6) | なし | なし | (10) |
| B6 | 指定された変換の空所 | なし | なし | なし | (6) | (6) | (6) |
| C1 | 像・核の次元 | (11) | (11)(12) | (11)(12) | (11)(13) | なし | (11) |
| C2 | 核の基底 | (12) | なし | (13) | (12) | (12) | (12) |
| C3 | 像に入る条件、共通部分 | (13) | (13) | なし | なし | (11)(13) | (13) |
| D1 | 標準基底に関する表現行列 | なし | なし | なし | (16) | なし | (14) |
| D2 | 基底変換行列、座標 | (19) | なし | (15)(16) | (15) | (16) | (16) |
| D3 | 基底に関する表現行列 | (17)(18) | (18)(19) | なし | (17) | (14) | (17) |
| D4 | 基底の条件、基底の取り替え、像の次元 | (20) | (20) | (14)(17) | (14) | (15)(17) | (15) |
| E1 | 固有値 | (14) | (14) | (18) | (18) | (18) | (18) |
| E2 | 固有空間の基底 | (15) | (15) | (19) | (19) | (19) | (19) |
| E3 | 対角化の判定、対角行列 | (16) | (16) | なし | なし | なし | (20) |
| E4 | \(n\) 乗、極限、微分方程式 | なし | (17) | (20) | (20) | (20) | なし |

1問ずつの解き方は、年度ごとの過去問解説にあります：<a href="suen-kimatsu-2025.html">2025年度</a>、<a href="suen-kimatsu-2024.html">2024年度</a>、<a href="suen-kimatsu-2023.html">2023年度</a>、<a href="suen-kimatsu-2022.html">2022年度</a>、<a href="suen-kimatsu-2021.html">2021年度</a>、<a href="suen-kimatsu-2020.html">2020年度</a>

### 答えの一覧

自分で解いたあとの確認用です。問題文は上の PDF か、上の解説ページを見てください。基底や対角行列は、ほかの答え方もあります。

#### 2025年度

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | \(\dfrac{2x-y}{x+2y}\) | (11) | \(2\) |
| (2) | \(x=-1\) で極大値 \(-2\)、\(x=1\) で極小値 \(2\) | (12) | \({}^t(-4,-3,1)\) |
| (3) | \((-1,3)\)、\((1,-3)\) | (13) | \(\begin{bmatrix}1&\frac{13}2&-\frac72\end{bmatrix}\) |
| (4) | 点 \((-1,3)\) で極小値 \(2\)、点 \((1,-3)\) で極大値 \(-2\) | (14) | \(\begin{bmatrix}1&-1&2\\2&4&-4\\1&1&0\end{bmatrix}\) |
| (5) | ア \(4\)、イ \(\sqrt x\)、ウ \(6-x\) | (15) | \(2\) |
| (6) | カ \(s\)、キ \(\dfrac12\)、ク \(1\)、ケ \(\dfrac1{48}\) | (16) | \(\begin{bmatrix}-2&-3&4\\1&1&-1\\-1&-1&2\end{bmatrix}\) |
| (7) | \(\dfrac5{12}\) | (17) | \(\begin{bmatrix}2&0\\0&2\\0&0\end{bmatrix}\) |
| (8) | \(\dfrac{\pi^2}{8}-1\) | (18) | \(-1,\ 2\) |
| (9) | \(\dfrac{2\pi}9\) | (19) | \({}^t(-1,1,0)\)、\({}^t(-1,0,1)\) |
| (10) | \(\dfrac{4\pi\log2}{3}\) | (20) | \(\begin{bmatrix}4&0&0\\0&1&0\\0&0&1\end{bmatrix}\) |

#### 2024年度

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | \(\dfrac12\) | (11) | \(\alpha\neq3\) |
| (2) | \(1\) | (12) | \({}^t(-2,-1,1,0)\) |
| (3) | \(\dfrac1{16}\) | (13) | \(\alpha=3\) かつ \(\beta=-1\) |
| (4) | \(\dfrac{\pi}{12}+\dfrac16\log2\) | (14) | \(\begin{bmatrix}1&4&3\\-1&-2&1\end{bmatrix}\) |
| (5) | ア \(\dfrac{\pi}3\)、イ \(1\)、ウ \(2\cos\theta\)、エ \(r\) | (15) | \(k=-8\) |
| (6) | カ \(\dfrac1{st}\)、キ \(\dfrac32\log2\) | (16) | \(\begin{bmatrix}2&-3\\-1&2\end{bmatrix}\) |
| (7) | \(-\dfrac{8x+4y+3}{4x+2y}\) | (17) | \(\begin{bmatrix}-1&2&9\\-1&0&5\end{bmatrix}\) |
| (8) | \(y=-\dfrac{11}4x+2\) | (18) | \(1,\ 2\) |
| (9) | \((1,-3)\) | (19) | \({}^t(0,-1,1)\) |
| (10) | 点 \((1,-3)\) で極小値 \(-5\) | (20) | \(2^n-1\) |

#### 2023年度

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | \(\dfrac16\) | (11) | \(a=1\) かつ \(b=3\) |
| (2) | \(-2\) | (12) | \({}^t(-2,-1,1)\) |
| (3) | \(\dfrac14\) | (13) | \(a\neq1\) または \(b\neq3\) |
| (4) | \(\dfrac{\pi}3\) | (14) | \(c\neq0\) |
| (5) | ア \(0\)、イ \(0\)、ウ \(y^2\)、エ \(y+6\) | (15) | \(\begin{bmatrix}0&1&0\\-1&2&-1\\1&0&0\end{bmatrix}\) |
| (6) | カ \(\dfrac12(s+t+u)\)、キ \(\dfrac12\)、ク \(\dfrac38\) | (16) | \(\begin{bmatrix}1&2&0\\-2&0&-1\\0&-3&3\end{bmatrix}\) |
| (7) | \(-\dfrac{x^2+y}{x+y^2}\) | (17) | \(\begin{bmatrix}2&0&-3\\1&2&-2\\2&-3&0\end{bmatrix}\) |
| (8) | \(x=-\sqrt[3]2\) で極小値 \(-\sqrt[3]4\) | (18) | \(1,\ 2\) |
| (9) | \(\left(-\dfrac32,-\dfrac32,\dfrac49\right)\) | (19) | \({}^t(-1,2,1)\) |
| (10) | 点 \(\left(-\dfrac32,-\dfrac32\right)\) で極小値 \(-3\) | (20) | \(\begin{bmatrix}0&-1&2\\2&3&-4\\1&1&-1\end{bmatrix}\) |

#### 2022年度

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | \(\dfrac18\) | (11) | \(a\neq-7\) または \(b\neq-5\) |
| (2) | \(-2\) | (12) | \(b=-5\) |
| (3) | \(\left(4\log2-\dfrac32\right)\pi\) | (13) | \({}^t(11,9,5,0)\) |
| (4) | \(\dfrac14\) | (14) | \(p=-1,\ q=2\) |
| (5) | ア \(2\)、イ \(\sqrt x\)、ウ \(x\)、エ \(2\) | (15) | \([\boldsymbol a_1]_{\mathcal B}={}^t(3,2)\)、\([\boldsymbol a_2]_{\mathcal B}={}^t(2,1)\) |
| (6) | カ \(1\)、キ \(\dfrac{\pi}2\)、ク \(2\pi\)、ケ \(2\pi-\dfrac{\pi^2}2\) | (16) | \(\begin{bmatrix}10&6\\-12&-8\end{bmatrix}\) |
| (7) | \(-\dfrac{x(x+2y)}{x^2+2y}\) | (17) | \(\begin{bmatrix}-2&6\\0&4\end{bmatrix}\) |
| (8) | \(x=2\) で極大値 \(-1\) | (18) | \(-1,\ 1\) |
| (9) | \(\left(-1,0,\dfrac13\right)\) | (19) | \({}^t(2,1,1)\) |
| (10) | 点 \((-1,0)\) で極大値 \(-1\) | (20) | \(2e^t-e^{-t}\) |

#### 2021年度

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | ア \(x^2\)、イ \(+\) | (11) | \(-5\) |
| (2) | \(a=\dfrac{24}{25}\)、\(b=-\dfrac{28}{25}\) | (12) | \(3\) |
| (3) | \(-2\) | (13) | \(b=7,\ c=-8\) |
| (4) | 点 \((\pm2,4)\) で極大値 \(4\) | (14) | \(-1,\ 2\) |
| (5) | \(\dfrac5{12}\) | (15) | \({}^t(-1,0,2)\) |
| (6) | \(-\dfrac12\) | (16) | \(\alpha=2\) |
| (7) | \(\log2-\dfrac58\) | (17) | \(-(-1)^n+2^n\) |
| (8) | ア \(2\)、イ \(\sqrt y\)、ウ \(\sqrt6\)、エ \(\sqrt{6-y^2}\) | (18) | ア \(x_1+2x_2-x_3\)、イ \(x_1-x_2+2x_3\) |
| (9) | \(-\dfrac12\) | (19) | \(\begin{bmatrix}1&2&-1\\1&-1&2\end{bmatrix}\) |
| (10) | \(e-2\) | (20) | \(\begin{bmatrix}3&-3\\5&-1\end{bmatrix}\) |

#### 2020年度

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | ア \(y^3\)、イ \(+\) | (11) | \(-1,\ 0,\ 1\) |
| (2) | \(y=1\) | (12) | \({}^t(-1,0,1)\) |
| (3) | \(-\dfrac18\) | (13) | \(4\) |
| (4) | 点 \((1,1)\)、\((-1,-1)\) で極大値 \(1\) | (14) | \(1,\ 2\) |
| (5) | \(\dfrac7{30}\) | (15) | \({}^t(-1,-2,1)\) |
| (6) | \(\dfrac89\) | (16) | \(2\)（対角化可能でない） |
| (7) | \(\dfrac14(\pi-1)\) | (17) | \(c_1=-1\)、\(c_2=2\) |
| (8) | ア \(\dfrac12\)、イ \(\dfrac53\pi y\)、ウ \(1\)、エ \(\pi-\operatorname{Sin}^{-1}y\) | (18) | \(\begin{bmatrix}1&0&-1\\0&1&2\end{bmatrix}\) |
| (9) | ア \(1\)、イ \(2(\cos\theta+\sin\theta)\)、ウ \(\dfrac{\pi}2\)、エ \(4-\dfrac{\pi}2\) | (19) | \(\begin{bmatrix}1&-1\\-1&2\end{bmatrix}\) |
| (10) | \(\dfrac76\pi\) | (20) | \(\begin{bmatrix}3&1&2\\2&0&3\end{bmatrix}\) |



## 模擬テスト

本番と同じ20問・90分です。大問の並びは2022〜2024年度に合わせました。2025年度は陰関数の大問が先頭で、重積分がそのあとでした。

### 大問1

次の2重積分の値を計算せよ。

\[ (1)\ \iint_Dxy\,dxdy,\qquad D:\ x\geqq0,\ x^2\leqq y\leqq1 \]

\[ (2)\ \iint_Dx\cos(x-y)\,dxdy,\qquad D:\ 0\leqq y\leqq x\leqq\frac{\pi}{2} \]

\[ (3)\ \iint_D\sqrt{x^2+y^2}\,dxdy,\qquad D:\ x^2+y^2\leqq4,\ 0\leqq y\leqq\sqrt3x \]

\[ (4)\ \iint_D\frac{x+y}{1+(x-2y)^2}\,dxdy,\qquad D:\ 0\leqq x+y\leqq2,\ |x-2y|\leqq1 \]

### 大問2

(5) 連続関数 \(f(x,y)\) に対して次の等式が成り立つ。ア〜ウに入る数値または数式を答えよ。

\[ \int_0^2dy\int_{\frac{y^2}{2}}^{4-y}f(x,y)\,dx=\int_0^{ア}dx\int_0^{イ}f(x,y)\,dy+\int_{ア}^4dx\int_0^{ウ}f(x,y)\,dy \]

### 大問3

(6) 次の3重積分を、球座標 \(x=r\sin\theta\cos\varphi\)、\(y=r\sin\theta\sin\varphi\)、\(z=r\cos\theta\) を使って計算する。

\[ I=\iiint_V(x^2+y^2)\,dxdydz,\qquad V:\ x^2+y^2+z^2\leqq1,\ z\geqq0 \]

ヤコビアンは カ、範囲は \(0\leqq r\leqq1\)、\(0\leqq\theta\leqq\) キ、\(0\leqq\varphi\leqq\) ク で、\(I=\) ケ となる。カ〜ケに入る数値または数式を答えよ。

### 大問4

\(g(x,y)=x^2+2xy+3y^2-8\) とし、\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) とする。

(7) \(\varphi'(x)\) を \(x,y\) の有理式で表せ。

(8) \(\varphi(x)\) の極値をすべて求めよ。

(9) \(f(x,y)=x+y\)、\(F(x,y,\lambda)=f(x,y)-\lambda g(x,y)\) とおく。ある実数 \(\lambda\) が存在して次の式が成り立つような \((x,y)\) をすべて求めよ。

\[ F_x(x,y,\lambda)=0,\qquad F_y(x,y,\lambda)=0,\qquad g(x,y)=0 \]

(10) 条件 \(g(x,y)=0\) の下で、\(f(x,y)=x+y\) の極値をすべて求めよ。

### 大問5

\(a,b\) を実数とし、\(f(\boldsymbol x)=A\boldsymbol x\) とする。

\[ A=\begin{bmatrix}1&2&-1&1\\2&5&1&3\\1&1&a&b\end{bmatrix} \]

(11) \(\dim(\operatorname{Im}f)=3\) となるための \(a,b\) の条件を求めよ。

(12) \(a=-4\)、\(b\neq0\) のとき、\(\operatorname{Ker}f\) の基底を1組求めよ。成分は整数とする。

(13) \(a=-4\)、\(b=0\) のとき、\({}^t(1,k,1)\in\operatorname{Im}f\) となる \(k\) の値を求めよ。

### 大問6

\(\mathbb R^3\) の基底 \(\mathcal A=(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)\) と、ベクトル \(\boldsymbol b_1,\boldsymbol b_2\) を次で定める。

\[ \boldsymbol a_1=\begin{bmatrix}1\\0\\1\end{bmatrix},\quad \boldsymbol a_2=\begin{bmatrix}0\\1\\1\end{bmatrix},\quad \boldsymbol a_3=\begin{bmatrix}1\\1\\1\end{bmatrix},\quad \boldsymbol b_1=\begin{bmatrix}1\\1\\2\end{bmatrix},\quad \boldsymbol b_2=\begin{bmatrix}1\\2\\3\end{bmatrix} \]

\(W=\langle\boldsymbol b_1,\boldsymbol b_2\rangle\)、\(\mathcal B=(\boldsymbol b_1,\boldsymbol b_2)\) とし、線形写像 \(f:\mathbb R^3\to W\) を次で定める。

\[ f(\boldsymbol x)=(x_1-x_2)\boldsymbol b_1+(x_2+x_3)\boldsymbol b_2 \]

(14) \(\mathcal A,\mathcal B\) に関する \(f\) の表現行列を求めよ。

(15) \(\boldsymbol c_1={}^t(2,3,5)\)、\(\boldsymbol c_2={}^t(3,5,k)\) とする。\(\mathcal C=(\boldsymbol c_1,\boldsymbol c_2)\) が \(W\) の基底になる \(k\) の値を求めよ。以下、\(k\) はこの値とする。

(16) \(\mathcal B\) から \(\mathcal C\) への基底変換行列を求めよ。

(17) \(\mathcal A,\mathcal C\) に関する \(f\) の表現行列を求めよ。

### 大問7

\[ M=\begin{bmatrix}-1&2&-2\\-4&5&-2\\0&0&3\end{bmatrix} \]

(18) \(M\) の固有値をすべて求めよ。

(19) \(M\) の最小の固有値に対する固有空間の基底を1組求めよ。

(20) \(n\) を自然数とする。\(M^n\) の \((1,2)\) 成分を求めよ。


### 模擬テストの答え

| 番号 | 答え | 番号 | 答え |
|---|---|---|---|
| (1) | \(\dfrac16\) | (11) | \(a\neq-4\) または \(b\neq0\) |
| (2) | \(1\) | (12) | \({}^t(7,-3,1,0)\) |
| (3) | \(\dfrac{8\pi}{9}\) | (13) | \(k=2\) |
| (4) | \(\dfrac{\pi}{3}\) | (14) | \(\begin{bmatrix}1&-1&0\\1&2&2\end{bmatrix}\) |
| (5) | ア \(2\)、イ \(\sqrt{2x}\)、ウ \(4-x\) | (15) | \(k=8\) |
| (6) | カ \(r^2\sin\theta\)、キ \(\dfrac{\pi}{2}\)、ク \(2\pi\)、ケ \(\dfrac{4\pi}{15}\) | (16) | \(\begin{bmatrix}1&1\\1&2\end{bmatrix}\) |
| (7) | \(-\dfrac{x+y}{x+3y}\) | (17) | \(\begin{bmatrix}1&-4&-2\\0&3&2\end{bmatrix}\) |
| (8) | \(x=2\) で極小値 \(-2\)、\(x=-2\) で極大値 \(2\) | (18) | \(1,\ 3\) |
| (9) | \((2\sqrt2,0)\)、\((-2\sqrt2,0)\) | (19) | \({}^t(1,1,0)\) |
| (10) | 点 \((2\sqrt2,0)\) で極大値 \(2\sqrt2\)、点 \((-2\sqrt2,0)\) で極小値 \(-2\sqrt2\) | (20) | \(3^n-1\) |

### 模擬テストの解答

#### 大問1

(1) \(0\leqq x\leqq1\)、\(x^2\leqq y\leqq1\) です。

\[ \int_0^1dx\int_{x^2}^1xy\,dy=\frac12\int_0^1(x-x^5)\,dx=\frac12\left(\frac12-\frac16\right)=\frac16 \]

(2) \(y\) を先に積分します。

\[ \int_0^{\pi/2}x\Bigl[-\sin(x-y)\Bigr]_{y=0}^{y=x}dx=\int_0^{\pi/2}x\sin x\,dx=\Bigl[-x\cos x+\sin x\Bigr]_0^{\pi/2}=1 \]

(3) 極座標で \(0\leqq r\leqq2\)、\(0\leqq\theta\leqq\dfrac{\pi}{3}\) です。

\[ \int_0^{\pi/3}d\theta\int_0^2r\cdot r\,dr=\frac{\pi}{3}\cdot\frac83=\frac{8\pi}{9} \]

(4) \(u=x+y\)、\(v=x-2y\) とおくと、\(\dfrac{\partial(u,v)}{\partial(x,y)}=-3\) です。

\[ \frac13\int_0^2u\,du\int_{-1}^1\frac{dv}{1+v^2}=\frac13\cdot2\cdot\frac{\pi}{2}=\frac{\pi}{3} \]

#### 大問2

(5) \(x\geqq\dfrac{y^2}{2}\) は \(y\leqq\sqrt{2x}\)、\(x\leqq4-y\) は \(y\leqq4-x\) です。2つの境界は \((2,2)\) で交わるので、\(x=2\) で分けます。

#### 大問3

(6) \(x^2+y^2=r^2\sin^2\theta\) です。

\[ I=\int_0^{2\pi}d\varphi\int_0^{\pi/2}\sin^3\theta\,d\theta\int_0^1r^4\,dr=2\pi\cdot\frac23\cdot\frac15=\frac{4\pi}{15} \]

#### 大問4

(7) \(g_x(x,y)=2x+2y\)、\(g_y(x,y)=2x+6y\) から求まります。

(8) \(y=-x\) を条件に代入すると \(2x^2=8\) で、候補は \((2,-2)\) と \((-2,2)\) です。

\[ \varphi''(a)=-\frac{2}{2x+6y}=-\frac{1}{x+3y} \]

\((2,-2)\) で \(\dfrac14>0\)、\((-2,2)\) で \(-\dfrac14<0\) です。

(9) \(1=\lambda(2x+2y)\)、\(1=\lambda(2x+6y)\) から \(y=0\) です。条件に代入して \(x^2=8\) です。

(10) \(h(x)=x+\varphi(x)\) とおくと \(h''(x)=\varphi''(x)\) です。条件の式を2回微分します。

\[ 2+4y'+6(y')^2+(2x+6y)y''=0 \]

候補の点では \(y'=-1\)、\(y=0\) なので、\(4+2x\,y''=0\) です。

\[ y''=-\frac2x \]

\(x=2\sqrt2\) で負、\(x=-2\sqrt2\) で正です。

#### 大問5

右辺を \({}^t(p,q,r)\) として、②−2×①、③−①、③＋② を行います。

\[ \left[\begin{array}{rrrr|r}1&2&-1&1&p\\2&5&1&3&q\\1&1&a&b&r\end{array}\right]\to\left[\begin{array}{rrrr|r}1&2&-1&1&p\\0&1&3&1&q-2p\\0&0&a+4&b&-3p+q+r\end{array}\right] \]

(11) 第3行の左側が零でなければ階数は3です。

(12) \(b\neq0\) から \(x_4=0\) です。\(x_3=c\) とおくと \(x_2=-3c\)、\(x_1=7c\) です。

(13) \(-3+k+1=0\) から \(k=2\) です。

#### 大問6

(14) \(x_1-x_2\) と \(x_2+x_3\) の値を縦に並べます。\(\boldsymbol a_1\) は \(1,1\)、\(\boldsymbol a_2\) は \(-1,2\)、\(\boldsymbol a_3\) は \(0,2\) です。

(15)(16) ②−①、③−2×①、③−②、①−② を行います。

\[ \left[\begin{array}{rr|rr}1&1&2&3\\1&2&3&5\\2&3&5&k\end{array}\right]\to\left[\begin{array}{rr|rr}1&1&2&3\\0&1&1&2\\0&0&0&k-8\end{array}\right]\to\left[\begin{array}{rr|rr}1&0&1&1\\0&1&1&2\\0&0&0&k-8\end{array}\right] \]

\(k=8\) で、右上の部分が基底変換行列です。

(17) \(P^{-1}\) を左から掛けます。

\[ \begin{bmatrix}2&-1\\-1&1\end{bmatrix}\begin{bmatrix}1&-1&0\\1&2&2\end{bmatrix}=\begin{bmatrix}1&-4&-2\\0&3&2\end{bmatrix} \]

#### 大問7

(18) 第3行で展開します。

\[ \det(\lambda E-M)=(\lambda-3)\{(\lambda+1)(\lambda-5)+8\}=(\lambda-1)(\lambda-3)^2 \]

(19) \(M-E\) を簡約行列にします。

\[ \begin{bmatrix}-2&2&-2\\-4&4&-2\\0&0&2\end{bmatrix}\to\begin{bmatrix}1&-1&0\\0&0&1\\0&0&0\end{bmatrix} \]

\(x_1=x_2\)、\(x_3=0\) です。

(20) 固有値3の固有空間は \(2x_1-x_2+x_3=0\) で、基底は \({}^t(1,2,0)\)、\({}^t(0,1,1)\) です。\(\boldsymbol e_2\) を固有ベクトルの和に分けます。

\[ \begin{bmatrix}0\\1\\0\end{bmatrix}=-\begin{bmatrix}1\\1\\0\end{bmatrix}+\begin{bmatrix}1\\2\\0\end{bmatrix} \]

\[ M^n\boldsymbol e_2=-\begin{bmatrix}1\\1\\0\end{bmatrix}+3^n\begin{bmatrix}1\\2\\0\end{bmatrix} \]

第1成分が \(M^n\) の \((1,2)\) 成分で、\(3^n-1\) です。\(n=1\) を代入すると \(2\) になり、\(M\) の成分と一致します。


## 要点と定理

### 微積

定理（陰関数定理）

\(g(x,y)\) が \(C^1\) 級で、\(g(a,b)=0\)、\(g_y(a,b)\neq0\) ならば、\((a,b)\) の近くで \(g(x,y)=0\) は \(y=\varphi(x)\) とただ1通りに表せ、次が成り立つ。

\[ \varphi(a)=b,\qquad \varphi'(x)=-\frac{g_x(x,\varphi(x))}{g_y(x,\varphi(x))} \]


定理（ラグランジュの未定乗数法）

\(f,g\) が \(C^1\) 級で、条件 \(g(x,y)=0\) の下で \(f(x,y)\) が \((a,b)\) で極値をとり、\((g_x(a,b),g_y(a,b))\neq(0,0)\) ならば、次をみたす \(\lambda\) が存在する。

\[ f_x(a,b)=\lambda g_x(a,b),\qquad f_y(a,b)=\lambda g_y(a,b) \]


注意

これは極値をとるための必要条件です。求めた点で実際に極値をとるかどうかは、別に判定します。また、\(g_x=g_y=0\) となる条件上の点は、この定理では調べられないので別に調べます。


定理（累次積分）

\(D:\ a\leqq x\leqq b,\ \varphi_1(x)\leqq y\leqq\varphi_2(x)\) で \(f(x,y)\) が連続ならば、\(D\) での重積分は累次積分に等しい。

\[ \iint_Df(x,y)\,dxdy=\int_a^bdx\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,dy \]


定理（変数変換）

\(C^1\) 級の変換 \(x=x(u,v)\)、\(y=y(u,v)\) により \(E\) と \(D\) が1対1に対応し、ヤコビアンが0にならないとする。このとき次が成り立つ。境界など面積0の部分では、条件が崩れていてもよい。

\[ \iint_Df(x,y)\,dxdy=\iint_Ef(x(u,v),y(u,v))\left|\frac{\partial(x,y)}{\partial(u,v)}\right|dudv \]

### 線形

定義（線形写像）

写像 \(f:V\to W\) が線形写像であるとは、すべての \(\boldsymbol x,\boldsymbol x'\in V\)、\(k\in\mathbb R\) に対して次が成り立つことをいう。

\[ f(\boldsymbol x+\boldsymbol x')=f(\boldsymbol x)+f(\boldsymbol x'),\qquad f(k\boldsymbol x)=kf(\boldsymbol x) \]


定義（核と像）

\[ \operatorname{Ker}f=\{\boldsymbol x\in V\mid f(\boldsymbol x)=\boldsymbol0_W\},\qquad \operatorname{Im}f=\{f(\boldsymbol x)\mid\boldsymbol x\in V\} \]


定理（次元公式）

\[ \dim V=\dim(\operatorname{Ker}f)+\dim(\operatorname{Im}f) \]


定理（単射と全射）

線形写像 \(f:V\to W\) について次が成り立つ。

\[ f\ \text{が単射}\iff\operatorname{Ker}f=\{\boldsymbol0_V\},\qquad f\ \text{が全射}\iff\dim(\operatorname{Im}f)=\dim W \]


定理（線形写像の決定）

\(V\) の基底 \((\boldsymbol a_1,\ldots,\boldsymbol a_n)\) と \(\boldsymbol b_1,\ldots,\boldsymbol b_n\in W\) を与えると、\(f(\boldsymbol a_i)=\boldsymbol b_i\) をみたす線形写像 \(f:V\to W\) がただ1つ存在する。


定義（固有値と固有ベクトル）

\(A\boldsymbol p=\lambda\boldsymbol p\) をみたす \(\boldsymbol p\neq\boldsymbol0\) が存在するとき、\(\lambda\) を \(A\) の固有値、\(\boldsymbol p\) を固有ベクトルという。


定理（対角化可能の条件）

\(n\) 次正方行列 \(A\) について次は同値である。ここでは実数の範囲で考える。

1. \(A\) は対角化可能である。
2. \(A\) の固有ベクトルからなる \(\mathbb R^n\) の基底がある。
3. すべての固有空間の次元の和が \(n\) に等しい。


系（固有値が異なる場合）

\(n\) 次正方行列が異なる \(n\) 個の実数の固有値をもつならば、対角化可能である。


## 原稿メモ（ページには載せない）

- 中間まとめページと同じく、6つの `## ` 見出しをタブにすることを想定しています。並びは「番号ごとの解き方」「公式集」「番号別の演習」「過去問」「模擬テスト」「要点と定理」です。
- 演習と模擬テストの「解答」は、折りたたんで表示する想定です。
- 検算：過去問120問は計算し直して公式解答と全問一致しました。例題、演習、模擬テストの答えも計算で確かめました。
- 確認してほしい点：第10〜13回（重積分、表現行列、固有値）のプリントはまだ公開されていないため、その範囲は過去問の出題に合わせて書きました。プリントの記号や用語が違うときは直します（未確認）。
- 確認してほしい点：2026年度の期末の日時は、演習サイトの日程表によるものです。出題範囲の公式な発表は確認できていません（未確認）。
- 期末過去問の解説（2020〜2025年度の6本）をサイトに載せたら、「過去問」の表の年度から各ページへリンクしてください。
