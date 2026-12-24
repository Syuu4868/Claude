数学演習第二 2024年度 期末統一試験 過去問解説
数学演習第二　2024年度（令和6年度）期末統一試験　2025年1月29日実施・90分・20問　出典：演習サイトの問題用紙・解答・解説

# 2024年度 期末統一試験 過去問解説

第1部で20問の分野と答えを一覧にし、第2部でこの年度に使う公式と手順をまとめ、第3部で1問ずつ途中の計算まで解きます。解答用紙には答えだけを書く試験なので、各問の「答え」は解答用紙に書く形にそろえています。

行基本変形では、行を上から ①、②、③ と呼び、「②−2×①」のように毎回の操作と計算を書いています。

原本の PDF：<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam2-p.pdf">問題</a>、<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam2-s.pdf">解答</a>、<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2024/2024-s-exam2-com.pdf">解説</a>


## 第1部　出題の全体像

### 出題の一覧

「対策ページの項目」は、期末対策ページの「番号ごとの解き方」の項目です。

| 大問 | 小問 | 内容 | 対策ページの項目 |
|---|---|---|---|
| 1 | (1) | 累次積分（三角形の領域） | B1 累次積分 |
| 1 | (2) | 累次積分（部分積分） | B1 累次積分 |
| 1 | (3) | 極座標 | B4 極座標 |
| 1 | (4) | 1次式による変数変換 | B3 1次式の変数変換 |
| 2 | (5) | 極座標の空所補充 | B4 極座標 |
| 3 | (6) | 3変数のヤコビアン | B6 指定された変換 |
| 4 | (7) | 陰関数の導関数 | A1 陰関数の導関数 |
| 4 | (8) | 接線の方程式 | A1 陰関数の導関数 |
| 4 | (9) | ラグランジュの未定乗数法 | A3 未定乗数法の候補 |
| 4 | (10) | 条件付き極値の判定 | A4 条件付き極値の判定 |
| 5 | (11) | 像に入る条件 | C3 像に入る条件 |
| 5 | (12) | 核の基底 | C2 核の基底 |
| 5 | (13) | 像と核の共通部分の次元 | C3 像に入る条件 |
| 6 | (14) | 基底に関する表現行列 | D3 基底に関する表現行列 |
| 6 | (15) | 部分空間の基底になる条件 | D4 部分空間の基底と写像 |
| 6 | (16) | 基底変換行列 | D2 座標と基底変換行列 |
| 6 | (17) | 行き先の基底を替えた表現行列 | D4 部分空間の基底と写像 |
| 7 | (18) | 固有値 | E1 固有値 |
| 7 | (19) | 固有空間の基底 | E2 固有空間の基底 |
| 7 | (20) | \(A^n\) の成分 | E4 対角化の応用 |

### 答えの一覧

自分で解いたあとの答え合わせ用です。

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


## 第2部　使う公式と手順

この年度の20問で使うものだけを、出題の分野ごとにまとめています。

| 場面 | 公式と手順 | 使う問題 |
|---|---|---|
| 陰関数の導関数 | \(\varphi'(x)=-\dfrac{g_x(x,y)}{g_y(x,y)}\)。接線は \(y=\varphi'(a)(x-a)+b\) | (7)(8) |
| 未定乗数法の候補 | \(f_x=\lambda g_x\)、\(f_y=\lambda g_y\)、\(g=0\) を連立する。先に \(\lambda\) を消す | (9) |
| 条件付き極値の判定 | \(h(x)=f(x,\varphi(x))\) とおき、候補の点での \(h''(x)\) の符号で決める。\(\varphi''(x)\) は \(g(x,\varphi(x))=0\) を2回微分して求める | (10) |
| 累次積分 | \(D\) を \(a\leqq x\leqq b\)、\(\varphi_1(x)\leqq y\leqq \varphi_2(x)\) と書き、\(\displaystyle\int_a^bdx\int_{\varphi_1(x)}^{\varphi_2(x)}f(x,y)\,dy\) を内側から計算する | (1)(2) |
| 1次式の変数変換 | \(u,v\) を1次式でおき、\(\dfrac{\partial(x,y)}{\partial(u,v)}=\left(\dfrac{\partial(u,v)}{\partial(x,y)}\right)^{-1}\) の絶対値を掛ける | (4) |
| 極座標 | \(x=r\cos\theta\)、\(y=r\sin\theta\)、\(dxdy=r\,drd\theta\) | (3)(5) |
| 指定された変換 | もとの変数を新しい変数で表してヤコビアンを計算し、不等式に代入して新しい範囲を求める | (6) |
| 核の基底 | \(A\boldsymbol{x}=\boldsymbol{0}\) を解く。簡約行列から自由な変数を選び、解をベクトルで書く | (12) |
| 像に入る条件 | \(\boldsymbol{b}\in\operatorname{Im}f\) は、\(A\boldsymbol{x}=\boldsymbol{b}\) が解をもつことと同じ。拡大係数行列を行基本変形する | (11)(13) |
| 座標と基底変換行列 | \(\mathcal A\) から \(\mathcal B\) への基底変換行列 \(P\) は \([\,\boldsymbol{b}_1\ \boldsymbol{b}_2\cdots]=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\cdots]P\) をみたす行列。\([A\,|\,B]\) を簡約化して右側を読む | (16) |
| 基底に関する表現行列 | \(f(\boldsymbol{a}_j)\) を行き先の基底の1次結合で書き、その係数を第 \(j\) 列に並べる | (14) |
| 部分空間の基底と写像 | \([\,\boldsymbol{b}_1\ \boldsymbol{b}_2\,|\,\boldsymbol{c}_1\ \boldsymbol{c}_2\,]\) を簡約化し、\(\boldsymbol{c}_1,\boldsymbol{c}_2\in W\) の条件を読む。行き先の基底を \(\mathcal B\) から \(\mathcal C\) に替えると、表現行列は \(Q^{-1}F\)（\(Q\) は \(\mathcal B\) から \(\mathcal C\) への基底変換行列） | (15)(17) |
| 固有値 | \(|\lambda E-A|=0\) を解く。固有値の和は対角成分の和に等しい | (18) |
| 固有空間の基底 | \((\lambda E-A)\boldsymbol{x}=\boldsymbol{0}\) を解く | (19) |
| 対角化の応用 | \(A^n=P(P^{-1}AP)^nP^{-1}\)。1つの列だけなら、その基本ベクトルを固有ベクトルの1次結合で書いて \(A^n\) を掛ける | (20) |


## 第3部　問題の解き方

問題文は問題用紙のとおりです。


### 大問1　重積分の計算

問題文 大問1

次の 2 重積分の値を計算せよ．


#### (1) 累次積分（三角形の領域）

問題文 (1)

\[ \iint_D(x+y)\,dxdy,\qquad D:\ x\leqq 1,\ y\geqq 0,\ x-y\geqq 0 \]


ステップ1　範囲を書く

\(y\geqq 0\) と \(y\leqq x\) から \(0\leqq y\leqq x\) です。このような \(y\) があるのは \(x\geqq 0\) のときなので、次のように書けます。

\[ D:\ 0\leqq x\leqq 1,\quad0\leqq y\leqq x \]

ステップ2　積分する

\[ \int_0^x(x+y)\,dy=\left[xy+\frac{y^2}2\right]_{y=0}^{y=x}=x^2+\frac{x^2}2=\frac32x^2 \]

\[ \iint_D(x+y)\,dxdy=\int_0^1\frac32x^2\,dx=\left[\frac{x^3}2\right]_0^1=\frac12 \]


答え

\[ \dfrac12 \]


検算

先に \(x\) で積分しても同じ値になります。\(D\) は \(0\leqq y\leqq 1\)、\(y\leqq x\leqq 1\) です。

\[ \int_0^1dy\int_y^1(x+y)\,dx=\int_0^1\left(\frac12+y-\frac32y^2\right)dy=\frac12+\frac12-\frac12=\frac12 \]


#### (2) 累次積分（部分積分）

問題文 (2)

\[ \iint_De^y\,dxdy,\qquad D:\ y\leqq 1,\ y\leqq x\leqq 2y \]


ステップ1　範囲を書く

\(y\leqq 2y\) となるのは \(y\geqq 0\) のときです。\(x\) の範囲が \(y\) の式で与えられているので、先に \(x\) で積分します。

\[ D:\ 0\leqq y\leqq 1,\quad y\leqq x\leqq 2y \]

ステップ2　積分する

\(e^y\) は \(x\) について定数なので、内側は幅 \(2y-y=y\) を掛けるだけです。

\[ \iint_De^y\,dxdy=\int_0^1dy\int_y^{2y}e^y\,dx=\int_0^1ye^y\,dy \]

\[ =\Bigl[ye^y\Bigr]_0^1-\int_0^1e^y\,dy=e-(e-1)=1 \]


答え

\[ 1 \]


検算

\(ye^y\) の原始関数は \((y-1)e^y\) で、微分すると \(e^y+(y-1)e^y=ye^y\) に戻ります。\(0-(-1)=1\) です。


注意する点

先に \(y\) で積分すると、\(y\) の範囲が \(x\leqq 1\) と \(x\geqq 1\) で変わり、2つの積分になります。


#### (3) 極座標

問題文 (3)

\[ \iint_Dxy\,dxdy,\qquad D:\ x^2+y^2\leqq 1,\ 0\leqq y\leqq x \]


ステップ1　範囲を極座標で書く

\(x=r\cos\theta\)、\(y=r\sin\theta\) とおきます。\(x^2+y^2\leqq 1\) は \(0\leqq r\leqq 1\) です。\(0\leqq y\leqq x\) は \(0\leqq \sin\theta\leqq \cos\theta\) なので、\(0\leqq \theta\leqq \dfrac\pi4\) です。

ステップ2　積分する

\(xy=r^2\cos\theta\sin\theta\) に、\(dxdy=r\,drd\theta\) の \(r\) を掛けます。

\[ \iint_Dxy\,dxdy=\int_0^{\pi/4}\cos\theta\sin\theta\,d\theta\int_0^1r^3\,dr \]

\[ =\left[\frac{\sin^2\theta}2\right]_0^{\pi/4}\cdot\left[\frac{r^4}4\right]_0^1=\frac14\cdot\frac14=\frac1{16} \]


答え

\[ \dfrac1{16} \]


検算

\(xy\) は直線 \(y=x\) について対称なので、答えは第1象限の四分円での積分の半分です。四分円では \(\displaystyle\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta=\frac12\) なので値は \(\dfrac18\) で、その半分は \(\dfrac1{16}\) です。


注意する点

\(r\) を掛け忘れると \(\displaystyle\int_0^1r^2\,dr\) になり、値が \(\dfrac1{12}\) になってしまいます。


#### (4) 1次式による変数変換

問題文 (4)

\[ \iint_D\frac{dxdy}{1+(2x-y)^2},\qquad D:\ 0\leqq 2x-y\leqq 1,\ 0\leqq x-2y\leqq 2x-y+1 \]


ステップ1　変数変換する

\(u=2x-y\)、\(v=x-2y\) とおくと、範囲は \(0\leqq u\leqq 1\)、\(0\leqq v\leqq u+1\) です。

\[ \frac{\partial(u,v)}{\partial(x,y)}=\begin{vmatrix}2&-1\\1&-2\end{vmatrix}=-3,\qquad\frac{\partial(x,y)}{\partial(u,v)}=-\frac13 \]

ステップ2　\(v\) から積分する

\(v\) の上端に \(u\) があるので、先に \(v\) で積分します。

\[ \iint_D\frac{dxdy}{1+(2x-y)^2}=\frac13\int_0^1du\int_0^{u+1}\frac{dv}{1+u^2}=\frac13\int_0^1\frac{1+u}{1+u^2}\,du \]

ステップ3　2つに分ける

\[ \int_0^1\frac{du}{1+u^2}=\Bigl[\operatorname{Tan}^{-1}u\Bigr]_0^1=\frac\pi4,\qquad\int_0^1\frac u{1+u^2}\,du=\left[\frac12\log(1+u^2)\right]_0^1=\frac12\log2 \]

\[ \frac13\left(\frac\pi4+\frac12\log2\right)=\frac\pi{12}+\frac16\log2 \]


答え

\[ \dfrac{\pi}{12}+\dfrac16\log2 \]


検算

\(0\leqq u\leqq 1\) では \(1\leqq \dfrac{1+u}{1+u^2}\leqq \dfrac{1+\sqrt2}2\fallingdotseq1.21\) なので、答えは \(0.333\) と \(0.403\) の間です。\(\dfrac\pi{12}+\dfrac16\log2\fallingdotseq0.262+0.116=0.377\) はこれに合います。


### 大問2　極座標の範囲


#### (5) 極座標の空所補充

問題文 (5)

\(xy\) 平面内の領域 \(D=\{(x,y)\mid y\geqq 0,\ 1\leqq x^2+y^2\leqq 2x\}\) と連続関数 \(f(x,y)\) に対して，\((r,\theta)\) を極座標とすると，

\[ \iint_Df(x,y)\,dxdy=\int_0^{\boxed{\text{ア}}}d\theta\int_{\boxed{\text{イ}}}^{\boxed{\text{ウ}}}f(r\cos\theta,r\sin\theta)\cdot\boxed{\text{エ}}\,dr \]

が成り立つ．ア から エ に入るべき適切な数値または数式を答えよ．


ステップ1　\(r\) の範囲を求める

\(x^2+y^2=r^2\)、\(2x=2r\cos\theta\) を代入します。

\[ 1\leqq r^2\leqq 2r\cos\theta\quad\text{より}\quad1\leqq r\leqq 2\cos\theta \]


［図：横軸 x（−1〜2）、縦軸 y（0〜1）。原点中心で半径1の円と、中心 (1,0) で半径1の円をかき、小さいほうの円の外側で大きいほう（中心 (1,0)）の内側、かつ y≧0 の部分を塗る。交点 (1/2, √3/2) と原点を結び、x 軸との角を π/3 と書く］

ステップ2　\(\theta\) の範囲を求める

この \(r\) があるのは \(1\leqq 2\cos\theta\)、つまり \(\cos\theta\geqq \dfrac12\) のときです。\(y\geqq 0\) から \(0\leqq \theta\leqq \pi\) なので、合わせて \(0\leqq \theta\leqq \dfrac\pi3\) です。

ステップ3　ヤコビアンを書く

\(dxdy=r\,drd\theta\) なので、エは \(r\) です。


答え

ア \(\dfrac{\pi}3\)、イ \(1\)、ウ \(2\cos\theta\)、エ \(r\)


検算

2つの円の交点を直接求めます。\(x^2+y^2=1\) と \(x^2+y^2=2x\) から \(x=\dfrac12\)、\(y=\dfrac{\sqrt3}2\) で、この点の偏角は \(\dfrac\pi3\) です。


注意する点

円 \(x^2+y^2=2x\) だけなら \(\theta\) の上端は \(\dfrac\pi2\) ですが、ここでは \(r\geqq 1\) の条件があるので \(\dfrac\pi3\) になります。


### 大問3　指定された変数変換（3重積分）


#### (6) 3変数のヤコビアン

問題文 (6)

3 重積分

\[ I=\iiint_Vx^2yz\,dxdydz,\qquad V:\ 1\leqq x\leqq 2,\ 1\leqq xy\leqq 2,\ 1\leqq xyz\leqq 2 \]

を考える．変数変換 \(s=x,\ t=xy,\ u=xyz\) に対して，ヤコビアン \(\dfrac{\partial(x,y,z)}{\partial(s,t,u)}\) を \(s,t,u\) の式で表すと \(\dfrac{\partial(x,y,z)}{\partial(s,t,u)}=\boxed{\text{カ}}\) となり，これを用いて \(I\) の値を計算すると \(I=\boxed{\text{キ}}\) となる．カ と キ に入るべき適切な数値または数式を答えよ．


ステップ1　\(x,y,z\) を \(s,t,u\) で表す

\[ x=s,\qquad y=\frac tx=\frac ts,\qquad z=\frac u{xy}=\frac ut \]

ステップ2　ヤコビアンを計算する

三角行列になるので、対角成分の積が行列式です。

\[ \frac{\partial(x,y,z)}{\partial(s,t,u)}=\begin{vmatrix}1&0&0\\-\frac t{s^2}&\frac1s&0\\0&-\frac u{t^2}&\frac1t\end{vmatrix}=1\cdot\frac1s\cdot\frac1t=\frac1{st} \]

ステップ3　積分する

\(x^2yz=x\cdot xyz=su\) です。範囲は \(s,t,u\) のどれも \(1\) から \(2\) です。

\[ I=\int_1^2ds\int_1^2dt\int_1^2su\cdot\frac1{st}\,du=\int_1^2ds\int_1^2\frac{dt}t\int_1^2u\,du \]

\[ =1\cdot\log2\cdot\frac{4-1}2=\frac32\log2 \]


答え

カ \(\dfrac1{st}\)、キ \(\dfrac32\log2\)


検算

逆向きのヤコビアンを計算して逆数をとっても一致します。

\[ \frac{\partial(s,t,u)}{\partial(x,y,z)}=\begin{vmatrix}1&0&0\\y&x&0\\yz&xz&xy\end{vmatrix}=x\cdot xy=st \]


### 大問4　陰関数と条件付き極値

問題文 大問4

2 変数関数 \(g(x,y)=4x^2+y^2+4xy+3x-4\) について考える．\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) として，以下の設問に答えよ．


#### (7) 陰関数の導関数

問題文 (7)

\(\varphi'(x)\) を \(x,y\) の有理式で表せ．


ステップ1　偏微分する

\[ g_x(x,y)=8x+4y+3,\qquad g_y(x,y)=4x+2y \]

ステップ2　公式に代入する

\[ \varphi'(x)=-\frac{g_x(x,y)}{g_y(x,y)}=-\frac{8x+4y+3}{4x+2y} \]


答え

\[ -\dfrac{8x+4y+3}{4x+2y} \]


検算

両辺を \(x\) で微分しても同じ式になります。

\[ 8x+2yy'+4y+4xy'+3=0\quad\text{より}\quad(4x+2y)y'=-(8x+4y+3) \]


#### (8) 接線の方程式

問題文 (8)

曲線 \(g(x,y)=0\) 上の点 \((0,2)\) における接線の方程式を \(y=ax+b\) の形で求めよ．


ステップ1　傾きを求める

(7) に \(x=0\)、\(y=2\) を代入します。

\[ \varphi'(0)=-\frac{0+8+3}{0+4}=-\frac{11}4 \]

ステップ2　接線を書く

\[ y=-\frac{11}4(x-0)+2 \]


答え

\[ y=-\dfrac{11}4x+2 \]


検算

\(g(0,2)=0+4+0+0-4=0\) なので、点 \((0,2)\) は曲線の上にあります。


#### (9) ラグランジュの未定乗数法

問題文 (9)

\[ f(x,y)=x+2y,\ F(x,y,\lambda)=f(x,y)-\lambda g(x,y) \]

とおく．ある実数 \(\lambda\) が存在して

\[ F_x(x,y,\lambda)=0,\quad F_y(x,y,\lambda)=0,\quad g(x,y)=0 \]

が成り立つような \((x,y)\) をすべて求めよ．


ステップ1　式を書く

\[ 1=\lambda(8x+4y+3),\qquad2=\lambda(4x+2y) \]

ステップ2　\(\lambda\) を消す

2つ目の式を2で割ると \(1=\lambda(2x+y)\) です。\(\lambda\neq0\) なので、右辺どうしを比べて \(\lambda\) で割ります。

\[ 8x+4y+3=2x+y\quad\text{より}\quad y=-2x-1 \]

ステップ3　条件に代入する

\(4x^2+4xy+y^2=(2x+y)^2\) と書けることを使います。\(2x+y=-1\) なので、次のようになります。

\[ g(x,y)=(2x+y)^2+3x-4=1+3x-4=3x-3=0 \]

よって \(x=1\)、\(y=-3\) です。


答え

\[ (1,-3) \]


検算

\((1,-3)\) では \(8x+4y+3=-1\)、\(4x+2y=-2\) なので、\(\lambda=-1\) で2式とも成り立ちます。


#### (10) 条件付き極値の判定

問題文 (10)

条件 \(g(x,y)=0\) の下で，関数 \(f(x,y)=x+2y\) の極値をすべて求め，解答欄には「点 \((c,d)\) で極大値（または極小値）\(m\) をとる」という形式で答えを記せ．


ステップ1　1変数の関数に直す

候補は \((1,-3)\) だけです。\(g_y(1,-3)=4-6=-2\neq0\) なので、近くで \(y=\varphi(x)\) と書けます。

\[ h(x)=x+2\varphi(x),\qquad h''(x)=2\varphi''(x) \]

ステップ2　条件の式を2回微分する

1回微分した式は次のとおりです。

\[ 8x+4y+3+(4x+2y)y'=0 \]

もう1回微分します。

\[ 8+4y'+(4+2y')y'+(4x+2y)y''=0 \]

\[ 8+8y'+2(y')^2+(4x+2y)y''=0 \]

ステップ3　候補の点を代入する

候補の点では \(h'(x)=1+2y'=0\) なので \(y'=-\dfrac12\) です。

\[ 8-4+\frac12-2y''=0\quad\text{より}\quad y''=\frac94>0 \]

\(h''(1)=\dfrac92>0\) なので極小です。値は \(f(1,-3)=1-6=-5\) です。


答え

点 \((1,-3)\) で極小値 \(-5\)


検算

曲線の上の点 \((0,2)\) と \((0,-2)\) では \(f\) の値が \(4\) と \(-4\) で、どちらも \(-5\) より大きくなっています。


注意する点

この曲線は放物線です。\(g_x=g_y=0\) となる点は、\(2(4x+2y)+3=0\) と \(4x+2y=0\) が同時に成り立たないので、ありません。よって候補は (9) の点だけです。


### 大問5　線形写像の核と像

問題文 大問5

\(\alpha\) を実数とし，

\[ A=\begin{bmatrix}1&-1&1&1\\0&1&1&2\\-1&3&1&\alpha\end{bmatrix},\qquad \boldsymbol{b}=\begin{bmatrix}0\\1\\\alpha\end{bmatrix} \]

とおく．また，線形写像 \(f:\mathbb R^4\to\mathbb R^3\) を \(f(\boldsymbol{x})=A\boldsymbol{x}\) で定める．このとき，以下の設問に答えよ．


#### (11) 像に入る条件

問題文 (11)

\(\boldsymbol{b}\in\operatorname{Im}f\) となるための \(\alpha\) に対する条件を求めよ．


ステップ1　連立方程式に直す

\(\boldsymbol{b}\in\operatorname{Im}f\) は、\(A\boldsymbol{x}=\boldsymbol{b}\) が解をもつことと同じです。拡大係数行列を行基本変形します。

\[ \left[\begin{array}{rrrr|r}1&-1&1&1&0\\0&1&1&2&1\\-1&3&1&\alpha&\alpha\end{array}\right] \]

③＋①

\[ \begin{aligned}\text{③：}&\ (-1,\,3,\,1,\,\alpha,\,\alpha)+(1,\,-1,\,1,\,1,\,0)\\&=(0,\,2,\,2,\,\alpha + 1,\,\alpha)\end{aligned} \]

\[ \left[\begin{array}{rrrr|r}1&-1&1&1&0\\0&1&1&2&1\\0&2&2&\alpha + 1&\alpha\end{array}\right] \]

①＋②、③−2×②

\[ \begin{aligned}\text{①：}&\ (1,\,-1,\,1,\,1,\,0)+(0,\,1,\,1,\,2,\,1)\\&=(1,\,0,\,2,\,3,\,1)\\\text{③：}&\ (0,\,2,\,2,\,\alpha + 1,\,\alpha)-2(0,\,1,\,1,\,2,\,1)\\&=(0,\,0,\,0,\,\alpha - 3,\,\alpha - 2)\end{aligned} \]

\[ \left[\begin{array}{rrrr|r}1&0&2&3&1\\0&1&1&2&1\\0&0&0&\alpha - 3&\alpha - 2\end{array}\right] \]

ステップ2　解をもつ条件を読む

第3行は \((\alpha-3)x_4=\alpha-2\) を表します。\(\alpha\neq3\) なら \(x_4\) が決まり、解があります。\(\alpha=3\) のときは \(0=1\) となり、解はありません。


答え

\[ \alpha\neq3 \]


検算

\(\alpha\neq3\) なら \(\operatorname{rank}A=3\) なので、\(\operatorname{Im}f=\mathbb R^3\) です。どんな \(\boldsymbol{b}\) も像に入ります。


注意する点

\(\alpha=2\) のときは右辺が \(0\) になりますが、\(x_4=0\) という解があるので除きません。


#### (12) 核の基底

問題文 (12)

\(\alpha\) が (11) で求めた条件を満たすとき，\(\operatorname{Ker}f\) の基底を１組求めよ．ただし，基底をなすベクトルはすべての成分が整数となるように選ぶこと．


ステップ1　簡約行列まで進める

(11) の変形の左側4列を続けます。\(\alpha-3\neq0\) なので、第3行を \(\alpha-3\) で割れます。

\[ \begin{bmatrix}1&0&2&3\\0&1&1&2\\0&0&0&\alpha - 3\end{bmatrix} \]

③÷\((\alpha - 3)\)

\[ \begin{bmatrix}1&0&2&3\\0&1&1&2\\0&0&0&1\end{bmatrix} \]

①−3×③、②−2×③

\[ \begin{aligned}\text{①：}&\ (1,\,0,\,2,\,3)-3(0,\,0,\,0,\,1)\\&=(1,\,0,\,2,\,0)\\\text{②：}&\ (0,\,1,\,1,\,2)-2(0,\,0,\,0,\,1)\\&=(0,\,1,\,1,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&0&2&0\\0&1&1&0\\0&0&0&1\end{bmatrix} \]

ステップ2　解を書く

\(x_1+2x_3=0\)、\(x_2+x_3=0\)、\(x_4=0\) です。\(x_3=t\) とおきます。

\[ \boldsymbol{x}=t\begin{bmatrix}-2\\-1\\1\\0\end{bmatrix} \]


答え

\[ \left(\begin{bmatrix}-2\\-1\\1\\0\end{bmatrix}\right) \]


検算

\(x_4=0\) なので、\(\alpha\) の値によらず次の式が成り立ちます。

\[ \begin{bmatrix}1&-1&1&1\\0&1&1&2\\-1&3&1&\alpha\end{bmatrix}\begin{bmatrix}-2\\-1\\1\\0\end{bmatrix}=\begin{bmatrix}0\\0\\0\end{bmatrix} \]


#### (13) 像と核の共通部分の次元

問題文 (13)

\(\beta\) を実数とし，線形写像 \(g:\mathbb R^2\to\mathbb R^4\) を

\[ g\left(\begin{bmatrix}x_1\\x_2\end{bmatrix}\right)=x_1\begin{bmatrix}2\\1\\-1\\1\end{bmatrix}+x_2\begin{bmatrix}\beta\\0\\2\\-2\end{bmatrix} \]

で定めるとき，\(\dim(\operatorname{Im}g\cap\operatorname{Ker}f)=1\) となるための \(\alpha,\beta\) に対する条件を求めよ．


ステップ1　条件を \(x_1,x_2\) の式に直す

\(g\) を表す行列を \(G\) とします。\(G\) の2列は1次独立なので、\(\operatorname{Im}g\) のベクトルと \((x_1,x_2)\) は1対1に対応します。\(G\boldsymbol{x}\in\operatorname{Ker}f\) は \(AG\boldsymbol{x}=\boldsymbol{0}\) なので、\(AG\boldsymbol{x}=\boldsymbol{0}\) の解空間が1次元になる条件を求めます。

ステップ2　\(AG\) を計算する

\[ \begin{bmatrix}1&-1&1&1\\0&1&1&2\\-1&3&1&\alpha\end{bmatrix}\begin{bmatrix}2&\beta\\1&0\\-1&2\\1&-2\end{bmatrix}=\begin{bmatrix}1&\beta\\2&-2\\\alpha&-2\alpha-\beta+2\end{bmatrix} \]

ステップ3　行基本変形する

\[ \begin{bmatrix}1&\beta\\2&-2\\\alpha&- 2 \alpha - \beta + 2\end{bmatrix} \]

②−2×①、③−\(\alpha\)×①

\[ \begin{aligned}\text{②：}&\ (2,\,-2)-2(1,\,\beta)\\&=(0,\,- 2 \beta - 2)\\\text{③：}&\ (\alpha,\,- 2 \alpha - \beta + 2)-\alpha(1,\,\beta)\\&=(0,\,- \alpha \beta - 2 \alpha - \beta + 2)\end{aligned} \]

\[ \begin{bmatrix}1&\beta\\0&- 2 \beta - 2\\0&- \alpha \beta - 2 \alpha - \beta + 2\end{bmatrix} \]

ステップ4　階数が1になる条件を読む

解空間の次元は \(2-\operatorname{rank}(AG)\) なので、階数が \(1\) であればよく、第2列の下の2つがどちらも \(0\) になることが条件です。

\[ -2\beta-2=0\quad\text{より}\quad\beta=-1 \]

これを第3行に代入します。

\[ \alpha-2\alpha+1+2=3-\alpha=0\quad\text{より}\quad\alpha=3 \]


答え

\(\alpha=3\) かつ \(\beta=-1\)


検算

\(\alpha=3\)、\(\beta=-1\) のとき、\(AG\) の第2列は \(-1,-2,-3\) で、第1列 \(1,2,3\) の \(-1\) 倍です。階数は確かに \(1\) です。


注意する点

(13) には「(11) の条件を満たすとき」という指定がないので、\(\alpha=3\) も調べる必要があります。\(\operatorname{Ker}f\) を (12) の1本だけで考えると、正しい答えが出ません。


### 大問6　表現行列と基底変換

問題文 大問6

\[ \boldsymbol{a}_1=\begin{bmatrix}0\\1\\1\end{bmatrix},\ \boldsymbol{a}_2=\begin{bmatrix}1\\2\\2\end{bmatrix},\ \boldsymbol{a}_3=\begin{bmatrix}1\\1\\-1\end{bmatrix},\ \boldsymbol{b}_1=\begin{bmatrix}3\\1\\2\end{bmatrix},\ \boldsymbol{b}_2=\begin{bmatrix}5\\4\\-1\end{bmatrix} \]

とし，\(\mathbb R^3\) の部分空間 \(W\) を \(W=\langle\boldsymbol{b}_1,\boldsymbol{b}_2\rangle\) と定める．また，線形写像 \(f:\mathbb R^3\to W\) を

\[ f\left(\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}\right)=(2x_1+x_2)\boldsymbol{b}_1-x_3\boldsymbol{b}_2 \]

で定義する．このとき，以下の設問に答えよ．


#### (14) 基底に関する表現行列

問題文 (14)

基底 \(\mathcal A=(\boldsymbol{a}_1,\boldsymbol{a}_2,\boldsymbol{a}_3),\ \mathcal B=(\boldsymbol{b}_1,\boldsymbol{b}_2)\) に関する \(f\) の表現行列を求めよ．


ステップ1　基底の行き先を求める

\(2x_1+x_2\) と \(-x_3\) に、\(\boldsymbol{a}_1,\boldsymbol{a}_2,\boldsymbol{a}_3\) の成分を代入します。

\[ f(\boldsymbol{a}_1)=(0+1)\boldsymbol{b}_1-1\boldsymbol{b}_2=\boldsymbol{b}_1-\boldsymbol{b}_2 \]

\[ f(\boldsymbol{a}_2)=(2+2)\boldsymbol{b}_1-2\boldsymbol{b}_2=4\boldsymbol{b}_1-2\boldsymbol{b}_2 \]

\[ f(\boldsymbol{a}_3)=(2+1)\boldsymbol{b}_1-(-1)\boldsymbol{b}_2=3\boldsymbol{b}_1+\boldsymbol{b}_2 \]

ステップ2　係数を列に並べる

\(\boldsymbol{b}_1\) の係数を第1行、\(\boldsymbol{b}_2\) の係数を第2行に書きます。


答え

\[ \begin{bmatrix}1&4&3\\-1&-2&1\end{bmatrix} \]


検算

行列の積でも確かめられます。

\[ \begin{bmatrix}2&1&0\\0&0&-1\end{bmatrix}\begin{bmatrix}0&1&1\\1&2&1\\1&2&-1\end{bmatrix}=\begin{bmatrix}1&4&3\\-1&-2&1\end{bmatrix} \]


#### (15) 部分空間の基底になる条件

問題文 (15)

\(k\) を実数とし，\(\boldsymbol{c}_1=\begin{bmatrix}1\\-2\\5\end{bmatrix},\ \boldsymbol{c}_2=\begin{bmatrix}1\\5\\k\end{bmatrix}\) とするとき，\(\mathcal C=(\boldsymbol{c}_1,\boldsymbol{c}_2)\) が \(W\) の基底になるための \(k\) に対する条件を求めよ．以下では，\(k\) は (15) で求めた条件を満たすとする．


ステップ1　条件を整理する

\(\boldsymbol{c}_1,\boldsymbol{c}_2\) は第1成分と第2成分を見ると平行ではないので、1次独立です。\(\dim W=2\) なので、\(\boldsymbol{c}_1\in W\) と \(\boldsymbol{c}_2\in W\) が成り立てば基底になります。

ステップ2　まとめて行基本変形する

\([\,\boldsymbol{b}_1\ \boldsymbol{b}_2\,|\,\boldsymbol{c}_1\ \boldsymbol{c}_2\,]\) を変形すれば、\(\boldsymbol{c}_1,\boldsymbol{c}_2\) が \(\boldsymbol{b}_1,\boldsymbol{b}_2\) の1次結合で書けるかどうかと、その係数が同時に分かります。

\[ \left[\begin{array}{rr|rr}3&5&1&1\\1&4&-2&5\\2&-1&5&k\end{array}\right] \]

①と②を入れ替える。

\[ \left[\begin{array}{rr|rr}1&4&-2&5\\3&5&1&1\\2&-1&5&k\end{array}\right] \]

②−3×①、③−2×①

\[ \begin{aligned}\text{②：}&\ (3,\,5,\,1,\,1)-3(1,\,4,\,-2,\,5)\\&=(0,\,-7,\,7,\,-14)\\\text{③：}&\ (2,\,-1,\,5,\,k)-2(1,\,4,\,-2,\,5)\\&=(0,\,-9,\,9,\,k - 10)\end{aligned} \]

\[ \left[\begin{array}{rr|rr}1&4&-2&5\\0&-7&7&-14\\0&-9&9&k - 10\end{array}\right] \]

②÷\((-7)\)

\[ \left[\begin{array}{rr|rr}1&4&-2&5\\0&1&-1&2\\0&-9&9&k - 10\end{array}\right] \]

①−4×②、③＋9×②

\[ \begin{aligned}\text{①：}&\ (1,\,4,\,-2,\,5)-4(0,\,1,\,-1,\,2)\\&=(1,\,0,\,2,\,-3)\\\text{③：}&\ (0,\,-9,\,9,\,k - 10)+9(0,\,1,\,-1,\,2)\\&=(0,\,0,\,0,\,k + 8)\end{aligned} \]

\[ \left[\begin{array}{rr|rr}1&0&2&-3\\0&1&-1&2\\0&0&0&k + 8\end{array}\right] \]

ステップ3　解をもつ条件を読む

第3行から \(k+8=0\) です。


答え

\[ k=-8 \]


検算

\(k=-8\) のとき、第3成分は \(-3\cdot2+2\cdot(-1)=-8\) で一致します。


#### (16) 基底変換行列

問題文 (16)

基底 \(\mathcal B\) から基底 \(\mathcal C\) への基底変換行列を求めよ．


ステップ1　簡約行列の右側を読む

(15) で \(k=-8\) とした結果から、次の関係が分かります。

\[ \boldsymbol{c}_1=2\boldsymbol{b}_1-\boldsymbol{b}_2,\qquad\boldsymbol{c}_2=-3\boldsymbol{b}_1+2\boldsymbol{b}_2 \]

この係数を列に並べた行列 \(P\) が、\([\,\boldsymbol{c}_1\ \boldsymbol{c}_2\,]=[\,\boldsymbol{b}_1\ \boldsymbol{b}_2\,]P\) をみたします。


答え

\[ \begin{bmatrix}2&-3\\-1&2\end{bmatrix} \]


検算

\[ \begin{bmatrix}3&5\\1&4\\2&-1\end{bmatrix}\begin{bmatrix}2&-3\\-1&2\end{bmatrix}=\begin{bmatrix}1&1\\-2&5\\5&-8\end{bmatrix} \]


#### (17) 行き先の基底を替えた表現行列

問題文 (17)

基底 \(\mathcal A,\ \mathcal C\) に関する \(f\) の表現行列を求めよ．


ステップ1　関係式を作る

(14) の行列を \(F\)、(16) の行列を \(P\) とします。

\[ [\,f(\boldsymbol{a}_1)\ f(\boldsymbol{a}_2)\ f(\boldsymbol{a}_3)\,]=[\,\boldsymbol{b}_1\ \boldsymbol{b}_2\,]F=[\,\boldsymbol{c}_1\ \boldsymbol{c}_2\,]P^{-1}F \]

よって、求める行列は \(P^{-1}F\) です。

ステップ2　計算する

\(\det P=2\cdot2-(-3)(-1)=1\) なので、逆行列は次のとおりです。

\[ P^{-1}=\begin{bmatrix}2&3\\1&2\end{bmatrix} \]

\[ \begin{bmatrix}2&3\\1&2\end{bmatrix}\begin{bmatrix}1&4&3\\-1&-2&1\end{bmatrix}=\begin{bmatrix}-1&2&9\\-1&0&5\end{bmatrix} \]


答え

\[ \begin{bmatrix}-1&2&9\\-1&0&5\end{bmatrix} \]


検算

第1列を確かめます。次の式は \(f(\boldsymbol{a}_1)\) と一致します。

\[ -\boldsymbol{c}_1-\boldsymbol{c}_2=-(2\boldsymbol{b}_1-\boldsymbol{b}_2)-(-3\boldsymbol{b}_1+2\boldsymbol{b}_2)=\boldsymbol{b}_1-\boldsymbol{b}_2 \]


注意する点

掛けるのは \(P\) ではなく \(P^{-1}\) で、左から掛けます。


### 大問7　固有値と行列の \(n\) 乗

問題文 大問7

3 次正方行列 \(A=\begin{bmatrix}2&0&0\\1&0&-1\\-1&2&3\end{bmatrix}\) に対して，以下の設問に答えよ．


#### (18) 固有値

問題文 (18)

\(A\) の固有値をすべて求めよ．


ステップ1　固有多項式を計算する

第1行に \(0\) が2つあるので、第1行で展開します。

\[ \begin{vmatrix}\lambda-2&0&0\\-1&\lambda&1\\1&-2&\lambda-3\end{vmatrix}=(\lambda-2)\begin{vmatrix}\lambda&1\\-2&\lambda-3\end{vmatrix}=(\lambda-2)(\lambda^2-3\lambda+2)=(\lambda-2)^2(\lambda-1) \]


答え

\[ 1,\ 2 \]


検算

固有値の和 \(2+2+1=5\) は、対角成分の和 \(2+0+3=5\) と一致します。


#### (19) 固有空間の基底

問題文 (19)

\(A\) の最小の固有値に対する固有空間の基底を１組求めよ．ただし，基底をなすベクトルはすべての成分が整数となるように選ぶこと．


ステップ1　固有値 \(1\) の連立方程式を解く

\((E-A)\boldsymbol{x}=\boldsymbol{0}\) を解きます。

\[ \begin{bmatrix}-1&0&0\\-1&1&1\\1&-2&-2\end{bmatrix} \]

②−①、③＋①

\[ \begin{aligned}\text{②：}&\ (-1,\,1,\,1)-(-1,\,0,\,0)\\&=(0,\,1,\,1)\\\text{③：}&\ (1,\,-2,\,-2)+(-1,\,0,\,0)\\&=(0,\,-2,\,-2)\end{aligned} \]

\[ \begin{bmatrix}-1&0&0\\0&1&1\\0&-2&-2\end{bmatrix} \]

①÷\((-1)\)、③＋2×②

\[ \begin{aligned}\text{③：}&\ (0,\,-2,\,-2)+2(0,\,1,\,1)\\&=(0,\,0,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&0&0\\0&1&1\\0&0&0\end{bmatrix} \]

ステップ2　解を書く

\(x_1=0\)、\(x_2=-x_3\) です。\(x_3=1\) とします。


答え

\[ \left(\begin{bmatrix}0\\-1\\1\end{bmatrix}\right) \]


検算

\[ \begin{bmatrix}2&0&0\\1&0&-1\\-1&2&3\end{bmatrix}\begin{bmatrix}0\\-1\\1\end{bmatrix}=\begin{bmatrix}0\\-1\\1\end{bmatrix} \]


#### (20) \(A^n\) の成分

問題文 (20)

\(n\) を自然数とするとき，\(A^n\) の**\((2,1)\) 成分**を求めよ．


ステップ1　固有値 \(2\) の固有空間を求める

\((2E-A)\boldsymbol{x}=\boldsymbol{0}\) を解きます。

\[ \begin{bmatrix}0&0&0\\-1&2&1\\1&-2&-1\end{bmatrix} \]

③＋②

\[ \begin{aligned}\text{③：}&\ (1,\,-2,\,-1)+(-1,\,2,\,1)\\&=(0,\,0,\,0)\end{aligned} \]

\[ \begin{bmatrix}0&0&0\\-1&2&1\\0&0&0\end{bmatrix} \]

①と②を入れ替える。

\[ \begin{bmatrix}-1&2&1\\0&0&0\\0&0&0\end{bmatrix} \]

①÷\((-1)\)

\[ \begin{bmatrix}1&-2&-1\\0&0&0\\0&0&0\end{bmatrix} \]

\(x_1=2x_2+x_3\) なので、基底として次の2本がとれます。固有値 \(1\) のベクトルは (19) のものです。

\[ \boldsymbol{p}_1=\begin{bmatrix}2\\1\\0\end{bmatrix},\qquad\boldsymbol{p}_2=\begin{bmatrix}1\\0\\1\end{bmatrix},\qquad\boldsymbol{p}_3=\begin{bmatrix}0\\-1\\1\end{bmatrix} \]

ステップ2　\(\boldsymbol{e}_1\) を固有ベクトルで表す

\(A^n\) の第1列は \(A^n\boldsymbol{e}_1\) です。\(\boldsymbol{e}_1=a\boldsymbol{p}_1+b\boldsymbol{p}_2+c\boldsymbol{p}_3\) とおくと、成分から次の式が出ます。

\[ 2a+b=1,\qquad a-c=0,\qquad b+c=0 \]

\(c=a\)、\(b=-a\) を1つ目に代入して \(a=1\)、\(b=-1\)、\(c=1\) です。

ステップ3　\(A^n\) を掛ける

\(A^n\boldsymbol{p}_1=2^n\boldsymbol{p}_1\)、\(A^n\boldsymbol{p}_2=2^n\boldsymbol{p}_2\)、\(A^n\boldsymbol{p}_3=\boldsymbol{p}_3\) です。

\[ A^n\boldsymbol{e}_1=2^n(\boldsymbol{p}_1-\boldsymbol{p}_2)+\boldsymbol{p}_3=2^n\begin{bmatrix}1\\1\\-1\end{bmatrix}+\begin{bmatrix}0\\-1\\1\end{bmatrix} \]

第2成分は \(2^n-1\) です。


答え

\[ 2^n-1 \]


検算

\(n=1\) のとき \(2-1=1\) で、\(A\) の \((2,1)\) 成分と一致します。\(n=2\) のときは、\(A\) の第2行と第1列の積が \(1\cdot2+0\cdot1+(-1)(-1)=3=2^2-1\) です。


別の解き方

公式の解説では、\(P=[\,\boldsymbol{p}_1\ \boldsymbol{p}_2\ \boldsymbol{p}_3\,]\) の逆行列を求めて \(A^n\) のすべての成分を計算しています。

\[ P^{-1}=\begin{bmatrix}1&-1&-1\\-1&2&2\\1&-2&-1\end{bmatrix},\qquad A^n=P\begin{bmatrix}2^n&0&0\\0&2^n&0\\0&0&1\end{bmatrix}P^{-1} \]

1つの成分だけなら、上のように列を1本計算するほうが短く済みます。


注意する点

\(n=1,2\) を代入して確かめると、符号の間違いにすぐ気付けます。


## 原稿メモ（ページには載せない）

- 期末対策ページ（数学演習第二_期末対策.md）と同じ形式の元原稿です。「検算」「注意する点」は普通の段落で、囲みにはしていません。
- 問題文は問題用紙の写し、答えは公式解答と照合済みです。解き方の文章と検算は書き下ろしです。
- 図は［図：…］の行に描く内容を書いています。
