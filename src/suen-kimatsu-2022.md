数学演習第二 2022年度 期末統一試験 過去問解説
数学演習第二　2022年度（令和4年度）期末統一試験　2023年2月8日実施・90分・20問　出典：演習サイトの問題用紙・解答・解説

# 2022年度 期末統一試験 過去問解説

第1部で20問の分野と答えを一覧にし、第2部でこの年度に使う公式と手順をまとめ、第3部で1問ずつ途中の計算まで解きます。解答用紙には答えだけを書く試験なので、各問の「答え」は解答用紙に書く形にそろえています。

行基本変形では、行を上から ①、②、③ と呼び、「②−2×①」のように毎回の操作と計算を書いています。

原本の PDF：<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam2-p.pdf">問題</a>、<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam2-s.pdf">解答</a>、<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2022/2022-s-exam2-com.pdf">解説</a>


## 第1部　出題の全体像

### 出題の一覧

「対策ページの項目」は、期末対策ページの「番号ごとの解き方」の項目です。

| 大問 | 小問 | 内容 | 対策ページの項目 |
|---|---|---|---|
| 1 | (1) | 累次積分（三角形の領域） | B1 累次積分 |
| 1 | (2) | 累次積分（長方形の領域） | B1 累次積分 |
| 1 | (3) | 極座標 | B4 極座標 |
| 1 | (4) | 1次式による変数変換 | B3 1次式の変数変換 |
| 2 | (5) | 積分順序の交換 | B2 積分順序の交換 |
| 3 | (6) | 球座標の空所補充 | B5 球座標 |
| 4 | (7) | 陰関数の導関数 | A1 陰関数の導関数 |
| 4 | (8) | 陰関数の極値 | A2 陰関数の極値 |
| 4 | (9) | ラグランジュの未定乗数法 | A3 未定乗数法の候補 |
| 4 | (10) | 条件付き極値の判定 | A4 条件付き極値の判定 |
| 5 | (11) | 像の次元が3になる条件 | C1 像の次元 |
| 5 | (12) | 核の次元が2になる条件 | C1 像の次元 |
| 5 | (13) | 核の基底 | C2 核の基底 |
| 6 | (14) | 部分空間の基底になる条件 | D4 部分空間の基底と写像 |
| 6 | (15) | 座標 | D2 座標と基底変換行列 |
| 6 | (16) | 基底変換行列 | D2 座標と基底変換行列 |
| 6 | (17) | 基底 \(\mathcal B\) に関する表現行列 | D4 部分空間の基底と写像 |
| 7 | (18) | 固有値 | E1 固有値 |
| 7 | (19) | 固有空間の基底 | E2 固有空間の基底 |
| 7 | (20) | 連立微分方程式の初期値問題 | E4 対角化の応用 |

### 答えの一覧

自分で解いたあとの答え合わせ用です。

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


## 第2部　使う公式と手順

この年度の20問で使うものだけを、出題の分野ごとにまとめています。

| 場面 | 公式と手順 | 使う問題 |
|---|---|---|
| 陰関数の導関数 | \(\varphi'(x)=-\dfrac{g_x(x,y)}{g_y(x,y)}\)。接線は \(y=\varphi'(a)(x-a)+b\) | (7) |
| 陰関数の極値 | \(g=0\) と \(g_x=0\) を連立して候補を出す。\(\varphi'(a)=0\) の点では \(\varphi''(a)=-\dfrac{g_{xx}(a,b)}{g_y(a,b)}\)。正なら極小、負なら極大 | (8) |
| 未定乗数法の候補 | \(f_x=\lambda g_x\)、\(f_y=\lambda g_y\)、\(g=0\) を連立する。先に \(\lambda\) を消す | (9) |
| 条件付き極値の判定 | \(h(x)=f(x,\varphi(x))\) とおき、候補の点での \(h''(x)\) の符号で決める。\(\varphi''(x)\) は \(g(x,\varphi(x))=0\) を2回微分して求める | (10) |
| 累次積分 | \(D\) を \(a\leqq x\leqq b\)、\(\varphi_1(x)\leqq y\leqq \varphi_2(x)\) と書き、\(\displaystyle\int_a^bdx\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,dy\) を内側から計算する | (1)(2) |
| 積分順序の交換 | 範囲を不等式で書き、境界の式をもう一方の変数について解き直す。端の式が変わる所で積分を分ける | (5) |
| 1次式の変数変換 | \(u,v\) を1次式でおき、\(\dfrac{\partial(x,y)}{\partial(u,v)}=\left(\dfrac{\partial(u,v)}{\partial(x,y)}\right)^{-1}\) の絶対値を掛ける | (4) |
| 極座標 | \(x=r\cos\theta\)、\(y=r\sin\theta\)、\(dxdy=r\,drd\theta\) | (3) |
| 球座標 | \(x=r\sin\theta\cos\varphi\)、\(y=r\sin\theta\sin\varphi\)、\(z=r\cos\theta\)。ヤコビアンは \(r^2\sin\theta\) | (6) |
| 像の次元 | \(\dim(\operatorname{Im}f)=\operatorname{rank}A\)、\(\dim(\operatorname{Ker}f)=n-\operatorname{rank}A\)（\(n\) は列の数） | (11)(12) |
| 核の基底 | \(A\boldsymbol{x}=\boldsymbol{0}\) を解く。簡約行列から自由な変数を選び、解をベクトルで書く | (13) |
| 座標と基底変換行列 | \(\mathcal A\) から \(\mathcal B\) への基底変換行列 \(P\) は \([\,\boldsymbol{b}_1\ \boldsymbol{b}_2\cdots]=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\cdots]P\) をみたす行列。\([A\,|\,B]\) を簡約化して右側を読む | (15)(16) |
| 部分空間の基底と写像 | \(\boldsymbol{a}_1,\boldsymbol{a}_2\) を \(\boldsymbol{b}_1,\boldsymbol{b}_2\) の1次結合で書けるように文字を決める。基底を替えた表現行列は \(PMP^{-1}\) | (14)(17) |
| 固有値 | \(|\lambda E-A|=0\) を解く。固有値の和は対角成分の和に等しい | (18) |
| 固有空間の基底 | \((\lambda E-A)\boldsymbol{x}=\boldsymbol{0}\) を解く | (19) |
| 対角化の応用 | \(\boldsymbol{x}'(t)=M\boldsymbol{x}(t)\) の解は、\(\boldsymbol{x}(0)\) を固有ベクトルの1次結合で書き、固有値 \(\lambda\) の部分に \(e^{\lambda t}\) を掛けたもの | (20) |


## 第3部　問題の解き方

問題文は問題用紙のとおりです。


### 大問1　重積分の計算

問題文 大問1

次の 2 重積分の値を計算せよ．ただし，(3) の \(\log\) は自然対数を表す．


#### (1) 累次積分（三角形の領域）

問題文 (1)

\[ \iint_Dxy\,dxdy,\qquad D:\ 0\leqq y\leqq x\leqq 1 \]


ステップ1　範囲を書く

\[ D:\ 0\leqq x\leqq 1,\quad0\leqq y\leqq x \]

ステップ2　積分する

\[ \iint_Dxy\,dxdy=\int_0^1dx\int_0^xxy\,dy=\int_0^1\left[\frac{xy^2}2\right]_{y=0}^{y=x}dx=\int_0^1\frac{x^3}2\,dx=\frac18 \]


答え

\[ \dfrac18 \]


検算

\(xy\) は直線 \(y=x\) について対称なので、値は正方形全体での積分の半分です。\(\dfrac12\cdot\dfrac12\cdot\dfrac12=\dfrac18\) となり一致します。


#### (2) 累次積分（長方形の領域）

問題文 (2)

\[ \iint_D\cos(x+y)\,dxdy,\qquad D:\ 0\leqq x\leqq \pi,\ 0\leqq y\leqq \frac\pi2 \]


ステップ1　内側を計算する

\[ \int_0^{\pi/2}\cos(x+y)\,dy=\Bigl[\sin(x+y)\Bigr]_{y=0}^{y=\pi/2}=\sin\left(x+\frac\pi2\right)-\sin x=\cos x-\sin x \]

ステップ2　外側を計算する

\[ \int_0^\pi(\cos x-\sin x)\,dx=\Bigl[\sin x+\cos x\Bigr]_0^\pi=-1-1=-2 \]


答え

\[ -2 \]


検算

加法定理で \(\cos x\cos y-\sin x\sin y\) と分けても同じ値です。

\[ \int_0^\pi\cos x\,dx\int_0^{\pi/2}\cos y\,dy-\int_0^\pi\sin x\,dx\int_0^{\pi/2}\sin y\,dy=0\cdot1-2\cdot1=-2 \]


#### (3) 極座標

問題文 (3)

\[ \iint_D\log(x^2+y^2)\,dxdy,\qquad D:\ 1\leqq x^2+y^2\leqq 4,\ y\geqq 0 \]


ステップ1　範囲を極座標で書く

\(x=r\cos\theta\)、\(y=r\sin\theta\) とおくと、\(1\leqq r^2\leqq 4\) から \(1\leqq r\leqq 2\)、\(y\geqq 0\) から \(0\leqq \theta\leqq \pi\) です。

ステップ2　積分する

\(\log r^2=2\log r\) に、\(dxdy=r\,drd\theta\) の \(r\) を掛けます。

\[ \iint_D\log(x^2+y^2)\,dxdy=\int_0^\pi d\theta\int_1^22r\log r\,dr \]

\(2r\) の原始関数を \(r^2\) として部分積分します。

\[ \int_1^22r\log r\,dr=\Bigl[r^2\log r\Bigr]_1^2-\int_1^2r^2\cdot\frac1r\,dr=4\log2-\frac32 \]

\(\theta\) の積分は \(\pi\) なので、これを掛けます。


答え

\[ \left(4\log2-\dfrac32\right)\pi \]


検算

\(4\log2-\dfrac32\fallingdotseq1.27\) なので値は約 \(4.0\) です。\(D\) の面積は \(\dfrac{3\pi}2\fallingdotseq4.71\)、被積分関数は \(0\) と \(\log4\fallingdotseq1.39\) の間なので、合っています。


#### (4) 1次式による変数変換

問題文 (4)

\[ \iint_D(x+y)e^{x-y}\,dxdy,\qquad D:\ 0\leqq x+y\leqq 1,\ (x+y)^2\leqq x-y\leqq 1 \]


ステップ1　変数変換する

\(u=x+y\)、\(v=x-y\) とおくと、範囲は \(0\leqq u\leqq 1\)、\(u^2\leqq v\leqq 1\) です。

\[ \frac{\partial(u,v)}{\partial(x,y)}=\begin{vmatrix}1&1\\1&-1\end{vmatrix}=-2,\qquad\frac{\partial(x,y)}{\partial(u,v)}=-\frac12 \]

ステップ2　\(v\) から積分する

ヤコビアンの絶対値 \(\dfrac12\) を掛けます。

\[ \iint_D(x+y)e^{x-y}\,dxdy=\frac12\int_0^1du\int_{u^2}^1ue^v\,dv=\frac12\int_0^1u(e-e^{u^2})\,du \]

ステップ3　\(u\) で積分する

\((e^{u^2})'=2ue^{u^2}\) なので、\(ue^{u^2}\) の原始関数は \(\dfrac12e^{u^2}\) です。

\[ \frac12\left[\frac{eu^2}2-\frac{e^{u^2}}2\right]_0^1=\frac12\left\{0-\left(-\frac12\right)\right\}=\frac14 \]


答え

\[ \dfrac14 \]


検算

先に \(u\) で積分しても一致します。範囲は \(0\leqq v\leqq 1\)、\(0\leqq u\leqq \sqrt v\) です。

\[ \frac12\int_0^1e^v\,dv\int_0^{\sqrt v}u\,du=\frac14\int_0^1ve^v\,dv=\frac14\cdot1=\frac14 \]


注意する点

\(u\) と \(v\) の範囲は長方形ではありません。\(v\) の下端 \(u^2\) を \(0\) としないようにします。


### 大問2　積分順序の交換


#### (5) 積分順序の交換

問題文 (5)

連続関数 \(f(x,y)\) に対して，等式

\[ \int_1^2dy\int_y^{y^2}f(x,y)\,dx=\int_1^{\boxed{\text{ア}}}dx\int_{\boxed{\text{イ}}}^{\boxed{\text{ウ}}}f(x,y)\,dy+\int_{\boxed{\text{ア}}}^4dx\int_{\boxed{\text{イ}}}^{\boxed{\text{エ}}}f(x,y)\,dy \]

が成り立つ．このとき，ア から エ に入るべき適切な数値または数式を答えよ．


ステップ1　範囲を不等式で書く

\[ 1\leqq y\leqq 2,\qquad y\leqq x\leqq y^2 \]


［図：横軸 x（1〜4）、縦軸 y（1〜2）。直線 y=x、曲線 y=√x、直線 y=2 で囲まれた部分を塗る。点 (1,1)、(2,2)、(4,2) に印を付け、x=2 に縦の点線を引く］

ステップ2　\(y\) について解く

\(x\leqq y^2\) は \(y\geqq \sqrt x\)、\(y\leqq x\) はそのままです。もとの条件 \(y\leqq 2\) も残ります。

\[ \sqrt x\leqq y,\qquad y\leqq x,\qquad y\leqq 2 \]

ステップ3　上端が変わる \(x\) を求める

\(y\) の上端は \(x\) と \(2\) の小さいほうなので、\(x=2\) で変わります。\(x\) は \(1\) から \(4\) までです。

\[ 1\leqq x\leqq 2:\ \sqrt x\leqq y\leqq x,\qquad2\leqq x\leqq 4:\ \sqrt x\leqq y\leqq 2 \]


答え

ア \(2\)、イ \(\sqrt x\)、ウ \(x\)、エ \(2\)


検算

\(f(x,y)=1\) として面積を比べます。

\[ \int_1^2(y^2-y)\,dy=\frac73-\frac32=\frac56 \]

\[ \int_1^2x\,dx+\int_2^42\,dx-\int_1^4\sqrt x\,dx=\frac32+4-\frac{14}3=\frac56 \]


### 大問3　球座標による3重積分


#### (6) 球座標の空所補充

問題文 (6)

3 重積分

\[ I=\iiint_V\frac1{1+x^2+y^2+z^2}\,dxdydz,\qquad V:\ x^2+y^2+z^2\leqq 1,\ z\leqq 0 \]

を考える．\(V\) は極座標変換

\[ x=r\sin\theta\cos\varphi,\ y=r\sin\theta\sin\varphi,\ z=r\cos\theta \]

により，

\[ W:\ 0\leqq r\leqq \boxed{\text{カ}},\quad\boxed{\text{キ}}\leqq \theta\leqq \pi,\quad0\leqq \varphi\leqq \boxed{\text{ク}} \]

に対応する．\(I\) の値を計算すると，\(I=\boxed{\text{ケ}}\) となる．このとき，カ から ケ に入るべき適切な数値または数式を答えよ．


ステップ1　範囲を求める

\(r^2\leqq 1\) から \(0\leqq r\leqq 1\) です。\(z=r\cos\theta\leqq 0\) から \(\cos\theta\leqq 0\) なので、\(\dfrac\pi2\leqq \theta\leqq \pi\) です。\(x,y\) の符号に条件はないので、\(0\leqq \varphi\leqq 2\pi\) です。

ステップ2　積分する

ヤコビアンは \(r^2\sin\theta\) です。変数ごとに分けて計算します。

\[ I=\int_0^{2\pi}d\varphi\int_{\pi/2}^\pi\sin\theta\,d\theta\int_0^1\frac{r^2}{1+r^2}\,dr \]

\[ \int_{\pi/2}^\pi\sin\theta\,d\theta=\Bigl[-\cos\theta\Bigr]_{\pi/2}^\pi=1 \]

\[ \int_0^1\frac{r^2}{1+r^2}\,dr=\int_0^1\left(1-\frac1{1+r^2}\right)dr=1-\frac\pi4 \]

\[ I=2\pi\cdot1\cdot\left(1-\frac\pi4\right)=2\pi-\frac{\pi^2}2 \]


答え

カ \(1\)、キ \(\dfrac{\pi}2\)、ク \(2\pi\)、ケ \(2\pi-\dfrac{\pi^2}2\)


検算

値は約 \(6.28-4.93=1.35\) です。被積分関数は \(\dfrac12\) 以上 \(1\) 以下、半球の体積は \(\dfrac{2\pi}3\fallingdotseq2.09\) なので、\(1.05\) と \(2.09\) の間にあり合っています。


注意する点

\(z\leqq 0\) は下半分なので、\(\theta\) の範囲は \(0\) からではなく \(\dfrac\pi2\) からです。\(\theta\) は \(z\) 軸の正の向きから測ります。


### 大問4　陰関数と条件付き極値

問題文 大問4

2 変数関数 \(g(x,y)=x^3+3x^2y+3y^2+1\) について考える．\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) として，以下の設問に答えよ．


#### (7) 陰関数の導関数

問題文 (7)

\(\varphi'(x)\) を \(x,y\) の有理式で表せ．


ステップ1　偏微分する

\[ g_x(x,y)=3x^2+6xy,\qquad g_y(x,y)=3x^2+6y \]

ステップ2　公式に代入する

\[ \varphi'(x)=-\frac{3x(x+2y)}{3(x^2+2y)}=-\frac{x(x+2y)}{x^2+2y} \]


答え

\[ -\dfrac{x(x+2y)}{x^2+2y} \]


検算

両辺を \(x\) で微分すると \(3x^2+6xy+3x^2y'+6yy'=0\) で、\((x^2+2y)y'=-(x^2+2xy)\) となり一致します。


注意する点

分子の \(x\) と分母の \(x^2\) は約分できません。分母は \(x^2+2y\) で、\(x\) でくくれないからです。


#### (8) 陰関数の極値

問題文 (8)

\(\varphi(x)\) の極値をすべて求め，解答欄には「点 \(x=a\) で極大値（または極小値）\(b\) をとる」という形式で答えを記せ．


ステップ1　候補を求める

\(\varphi'(x)=0\) から \(x=0\) または \(x=-2y\) です。

\(x=0\) のとき、\(g(0,y)=3y^2+1>0\) なので、条件をみたす点はありません。

\(x=-2y\) のとき、次の式になります。

\[ g(-2y,y)=-8y^3+12y^3+3y^2+1=4y^3+3y^2+1=(y+1)(4y^2-y+1)=0 \]

\(4y^2-y+1=0\) は判別式が \(1-16<0\) なので実数解をもちません。よって \(y=-1\)、\(x=2\) です。

ステップ2　2次導関数の符号を調べる

\(g_{xx}(x,y)=6x+6y\) なので \(g_{xx}(2,-1)=6\)、\(g_y(2,-1)=12-6=6\) です。

\[ \varphi''(2)=-\frac{g_{xx}(2,-1)}{g_y(2,-1)}=-\frac66=-1<0 \]

負なので極大です。


答え

\(x=2\) で極大値 \(-1\)


検算

\(g(2,-1)=8-12+3+1=0\) なので、点 \((2,-1)\) は曲線の上にあります。


#### (9) ラグランジュの未定乗数法

問題文 (9)

\[ f(x,y)=x+y,\ F(x,y,\lambda)=f(x,y)-\lambda g(x,y) \]

とおくとき，連立方程式

\[ F_x(x,y,\lambda)=0,\quad F_y(x,y,\lambda)=0,\quad g(x,y)=0 \]

の解 \((x,y,\lambda)\) をすべて求めよ．


ステップ1　式を書く

\[ 1=3\lambda(x^2+2xy),\qquad1=3\lambda(x^2+2y) \]

ステップ2　\(\lambda\) を消す

\(\lambda\neq0\) なので \(x^2+2xy=x^2+2y\)、つまり \(y(x-1)=0\) です。

ステップ3　場合分けする

\(x=1\) のとき、\(g(1,y)=3y^2+3y+2=0\) は判別式が \(9-24<0\) なので実数解をもちません。

\(y=0\) のとき、\(g(x,0)=x^3+1=0\) から \(x=-1\) です。

ステップ4　\(\lambda\) を求める

\(x=-1\)、\(y=0\) のとき \(x^2+2xy=1\) なので、\(1=3\lambda\) から \(\lambda=\dfrac13\) です。


答え

\[ \left(-1,0,\dfrac13\right) \]


検算

2つ目の式も \(3\cdot\dfrac13\cdot(1+0)=1\) で成り立ちます。


#### (10) 条件付き極値の判定

問題文 (10)

条件 \(g(x,y)=0\) の下で，関数 \(f(x,y)=x+y\) の極値をすべて求め，解答欄には「点 \((c,d)\) で極大値（または極小値）\(m\) をとる」という形式で答えを記せ．


ステップ1　1変数の関数に直す

候補は \((-1,0)\) で、\(g_y(-1,0)=3\neq0\) です。\(h(x)=x+\varphi(x)\) とおくと \(h''(x)=\varphi''(x)\) です。

ステップ2　条件の式を2回微分する

1回微分して3で割った式は次のとおりです。

\[ x^2+2xy+(x^2+2y)y'=0 \]

もう1回微分します。

\[ 2x+2y+2xy'+(2x+2y')y'+(x^2+2y)y''=0 \]

\[ 2x+2y+4xy'+2(y')^2+(x^2+2y)y''=0 \]

ステップ3　候補の点を代入する

候補の点では \(h'(x)=1+y'=0\) なので \(y'=-1\) です。\(x=-1\)、\(y=0\) を代入します。

\[ -2+0+4+2+y''=0\quad\text{より}\quad y''=-4<0 \]

負なので極大です。値は \(f(-1,0)=-1\) です。


答え

点 \((-1,0)\) で極大値 \(-1\)


検算

公式の解説と同じく、次の式に \(g_{xx}=g_{xy}=-6\)、\(g_{yy}=6\)、\(g_y=3\) を代入しても一致します。

\[ \varphi''(-1)=-\frac{g_{xx}+2g_{xy}y'+g_{yy}(y')^2}{g_y}=-\frac{-6+12+6}3=-4 \]


注意する点

\(g_x=g_y=0\) となる点が曲線の上にあれば、それも候補になります。(8) で \(g=g_x=0\) となる点は \((2,-1)\) だけで、そこでは \(g_y=6\neq0\) なので、この問題にはありません。


### 大問5　線形写像の核と像

問題文 大問5

\(a,b\) を実数の定数とする．

\[ f\left(\begin{bmatrix}x_1\\x_2\\x_3\\x_4\end{bmatrix}\right)=\begin{bmatrix}x_1-4x_2+5x_3+7x_4\\-2x_1+3x_2-x_3-3x_4\\4x_1-x_2+ax_3+bx_4\end{bmatrix} \]

によって定義される線形写像 \(f:\mathbb R^4\to\mathbb R^3\) に対して，以下の設問に答えよ．


#### (11) 像の次元が3になる条件

問題文 (11)

\(f\) の像 \(\operatorname{Im}f\) の次元 \(\dim(\operatorname{Im}f)\) が 3 であるための \(a,b\) の条件を求めよ．


ステップ1　行列を作って行基本変形する

\(x_1,x_2,x_3,x_4\) の係数を並べます。文字を含む行は第3行だけです。

\[ \begin{bmatrix}1&-4&5&7\\-2&3&-1&-3\\4&-1&a&b\end{bmatrix} \]

②＋2×①、③−4×①

\[ \begin{aligned}\text{②：}&\ (-2,\,3,\,-1,\,-3)+2(1,\,-4,\,5,\,7)\\&=(0,\,-5,\,9,\,11)\\\text{③：}&\ (4,\,-1,\,a,\,b)-4(1,\,-4,\,5,\,7)\\&=(0,\,15,\,a - 20,\,b - 28)\end{aligned} \]

\[ \begin{bmatrix}1&-4&5&7\\0&-5&9&11\\0&15&a - 20&b - 28\end{bmatrix} \]

③＋3×②

\[ \begin{aligned}\text{③：}&\ (0,\,15,\,a - 20,\,b - 28)+3(0,\,-5,\,9,\,11)\\&=(0,\,0,\,a + 7,\,b + 5)\end{aligned} \]

\[ \begin{bmatrix}1&-4&5&7\\0&-5&9&11\\0&0&a + 7&b + 5\end{bmatrix} \]

ステップ2　階数が3になる条件を読む

第3行が零行でなければ階数は \(3\) です。零行になるのは \(a+7=0\) かつ \(b+5=0\) のときなので、その否定が条件です。


答え

\(a\neq-7\) または \(b\neq-5\)


検算

\(a=-7\)、\(b=-5\) のとき、第3行はもとの行列で \(4,-1,-7,-5\) です。これは \(-2\)×①\(-3\)×② に等しく、確かに階数が下がります。


注意する点

「または」を「かつ」と書くと誤りになります。\(a=-7\) でも \(b\neq-5\) なら階数は \(3\) です。


#### (12) 核の次元が2になる条件

問題文 (12)

\(a=-7\) とする．\(f\) の核 \(\operatorname{Ker}f\) の次元 \(\dim(\operatorname{Ker}f)\) が 2 になるための \(b\) の条件を求めよ．


ステップ1　階数の条件に直す

\(\dim(\operatorname{Ker}f)=4-\operatorname{rank}A\) なので、\(\operatorname{rank}A=2\) になればよいです。

ステップ2　条件を読む

(11) の最後の行列で \(a=-7\) とすると、第3行は \(0,0,0,b+5\) です。これが零行になる条件は \(b+5=0\) です。


答え

\[ b=-5 \]


検算

\(b=-5\) のとき、零でない行は2つなので、\(\dim(\operatorname{Ker}f)=4-2=2\) です。


#### (13) 核の基底

問題文 (13)

\(a=-7\) とする．次元 \(\dim(\operatorname{Ker}f)\) が 1 であるとき，\(\operatorname{Ker}f\) の基底を１つ求めよ．


ステップ1　条件を確かめる

核の次元が \(1\) なので \(\operatorname{rank}A=3\)、つまり \(b\neq-5\) です。よって第3行を \(b+5\) で割れます。

ステップ2　簡約化する

\[ \begin{bmatrix}1&-4&5&7\\0&-5&9&11\\0&0&0&b + 5\end{bmatrix} \]

③÷\((b + 5)\)

\[ \begin{bmatrix}1&-4&5&7\\0&-5&9&11\\0&0&0&1\end{bmatrix} \]

①−7×③、②−11×③

\[ \begin{aligned}\text{①：}&\ (1,\,-4,\,5,\,7)-7(0,\,0,\,0,\,1)\\&=(1,\,-4,\,5,\,0)\\\text{②：}&\ (0,\,-5,\,9,\,11)-11(0,\,0,\,0,\,1)\\&=(0,\,-5,\,9,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&-4&5&0\\0&-5&9&0\\0&0&0&1\end{bmatrix} \]

②÷\((-5)\)

\[ \begin{bmatrix}1&-4&5&0\\0&1&-\frac{9}{5}&0\\0&0&0&1\end{bmatrix} \]

①＋4×②

\[ \begin{aligned}\text{①：}&\ (1,\,-4,\,5,\,0)+4(0,\,1,\,-\frac{9}{5},\,0)\\&=(1,\,0,\,-\frac{11}{5},\,0)\end{aligned} \]

\[ \begin{bmatrix}1&0&-\frac{11}{5}&0\\0&1&-\frac{9}{5}&0\\0&0&0&1\end{bmatrix} \]

ステップ3　解を書く

\(x_1=\dfrac{11}5x_3\)、\(x_2=\dfrac95x_3\)、\(x_4=0\) です。分数をなくすため \(x_3=5\) とします。


答え

\[ \left(\begin{bmatrix}11\\9\\5\\0\end{bmatrix}\right) \]


検算

\(x_4=0\) なので、\(b\) の値によらず次の式が成り立ちます。

\[ \begin{bmatrix}1&-4&5&7\\-2&3&-1&-3\\4&-1&-7&b\end{bmatrix}\begin{bmatrix}11\\9\\5\\0\end{bmatrix}=\begin{bmatrix}0\\0\\0\end{bmatrix} \]


注意する点

\(b\) が残っていても、\(x_4=0\) となるので答えに \(b\) は出てきません。


### 大問6　表現行列と基底変換

問題文 大問6

\(p,q\) を実数とし，

\[ \boldsymbol{a}_1=\begin{bmatrix}1\\3\\2\end{bmatrix},\ \boldsymbol{a}_2=\begin{bmatrix}0\\2\\1\end{bmatrix},\ \boldsymbol{b}_1=\begin{bmatrix}p\\1\\0\end{bmatrix},\ \boldsymbol{b}_2=\begin{bmatrix}q\\0\\1\end{bmatrix} \]

とする．そして，\(W=\langle\boldsymbol{a}_1,\boldsymbol{a}_2\rangle\)，\(\mathcal A=(\boldsymbol{a}_1,\boldsymbol{a}_2)\)，\(\mathcal B=(\boldsymbol{b}_1,\boldsymbol{b}_2)\) とし，

\[ g\left(\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\right)=\begin{bmatrix}x_1+3x_2\\-2x_2+6x_3\\x_1+x_2+2x_3\end{bmatrix} \]

によって線形変換 \(g:\mathbb R^3\to\mathbb R^3\) を定め，\(\mathcal C=(g(\boldsymbol{a}_1),g(\boldsymbol{a}_2))\) とするとき，以下の設問に答えよ．


#### (14) 部分空間の基底になる条件

問題文 (14)

\(\mathcal B\) が \(W\) の１つの基底となるように，\(p,q\) の値を定めよ．以下，\(p,q\) をこれらの値とする．


ステップ1　係数を第2成分と第3成分から決める

\(\boldsymbol{b}_1,\boldsymbol{b}_2\) の第2成分は \(1,0\)、第3成分は \(0,1\) です。そのため、\(\boldsymbol{a}_1\) や \(\boldsymbol{a}_2\) を \(\boldsymbol{b}_1,\boldsymbol{b}_2\) の1次結合で書くとき、係数は第2成分と第3成分そのものになります。

\[ \boldsymbol{a}_1=3\boldsymbol{b}_1+2\boldsymbol{b}_2,\qquad\boldsymbol{a}_2=2\boldsymbol{b}_1+\boldsymbol{b}_2 \]

ステップ2　第1成分を比べる

\[ 3p+2q=1,\qquad2p+q=0 \]

2つ目から \(q=-2p\) です。1つ目に代入すると \(3p-4p=1\) なので、\(p=-1\)、\(q=2\) です。

ステップ3　基底になることを確かめる

このとき \(\boldsymbol{a}_1,\boldsymbol{a}_2\) は \(\langle\boldsymbol{b}_1,\boldsymbol{b}_2\rangle\) に入ります。どちらの空間も2次元なので、\(W=\langle\boldsymbol{b}_1,\boldsymbol{b}_2\rangle\) です。


答え

\[ p=-1,\ q=2 \]


検算

\(3\boldsymbol{b}_1+2\boldsymbol{b}_2\) の第1成分は \(-3+4=1\)、\(2\boldsymbol{b}_1+\boldsymbol{b}_2\) の第1成分は \(-2+2=0\) で、\(\boldsymbol{a}_1,\boldsymbol{a}_2\) と一致します。


#### (15) 座標

問題文 (15)

基底 \(\mathcal B\) に関する \(\boldsymbol{a}_1,\boldsymbol{a}_2\) の座標 \([\boldsymbol{a}_1]_{\mathcal B},[\boldsymbol{a}_2]_{\mathcal B}\) を求めよ．


ステップ1　1次結合の係数を読む

(14) で求めた式の係数を縦に並べます。

\[ \boldsymbol{a}_1=3\boldsymbol{b}_1+2\boldsymbol{b}_2,\qquad\boldsymbol{a}_2=2\boldsymbol{b}_1+\boldsymbol{b}_2 \]


答え

\[ [\boldsymbol{a}_1]_{\mathcal B}=\begin{bmatrix}3\\2\end{bmatrix},\qquad[\boldsymbol{a}_2]_{\mathcal B}=\begin{bmatrix}2\\1\end{bmatrix} \]


検算

\[ \begin{bmatrix}-1&2\\1&0\\0&1\end{bmatrix}\begin{bmatrix}3&2\\2&1\end{bmatrix}=\begin{bmatrix}1&0\\3&2\\2&1\end{bmatrix} \]


#### (16) 基底変換行列

問題文 (16)

基底 \(\mathcal A\) から基底 \(\mathcal C\) への基底変換行列を求めよ．


ステップ1　\(g(\boldsymbol{a}_1),g(\boldsymbol{a}_2)\) を計算する

\[ g(\boldsymbol{a}_1)=\begin{bmatrix}1+9\\-6+12\\1+3+4\end{bmatrix}=\begin{bmatrix}10\\6\\8\end{bmatrix},\qquad g(\boldsymbol{a}_2)=\begin{bmatrix}0+6\\-4+6\\0+2+2\end{bmatrix}=\begin{bmatrix}6\\2\\4\end{bmatrix} \]

ステップ2　簡約化する

求める行列 \(M\) は \([\,g(\boldsymbol{a}_1)\ g(\boldsymbol{a}_2)\,]=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\,]M\) をみたします。

\[ \left[\begin{array}{rr|rr}1&0&10&6\\3&2&6&2\\2&1&8&4\end{array}\right] \]

②−3×①、③−2×①

\[ \begin{aligned}\text{②：}&\ (3,\,2,\,6,\,2)-3(1,\,0,\,10,\,6)\\&=(0,\,2,\,-24,\,-16)\\\text{③：}&\ (2,\,1,\,8,\,4)-2(1,\,0,\,10,\,6)\\&=(0,\,1,\,-12,\,-8)\end{aligned} \]

\[ \left[\begin{array}{rr|rr}1&0&10&6\\0&2&-24&-16\\0&1&-12&-8\end{array}\right] \]

②と③を入れ替える。

\[ \left[\begin{array}{rr|rr}1&0&10&6\\0&1&-12&-8\\0&2&-24&-16\end{array}\right] \]

③−2×②

\[ \begin{aligned}\text{③：}&\ (0,\,2,\,-24,\,-16)-2(0,\,1,\,-12,\,-8)\\&=(0,\,0,\,0,\,0)\end{aligned} \]

\[ \left[\begin{array}{rr|rr}1&0&10&6\\0&1&-12&-8\\0&0&0&0\end{array}\right] \]

右側の上の2行が \(M\) です。


答え

\[ \begin{bmatrix}10&6\\-12&-8\end{bmatrix} \]


検算

\[ \begin{bmatrix}1&0\\3&2\\2&1\end{bmatrix}\begin{bmatrix}10&6\\-12&-8\end{bmatrix}=\begin{bmatrix}10&6\\6&2\\8&4\end{bmatrix} \]


注意する点

この \(M\) は、\(g:W\to W\) の基底 \(\mathcal A\) に関する表現行列でもあります。\(g(\boldsymbol{a}_1),g(\boldsymbol{a}_2)\) を \(\boldsymbol{a}_1,\boldsymbol{a}_2\) で表した係数だからです。


#### (17) 基底 \(\mathcal B\) に関する表現行列

問題文 (17)

\(g(W)=W\) であるから，\(g\) は \(W\) の線形変換 \(g:W\to W\) とみなせる．このとき，\(g:W\to W\) の基底 \(\mathcal B\) に関する表現行列を求めよ．


ステップ1　\(g(\boldsymbol{b}_1),g(\boldsymbol{b}_2)\) を計算する

\[ g(\boldsymbol{b}_1)=\begin{bmatrix}-1+3\\-2\\-1+1\end{bmatrix}=\begin{bmatrix}2\\-2\\0\end{bmatrix},\qquad g(\boldsymbol{b}_2)=\begin{bmatrix}2\\6\\2+2\end{bmatrix}=\begin{bmatrix}2\\6\\4\end{bmatrix} \]

ステップ2　\(\boldsymbol{b}_1,\boldsymbol{b}_2\) の1次結合で書く

(14) と同じ理由で、係数は第2成分と第3成分そのものです。

\[ g(\boldsymbol{b}_1)=-2\boldsymbol{b}_1+0\boldsymbol{b}_2,\qquad g(\boldsymbol{b}_2)=6\boldsymbol{b}_1+4\boldsymbol{b}_2 \]

ステップ3　係数を列に並べる

\(g(\boldsymbol{b}_1)\) の係数 \(-2,0\) を第1列に、\(g(\boldsymbol{b}_2)\) の係数 \(6,4\) を第2列に書きます。


答え

\[ \begin{bmatrix}-2&6\\0&4\end{bmatrix} \]


検算

第1成分も合います。\(-2\cdot(-1)=2\)、\(6\cdot(-1)+4\cdot2=2\) です。


別の解き方

(15) の座標を並べた行列 \(P\) と (16) の \(M\) を使うと、\(PMP^{-1}\) でも求まります。

\[ P=\begin{bmatrix}3&2\\2&1\end{bmatrix},\qquad P^{-1}=\begin{bmatrix}-1&2\\2&-3\end{bmatrix} \]

\[ \begin{bmatrix}3&2\\2&1\end{bmatrix}\begin{bmatrix}10&6\\-12&-8\end{bmatrix}\begin{bmatrix}-1&2\\2&-3\end{bmatrix}=\begin{bmatrix}-2&6\\0&4\end{bmatrix} \]


### 大問7　固有値と微分方程式

問題文 大問7

3 次正方行列 \(M=\begin{bmatrix}1&-2&2\\1&-2&1\\1&-1&0\end{bmatrix}\) に対して，以下の設問に答えよ．


#### (18) 固有値

問題文 (18)

\(M\) の固有値をすべて求めよ．


ステップ1　共通因数を作る

第1列に第2列を足すと、第1列が \(\lambda+1,\lambda+1,0\) になります。

\[ \begin{vmatrix}\lambda-1&2&-2\\-1&\lambda+2&-1\\-1&1&\lambda\end{vmatrix}=\begin{vmatrix}\lambda+1&2&-2\\\lambda+1&\lambda+2&-1\\0&1&\lambda\end{vmatrix}=(\lambda+1)\begin{vmatrix}1&2&-2\\1&\lambda+2&-1\\0&1&\lambda\end{vmatrix} \]

ステップ2　展開する

②−① を行い、第1列で展開します。

\[ (\lambda+1)\begin{vmatrix}1&2&-2\\0&\lambda&1\\0&1&\lambda\end{vmatrix}=(\lambda+1)(\lambda^2-1)=(\lambda+1)^2(\lambda-1) \]


答え

\[ -1,\ 1 \]


検算

固有値の和 \(-1-1+1=-1\) は、対角成分の和 \(1-2+0=-1\) と一致します。


#### (19) 固有空間の基底

問題文 (19)

\(M\) の最大の固有値に対する固有空間の基底を１つ求めよ．


ステップ1　固有値 \(1\) の連立方程式を解く

\((E-M)\boldsymbol{x}=\boldsymbol{0}\) を解きます。

\[ \begin{bmatrix}0&2&-2\\-1&3&-1\\-1&1&1\end{bmatrix} \]

①と③を入れ替える。

\[ \begin{bmatrix}-1&1&1\\-1&3&-1\\0&2&-2\end{bmatrix} \]

①÷\((-1)\)

\[ \begin{bmatrix}1&-1&-1\\-1&3&-1\\0&2&-2\end{bmatrix} \]

②＋①

\[ \begin{aligned}\text{②：}&\ (-1,\,3,\,-1)+(1,\,-1,\,-1)\\&=(0,\,2,\,-2)\end{aligned} \]

\[ \begin{bmatrix}1&-1&-1\\0&2&-2\\0&2&-2\end{bmatrix} \]

③−②

\[ \begin{aligned}\text{③：}&\ (0,\,2,\,-2)-(0,\,2,\,-2)\\&=(0,\,0,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&-1&-1\\0&2&-2\\0&0&0\end{bmatrix} \]

②÷2

\[ \begin{bmatrix}1&-1&-1\\0&1&-1\\0&0&0\end{bmatrix} \]

①＋②

\[ \begin{aligned}\text{①：}&\ (1,\,-1,\,-1)+(0,\,1,\,-1)\\&=(1,\,0,\,-2)\end{aligned} \]

\[ \begin{bmatrix}1&0&-2\\0&1&-1\\0&0&0\end{bmatrix} \]

ステップ2　解を書く

\(x_1=2x_3\)、\(x_2=x_3\) です。\(x_3=1\) とします。


答え

\[ \left(\begin{bmatrix}2\\1\\1\end{bmatrix}\right) \]


検算

\[ \begin{bmatrix}1&-2&2\\1&-2&1\\1&-1&0\end{bmatrix}\begin{bmatrix}2\\1\\1\end{bmatrix}=\begin{bmatrix}2\\1\\1\end{bmatrix} \]


#### (20) 連立微分方程式の初期値問題

問題文 (20)

ベクトル値関数 \(\boldsymbol{x}(t)=\begin{bmatrix}x_1(t)\\x_2(t)\\x_3(t)\end{bmatrix}\) に対する斉次線形微分方程式 \(\boldsymbol{x}'(t)=M\boldsymbol{x}(t)\) の解 \(\boldsymbol{x}(t)\) のうち，初期条件 \(\boldsymbol{x}(0)=\begin{bmatrix}1\\2\\3\end{bmatrix}\) をみたす解 \(\boldsymbol{x}(t)\) の第 1 成分 \(x_1(t)\) を求めよ．


ステップ1　固有値 \(-1\) の固有空間を求める

\((-E-M)\boldsymbol{x}=\boldsymbol{0}\) を解きます。

\[ \begin{bmatrix}-2&2&-2\\-1&1&-1\\-1&1&-1\end{bmatrix} \]

①÷\((-2)\)

\[ \begin{bmatrix}1&-1&1\\-1&1&-1\\-1&1&-1\end{bmatrix} \]

②＋①、③＋①

\[ \begin{aligned}\text{②：}&\ (-1,\,1,\,-1)+(1,\,-1,\,1)\\&=(0,\,0,\,0)\\\text{③：}&\ (-1,\,1,\,-1)+(1,\,-1,\,1)\\&=(0,\,0,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&-1&1\\0&0&0\\0&0&0\end{bmatrix} \]

\(x_1=x_2-x_3\) なので、基底として次の2本がとれます。

\[ \begin{bmatrix}1\\1\\0\end{bmatrix},\qquad\begin{bmatrix}-1\\0\\1\end{bmatrix} \]

ステップ2　初期値を固有ベクトルで表す

\[ \begin{bmatrix}1\\2\\3\end{bmatrix}=C_1\begin{bmatrix}2\\1\\1\end{bmatrix}+C_2\begin{bmatrix}1\\1\\0\end{bmatrix}+C_3\begin{bmatrix}-1\\0\\1\end{bmatrix} \]

成分を比べます。

\[ 2C_1+C_2-C_3=1,\qquad C_1+C_2=2,\qquad C_1+C_3=3 \]

\(C_2=2-C_1\)、\(C_3=3-C_1\) を1つ目に代入すると \(2C_1-1=1\) なので、\(C_1=1\)、\(C_2=1\)、\(C_3=2\) です。

ステップ3　解を書く

\(M\boldsymbol{p}=\lambda\boldsymbol{p}\) のとき、\(e^{\lambda t}\boldsymbol{p}\) を \(t\) で微分すると \(\lambda e^{\lambda t}\boldsymbol{p}=M(e^{\lambda t}\boldsymbol{p})\) となり、微分方程式の解になります。各項にこの指数関数を付けます。

\[ \boldsymbol{x}(t)=e^t\begin{bmatrix}2\\1\\1\end{bmatrix}+e^{-t}\left(\begin{bmatrix}1\\1\\0\end{bmatrix}+2\begin{bmatrix}-1\\0\\1\end{bmatrix}\right) \]

第1成分は \(2e^t+(1-2)e^{-t}\) です。


答え

\[ 2e^t-e^{-t} \]


検算

\(x_1(0)=2-1=1\) で、初期条件と合います。\(x_1'(0)=2+1=3\) で、\(M\boldsymbol{x}(0)\) の第1成分 \(1-4+6=3\) とも一致します。


注意する点

\(M\) は対角化できるので、この方法が使えます。固有ベクトルの選び方が違うと \(C_2,C_3\) の値は変わりますが、\(x_1(t)\) は同じです。


## 原稿メモ（ページには載せない）

- 期末対策ページ（数学演習第二_期末対策.md）と同じ形式の元原稿です。「検算」「注意する点」は普通の段落で、囲みにはしていません。
- 問題文は問題用紙の写し、答えは公式解答と照合済みです。解き方の文章と検算は書き下ろしです。
- 図は［図：…］の行に描く内容を書いています。
- 公式の解説 (15) に「\(\boldsymbol{a}_1=2\boldsymbol{b}_1+\boldsymbol{b}_2\)」とありますが、\(\boldsymbol{a}_2=2\boldsymbol{b}_1+\boldsymbol{b}_2\) の誤植です。この原稿では正しい形で書いています。
