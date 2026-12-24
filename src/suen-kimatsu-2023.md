数学演習第二 2023年度 期末統一試験 過去問解説
数学演習第二　2023年度（令和5年度）期末統一試験　2024年1月31日実施・90分・20問　出典：演習サイトの問題用紙・解答・解説

# 2023年度 期末統一試験 過去問解説

第1部で20問の分野と答えを一覧にし、第2部でこの年度に使う公式と手順をまとめ、第3部で1問ずつ途中の計算まで解きます。解答用紙には答えだけを書く試験なので、各問の「答え」は解答用紙に書く形にそろえています。

行基本変形では、行を上から ①、②、③ と呼び、「②−2×①」のように毎回の操作と計算を書いています。

原本の PDF：<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam2-p.pdf">問題</a>、<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam2-s.pdf">解答</a>、<a href="https://www.sugaku-ensyu.e-one.uec.ac.jp/ensyu/2023/2023-s-exam2-com.pdf">解説</a>


## 第1部　出題の全体像

### 出題の一覧

「対策ページの項目」は、期末対策ページの「番号ごとの解き方」の項目です。

| 大問 | 小問 | 内容 | 対策ページの項目 |
|---|---|---|---|
| 1 | (1) | 累次積分（三角形の領域） | B1 累次積分 |
| 1 | (2) | 累次積分（部分積分） | B1 累次積分 |
| 1 | (3) | 1次式による変数変換 | B3 1次式の変数変換 |
| 1 | (4) | 極座標 | B4 極座標 |
| 2 | (5) | 積分順序の交換 | B2 積分順序の交換 |
| 3 | (6) | 3変数のヤコビアン | B6 指定された変換 |
| 4 | (7) | 陰関数の導関数 | A1 陰関数の導関数 |
| 4 | (8) | 陰関数の極値 | A2 陰関数の極値 |
| 4 | (9) | ラグランジュの未定乗数法 | A3 未定乗数法の候補 |
| 4 | (10) | 条件付き極値の判定 | A4 条件付き極値の判定 |
| 5 | (11) | 像の次元が2になる条件 | C1 像の次元 |
| 5 | (12) | 核の基底 | C2 核の基底 |
| 5 | (13) | 像の次元が3になる条件 | C1 像の次元 |
| 6 | (14) | 基底になる条件 | D4 部分空間の基底と写像 |
| 6 | (15) | 基底変換行列 | D2 座標と基底変換行列 |
| 6 | (16) | 標準基底に関する表現行列 | D1 標準基底の表現行列 |
| 6 | (17) | 基底 \(\mathcal A\) に関する表現行列 | D3 基底に関する表現行列 |
| 7 | (18) | 固有値 | E1 固有値 |
| 7 | (19) | 固有空間の基底 | E2 固有空間の基底 |
| 7 | (20) | 行列の極限 | E4 対角化の応用 |

### 答えの一覧

自分で解いたあとの答え合わせ用です。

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
| 1次式の変数変換 | \(u,v\) を1次式でおき、\(\dfrac{\partial(x,y)}{\partial(u,v)}=\left(\dfrac{\partial(u,v)}{\partial(x,y)}\right)^{-1}\) の絶対値を掛ける | (3) |
| 極座標 | \(x=r\cos\theta\)、\(y=r\sin\theta\)、\(dxdy=r\,drd\theta\) | (4) |
| 指定された変換 | もとの変数を新しい変数で表してヤコビアンを計算し、不等式に代入して新しい範囲を求める | (6) |
| 像の次元 | \(\dim(\operatorname{Im}f)=\operatorname{rank}A\)。文字を含む行がすべて零行になる条件を調べる | (11)(13) |
| 核の基底 | \(A\boldsymbol{x}=\boldsymbol{0}\) を解く。簡約行列から自由な変数を選び、解をベクトルで書く | (12) |
| 標準基底の表現行列 | \([\,f(\boldsymbol{a}_1)\ f(\boldsymbol{a}_2)\ f(\boldsymbol{a}_3)\,]=FA\) なので \(F=[\,f(\boldsymbol{a}_1)\ f(\boldsymbol{a}_2)\ f(\boldsymbol{a}_3)\,]A^{-1}\) | (16) |
| 座標と基底変換行列 | \(\mathcal A\) から \(\mathcal B\) への基底変換行列 \(P\) は \([\,\boldsymbol{b}_1\ \boldsymbol{b}_2\cdots]=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\cdots]P\) をみたす行列。\([A\,|\,B]\) を簡約化して右側を読む | (15) |
| 基底に関する表現行列 | \(f(\boldsymbol{a}_j)\) を行き先の基底の1次結合で書き、その係数を第 \(j\) 列に並べる | (17) |
| 部分空間の基底と写像 | \(3\) 本のベクトルが \(\mathbb R^3\) の基底になる条件は、並べた行列の行列式が \(0\) でないこと | (14) |
| 固有値 | \(|\lambda E-A|=0\) を解く。固有値の和は対角成分の和に等しい | (18) |
| 固有空間の基底 | \((\lambda E-A)\boldsymbol{x}=\boldsymbol{0}\) を解く | (19) |
| 対角化の応用 | \(A^n=P(P^{-1}AP)^nP^{-1}\)。\(2^{-n}\) を掛けると、固有値 \(1\) の部分は \(0\) に近づく | (20) |


## 第3部　問題の解き方

問題文は問題用紙のとおりです。


### 大問1　重積分の計算

問題文 大問1

次の 2 重積分の値を計算せよ．


#### (1) 累次積分（三角形の領域）

問題文 (1)

\[ \iint_D(2x-y)\,dxdy,\qquad D:\ x\geqq 0,\ y\geqq 0,\ x+y\leqq 1 \]


ステップ1　範囲を書く

\[ D:\ 0\leqq y\leqq 1,\quad0\leqq x\leqq 1-y \]

ステップ2　内側を計算する

\[ \int_0^{1-y}(2x-y)\,dx=\Bigl[x^2-xy\Bigr]_{x=0}^{x=1-y}=(1-y)^2-y(1-y)=1-3y+2y^2 \]

ステップ3　外側を計算する

\[ \int_0^1(1-3y+2y^2)\,dy=1-\frac32+\frac23=\frac16 \]


答え

\[ \dfrac16 \]


検算

\(D\) は \(x\) と \(y\) を入れ替えても変わらないので、\(x\) の積分と \(y\) の積分は等しくなります。その値は \(\displaystyle\int_0^1x(1-x)\,dx=\frac16\) なので、\(2\cdot\dfrac16-\dfrac16=\dfrac16\) です。


#### (2) 累次積分（部分積分）

問題文 (2)

\[ \iint_Dy\sin(x-y)\,dxdy,\qquad D:\ x\geqq 0,\ y\geqq 0,\ x+y\leqq \pi \]


ステップ1　積分する順番を決める

\(y\) は \(x\) について定数なので、先に \(x\) で積分します。

\[ D:\ 0\leqq y\leqq \pi,\quad0\leqq x\leqq \pi-y \]

ステップ2　内側を計算する

\[ \int_0^{\pi-y}y\sin(x-y)\,dx=\Bigl[-y\cos(x-y)\Bigr]_{x=0}^{x=\pi-y}=-y\cos(\pi-2y)+y\cos(-y) \]

\(\cos(\pi-2y)=-\cos2y\)、\(\cos(-y)=\cos y\) なので、\(y\cos2y+y\cos y\) です。

ステップ3　外側を計算する

部分積分をします。

\[ \int_0^\pi y\cos y\,dy=\Bigl[y\sin y\Bigr]_0^\pi-\int_0^\pi\sin y\,dy=0-2=-2 \]

\[ \int_0^\pi y\cos2y\,dy=\left[\frac{y\sin2y}2\right]_0^\pi-\int_0^\pi\frac{\sin2y}2\,dy=0-0=0 \]


答え

\[ -2 \]


検算

\(y\cos y\) の原始関数 \(y\sin y+\cos y\) でも、\((0-1)-(0+1)=-2\) となります。


注意する点

\(\cos(\pi-2y)\) の符号に注意します。\(\cos2y\) とすると \(y\cos y-y\cos2y\) になり、この問題では \(\cos2y\) の項の積分が \(0\) なので答えは変わりませんが、途中の式は誤りです。


#### (3) 1次式による変数変換

問題文 (3)

\[ \iint_D(x-y)e^{x+y}\,dxdy,\qquad D:\ y\leqq x,\ (x-y)^2\leqq x+y\leqq 1 \]


ステップ1　変数変換する

\(u=x-y\)、\(v=x+y\) とおきます。\(y\leqq x\) は \(u\geqq 0\)、残りの条件は \(u^2\leqq v\leqq 1\) です。\(u^2\leqq 1\) から \(u\leqq 1\) なので、範囲は次のとおりです。

\[ 0\leqq u\leqq 1,\quad u^2\leqq v\leqq 1 \]

\[ \frac{\partial(u,v)}{\partial(x,y)}=\begin{vmatrix}1&-1\\1&1\end{vmatrix}=2,\qquad\frac{\partial(x,y)}{\partial(u,v)}=\frac12 \]

ステップ2　\(v\) から積分する

\[ \iint_D(x-y)e^{x+y}\,dxdy=\frac12\int_0^1du\int_{u^2}^1ue^v\,dv=\frac12\int_0^1u(e-e^{u^2})\,du \]

ステップ3　\(u\) で積分する

\((e^{u^2})'=2ue^{u^2}\) なので、\(ue^{u^2}\) の原始関数は \(\dfrac12e^{u^2}\) です。

\[ \frac12\left[\frac{e u^2}2-\frac{e^{u^2}}2\right]_0^1=\frac12\left\{\left(\frac e2-\frac e2\right)-\left(0-\frac12\right)\right\}=\frac14 \]


答え

\[ \dfrac14 \]


検算

先に \(u\) で積分しても一致します。範囲は \(0\leqq v\leqq 1\)、\(0\leqq u\leqq \sqrt v\) です。

\[ \frac12\int_0^1e^v\,dv\int_0^{\sqrt v}u\,du=\frac12\int_0^1\frac v2e^v\,dv=\frac14\cdot1=\frac14 \]


#### (4) 極座標

問題文 (4)

\[ \iint_D\sqrt{1-x^2-y^2}\,dxdy,\qquad D:\ x^2+y^2\leqq 1,\ x+y\leqq 0 \]


ステップ1　範囲を極座標で書く

\(x=r\cos\theta\)、\(y=r\sin\theta\) とおくと \(0\leqq r\leqq 1\) です。\(x+y\leqq 0\) は \(\cos\theta+\sin\theta\leqq 0\)、つまり \(\sqrt2\sin\left(\theta+\dfrac\pi4\right)\leqq 0\) なので、次の範囲になります。

\[ \pi\leqq \theta+\frac\pi4\leqq 2\pi\quad\text{より}\quad\frac{3\pi}4\leqq \theta\leqq \frac{7\pi}4 \]


［図：横軸 x、縦軸 y。原点中心で半径1の円と直線 y=−x をかき、円の内側で直線の左下にある半円を塗る］

ステップ2　積分する

\[ \iint_D\sqrt{1-x^2-y^2}\,dxdy=\int_{3\pi/4}^{7\pi/4}d\theta\int_0^1r\sqrt{1-r^2}\,dr \]

\[ =\pi\cdot\left[-\frac13(1-r^2)^{3/2}\right]_0^1=\frac\pi3 \]


答え

\[ \dfrac{\pi}3 \]


検算

この積分は、半径 \(1\) の球の上半分を、さらに半分にした立体の体積です。球の体積 \(\dfrac{4\pi}3\) の \(\dfrac14\) なので \(\dfrac\pi3\) です。


### 大問2　積分順序の交換


#### (5) 積分順序の交換

問題文 (5)

連続関数 \(f(x,y)\) に対して，等式

\[ \int_0^9dx\int_{x-6}^{\sqrt x}f(x,y)\,dy=\int_{-6}^{\boxed{\text{ア}}}dy\int_{\boxed{\text{イ}}}^{\boxed{\text{エ}}}f(x,y)\,dx+\int_{\boxed{\text{ア}}}^3dy\int_{\boxed{\text{ウ}}}^{\boxed{\text{エ}}}f(x,y)\,dx \]

が成り立つ．このとき，ア から エ に入るべき適切な数値または数式を答えよ．


ステップ1　範囲を不等式で書く

\[ 0\leqq x\leqq 9,\qquad x-6\leqq y\leqq \sqrt x \]


［図：横軸 x（0〜9）、縦軸 y（−6〜3）。y 軸、曲線 y=√x、直線 y=x−6 で囲まれた部分を塗る。点 (0,−6)、(0,0)、(9,3) に印を付け、y=0 に点線を引く］

ステップ2　\(x\) について解く

\(x-6\leqq y\) は \(x\leqq y+6\) です。これが右側の端で、どの \(y\) でも同じです。

左側の端は \(y\) の符号で変わります。\(y\leqq 0\) のときは \(y\leqq \sqrt x\) がいつも成り立つので、残る条件は \(x\geqq 0\) だけです。\(y\geqq 0\) のときは、\(y\leqq \sqrt x\) が \(x\geqq y^2\) と同じです。

ステップ3　範囲をまとめる

\[ -6\leqq y\leqq 0:\ 0\leqq x\leqq y+6,\qquad0\leqq y\leqq 3:\ y^2\leqq x\leqq y+6 \]


答え

ア \(0\)、イ \(0\)、ウ \(y^2\)、エ \(y+6\)


検算

\(f(x,y)=1\) として面積を比べます。

\[ \int_0^9(\sqrt x-x+6)\,dx=18-\frac{81}2+54=\frac{63}2 \]

\[ \int_{-6}^0(y+6)\,dy+\int_0^3(y+6-y^2)\,dy=18+\left(\frac92+18-9\right)=\frac{63}2 \]


注意する点

\(y<0\) の部分にも \(x\geqq y^2\) を使ってしまわないようにします。\(y<0\) では \(y\leqq \sqrt x\) を2乗して \(y^2\leqq x\) とすることはできません。


### 大問3　指定された変数変換（3重積分）


#### (6) 3変数のヤコビアン

問題文 (6)

3 重積分

\[ I=\iiint_V(x+y+z)\,dxdydz \]

\[ V:\ 0\leqq x+y\leqq 1,\ 0\leqq y+z\leqq 1,\ 0\leqq z+x\leqq 1 \]

を考える．\(V\) は変数変換 \(s=x+y,\ t=y+z,\ u=z+x\) により，

\[ W:\ 0\leqq s\leqq 1,\ 0\leqq t\leqq 1,\ 0\leqq u\leqq 1 \]

に対応する．ここで，\(x+y+z\) を \(s,t,u\) の式で表すと，\(x+y+z=\boxed{\text{カ}}\) と書けて，ヤコビアンは \(\dfrac{\partial(x,y,z)}{\partial(s,t,u)}=\boxed{\text{キ}}\) から，\(I\) の値を計算すると，\(I=\boxed{\text{ク}}\) となる．このとき，カ から ク に入るべき適切な数値または数式を答えよ．


ステップ1　\(x+y+z\) を表す

3つの式を足すと \(s+t+u=2(x+y+z)\) です。よって \(x+y+z=\dfrac12(s+t+u)\) です。

ステップ2　ヤコビアンを計算する

\(s,t,u\) が \(x,y,z\) の式で与えられているので、先に逆向きのヤコビアンを計算します。第1行で展開します。

\[ \frac{\partial(s,t,u)}{\partial(x,y,z)}=\begin{vmatrix}1&1&0\\0&1&1\\1&0&1\end{vmatrix}=\begin{vmatrix}1&1\\0&1\end{vmatrix}-\begin{vmatrix}0&1\\1&1\end{vmatrix}=1-(-1)=2 \]

逆数をとって \(\dfrac{\partial(x,y,z)}{\partial(s,t,u)}=\dfrac12\) です。

ステップ3　積分する

\[ I=\int_0^1ds\int_0^1dt\int_0^1\frac{s+t+u}2\cdot\frac12\,du=\frac14\left(\frac12+\frac12+\frac12\right)=\frac38 \]

\(s,t,u\) のそれぞれの積分は、どれも \(\dfrac12\) です。


答え

カ \(\dfrac12(s+t+u)\)、キ \(\dfrac12\)、ク \(\dfrac38\)


検算

\(W\) は体積 \(1\) の立方体で、\(s+t+u\) の平均は \(\dfrac32\) です。よって \(I=\dfrac14\cdot\dfrac32=\dfrac38\) です。


注意する点

\(\dfrac12\) は2回出てきます。被積分関数の \(\dfrac12\) と、ヤコビアンの \(\dfrac12\) の両方を掛けます。


### 大問4　陰関数と条件付き極値

問題文 大問4

2 変数関数 \(g(x,y)=x^3+y^3+3xy\) について考える．\(g(x,y)=0\) で定義される陰関数を \(y=\varphi(x)\) として，以下の設問に答えよ．


#### (7) 陰関数の導関数

問題文 (7)

\(\varphi'(x)\) を \(x,y\) の有理式で表せ．


ステップ1　偏微分する

\[ g_x(x,y)=3x^2+3y,\qquad g_y(x,y)=3y^2+3x \]

ステップ2　公式に代入する

\[ \varphi'(x)=-\frac{3(x^2+y)}{3(x+y^2)}=-\frac{x^2+y}{x+y^2} \]


答え

\[ -\dfrac{x^2+y}{x+y^2} \]


検算

両辺を \(x\) で微分して3で割ると \(x^2+y^2y'+y+xy'=0\) で、\((x+y^2)y'=-(x^2+y)\) となり一致します。


#### (8) 陰関数の極値

問題文 (8)

\(\varphi(x)\) の極値をすべて求め，解答欄には「\(x=a\) で極大値（または極小値）\(b\) をとる」という形式で答えを記せ．


ステップ1　候補を求める

\(\varphi'(x)=0\) から \(y=-x^2\) です。\(g(x,y)=0\) に代入します。

\[ x^3-x^6-3x^3=-x^3(x^3+2)=0 \]

よって \(x=0\) または \(x=-\sqrt[3]2\) です。

ステップ2　\(g_y\neq0\) を確かめる

\(x=0\) のとき点は \((0,0)\) で、\(g_y(0,0)=0\) です。この点では陰関数定理が使えず、\(\varphi'(x)\) の式の分母も \(0\) になるので、候補から除きます。

\(x=-\sqrt[3]2\) のとき \(x^3=-2\)、\(y=-x^2=-\sqrt[3]4\) です。\(y^2=x^4\) なので、次のようになります。

\[ g_y=3(x+x^4)=3x(1+x^3)=-3x=3\sqrt[3]2\neq0 \]

ステップ3　2次導関数の符号を調べる

\(g_{xx}(x,y)=6x\) です。

\[ \varphi''(-\sqrt[3]2)=-\frac{6x}{-3x}=2>0 \]

正なので極小です。極小値は \(y=-\sqrt[3]4\) です。


答え

\(x=-\sqrt[3]2\) で極小値 \(-\sqrt[3]4\)


検算

\(x=-\sqrt[3]2\)、\(y=-\sqrt[3]4\) を代入します。\(x^3=-2\)、\(y^3=-4\)、\(xy=\sqrt[3]8=2\) なので、\(g=-2-4+6=0\) です。


注意する点

\(x=0\) を候補に残さないようにします。原点では曲線が自分自身と交わっていて、1つの関数 \(y=\varphi(x)\) で表せません。


#### (9) ラグランジュの未定乗数法

問題文 (9)

\[ f(x,y)=x+y,\ F(x,y,\lambda)=f(x,y)-\lambda g(x,y) \]

とおくとき，連立方程式

\[ F_x(x,y,\lambda)=0,\ F_y(x,y,\lambda)=0,\ g(x,y)=0 \]

の解 \((x,y,\lambda)\) をすべて求めよ．


ステップ1　式を書く

\[ 1=3\lambda(x^2+y),\qquad1=3\lambda(x+y^2) \]

ステップ2　\(\lambda\) を消す

\(\lambda\neq0\) なので \(x^2+y=x+y^2\) です。移項して因数分解します。

\[ (x-y)(x+y)-(x-y)=(x-y)(x+y-1)=0 \]

ステップ3　場合分けする

\(x+y=1\) のとき、

\[ x^3+y^3=(x+y)^3-3xy(x+y)=1-3xy \]

です。すると \(g(x,y)=1-3xy+3xy=1\neq0\) となり、条件をみたしません。

\(y=x\) のとき、\(g(x,x)=2x^3+3x^2=x^2(2x+3)=0\) から \(x=0\) または \(x=-\dfrac32\) です。\(x=y=0\) は \(1=0\) となるので解ではありません。

ステップ4　\(\lambda\) を求める

\(x=y=-\dfrac32\) のとき \(x^2+y=\dfrac94-\dfrac32=\dfrac34\) なので、\(1=3\lambda\cdot\dfrac34\) から \(\lambda=\dfrac49\) です。


答え

\[ \left(-\dfrac32,-\dfrac32,\dfrac49\right) \]


検算

\(g\left(-\dfrac32,-\dfrac32\right)=-\dfrac{27}8-\dfrac{27}8+\dfrac{27}4=0\) です。


注意する点

因数分解した式を \(x-y\) で割って \(x+y=1\) だけにすると、解が消えてしまいます。必ず2つの場合に分けます。


#### (10) 条件付き極値の判定

問題文 (10)

条件 \(g(x,y)=0\) の下で，関数 \(f(x,y)=x+y\) の極値をすべて求め，解答欄には「点 \((c,d)\) で極大値（または極小値）\(m\) をとる」という形式で答えを記せ．


ステップ1　1変数の関数に直す

候補は \(\left(-\dfrac32,-\dfrac32\right)\) で、\(g_y=3\cdot\dfrac34=\dfrac94\neq0\) です。\(h(x)=x+\varphi(x)\) とおくと \(h''(x)=\varphi''(x)\) です。

ステップ2　条件の式を2回微分する

1回微分して3で割った式は次のとおりです。

\[ x^2+y+(x+y^2)y'=0 \]

もう1回微分します。

\[ 2x+y'+(1+2yy')y'+(x+y^2)y''=0 \]

\[ 2x+2y'+2y(y')^2+(x+y^2)y''=0 \]

ステップ3　候補の点を代入する

候補の点では \(h'(x)=1+y'=0\) なので \(y'=-1\) です。

\[ -3-2-3+\frac34y''=0\quad\text{より}\quad y''=\frac{32}3>0 \]

正なので極小です。値は \(-\dfrac32-\dfrac32=-3\) です。


答え

点 \(\left(-\dfrac32,-\dfrac32\right)\) で極小値 \(-3\)


検算

(8) の点 \((-\sqrt[3]2,-\sqrt[3]4)\) も同じ輪の上にあります。ここでの値は約 \(-1.26-1.59=-2.85\) で、\(-3\) より大きくなっています。


注意する点

\(g_x=g_y=0\) となる原点には未定乗数法が使えないので、別に調べます。原点の近くには \(y\fallingdotseq-\dfrac{x^2}3\) の形の枝があり、\(x+y\) は \(x>0\) で正、\(x<0\) で負になります。\(f(0,0)=0\) は極値ではありません。


### 大問5　線形写像の核と像

問題文 大問5

\(a,b\) を実数の定数とする．

\[ \boldsymbol{a}_1=\begin{bmatrix}0\\1\\3\\-2\end{bmatrix},\ \boldsymbol{a}_2=\begin{bmatrix}1\\1\\-4\\3\end{bmatrix},\ \boldsymbol{a}_3=\begin{bmatrix}a\\b\\2\\-1\end{bmatrix} \]

とし，\(W=\langle\boldsymbol{a}_1,\boldsymbol{a}_2,\boldsymbol{a}_3\rangle\)，\(A=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\ \boldsymbol{a}_3\,]\) と定める．また，線形写像 \(f:\mathbb R^3\to W\) を \(f(\boldsymbol{x})=A\boldsymbol{x}\) によって定義するとき，以下の設問に答えよ．


#### (11) 像の次元が2になる条件

問題文 (11)

\(\mathbb R^4\) の部分空間 \(W\) の次元が \(\dim W=2\) であるための \(a,b\) の条件を求めよ．


ステップ1　行基本変形する

\(\dim W=\operatorname{rank}A\) です。

\[ \begin{bmatrix}0&1&a\\1&1&b\\3&-4&2\\-2&3&-1\end{bmatrix} \]

①と②を入れ替える。

\[ \begin{bmatrix}1&1&b\\0&1&a\\3&-4&2\\-2&3&-1\end{bmatrix} \]

③−3×①、④＋2×①

\[ \begin{aligned}\text{③：}&\ (3,\,-4,\,2)-3(1,\,1,\,b)\\&=(0,\,-7,\,- 3 b + 2)\\\text{④：}&\ (-2,\,3,\,-1)+2(1,\,1,\,b)\\&=(0,\,5,\,2 b - 1)\end{aligned} \]

\[ \begin{bmatrix}1&1&b\\0&1&a\\0&-7&- 3 b + 2\\0&5&2 b - 1\end{bmatrix} \]

①−②、③＋7×②、④−5×②

\[ \begin{aligned}\text{①：}&\ (1,\,1,\,b)-(0,\,1,\,a)\\&=(1,\,0,\,- a + b)\\\text{③：}&\ (0,\,-7,\,- 3 b + 2)+7(0,\,1,\,a)\\&=(0,\,0,\,7 a - 3 b + 2)\\\text{④：}&\ (0,\,5,\,2 b - 1)-5(0,\,1,\,a)\\&=(0,\,0,\,- 5 a + 2 b - 1)\end{aligned} \]

\[ \begin{bmatrix}1&0&- a + b\\0&1&a\\0&0&7 a - 3 b + 2\\0&0&- 5 a + 2 b - 1\end{bmatrix} \]

ステップ2　階数が2になる条件を解く

上の2行は零行にならないので、第3行と第4行がどちらも零行になることが条件です。

\[ 7a-3b+2=0,\qquad-5a+2b-1=0 \]

1つ目の2倍と2つ目の3倍を足すと、\(-a+1=0\) から \(a=1\) です。1つ目に代入して \(b=3\) です。


答え

\(a=1\) かつ \(b=3\)


検算

\(a=1\)、\(b=3\) のとき \(\boldsymbol{a}_3=2\boldsymbol{a}_1+\boldsymbol{a}_2\) です。成分は \(0+1=1\)、\(2+1=3\)、\(6-4=2\)、\(-4+3=-1\) で一致します。


注意する点

条件は「かつ」です。片方だけが \(0\) のときは、階数が \(3\) になります。


#### (12) 核の基底

問題文 (12)

\(f\) の核 \(\operatorname{Ker}f\) の次元が \(\dim(\operatorname{Ker}f)=1\) であるとき，\(\operatorname{Ker}f\) の基底を１つ求めよ．ただし，基底をなすベクトルはすべての成分が整数となるように選ぶこと．


ステップ1　\(a,b\) の値を決める

次元公式から \(\dim W=3-1=2\) なので、(11) より \(a=1\)、\(b=3\) です。

ステップ2　解を書く

(11) の最後の行列に代入すると、第1行は \(x_1+2x_3=0\)、第2行は \(x_2+x_3=0\) です。\(x_3=1\) とします。


答え

\[ \left(\begin{bmatrix}-2\\-1\\1\end{bmatrix}\right) \]


検算

\[ \begin{bmatrix}0&1&1\\1&1&3\\3&-4&2\\-2&3&-1\end{bmatrix}\begin{bmatrix}-2\\-1\\1\end{bmatrix}=\begin{bmatrix}0\\0\\0\\0\end{bmatrix} \]


#### (13) 像の次元が3になる条件

問題文 (13)

\(f\) の像 \(\operatorname{Im}f\) の次元が \(\dim(\operatorname{Im}f)=3\) であるための \(a,b\) の条件を求めよ．


ステップ1　(11) の否定を考える

\(A\) は3列なので、階数は最大で \(3\) です。(11) の変形から階数は \(2\) 以上なので、階数が \(3\) になるのは「\(a=1\) かつ \(b=3\)」でないときです。


答え

\(a\neq1\) または \(b\neq3\)


検算

たとえば \(a=1\)、\(b=0\) とすると、(11) の第3行の成分は \(7-0+2=9\neq0\) で、階数は \(3\) です。


注意する点

「かつ」の否定は「または」です。\(a\neq1\) かつ \(b\neq3\) と書くと誤りになります。


### 大問6　表現行列と基底変換

問題文 大問6

\(c\) を実数とし，

\[ \boldsymbol{a}_1=\begin{bmatrix}-1\\1\\1\end{bmatrix},\ \boldsymbol{a}_2=\begin{bmatrix}1\\-1\\0\end{bmatrix},\ \boldsymbol{a}_3=\begin{bmatrix}c\\0\\-1\end{bmatrix} \]

\[ \boldsymbol{b}_1=\begin{bmatrix}0\\1\\-1\end{bmatrix},\ \boldsymbol{b}_2=\begin{bmatrix}1\\-1\\1\end{bmatrix},\ \boldsymbol{b}_3=\begin{bmatrix}-1\\1\\0\end{bmatrix} \]

とする．そして，

\[ f\left(\begin{bmatrix}-1\\1\\1\end{bmatrix}\right)=\begin{bmatrix}1\\1\\0\end{bmatrix},\ f\left(\begin{bmatrix}1\\-1\\0\end{bmatrix}\right)=\begin{bmatrix}-1\\-2\\3\end{bmatrix},\ f\left(\begin{bmatrix}1\\0\\-1\end{bmatrix}\right)=\begin{bmatrix}1\\-1\\-3\end{bmatrix} \]

によって線形変換 \(f:\mathbb R^3\to\mathbb R^3\) を定めるとき，以下の設問に答えよ．


#### (14) 基底になる条件

問題文 (14)

\(\mathcal A=(\boldsymbol{a}_1,\boldsymbol{a}_2,\boldsymbol{a}_3)\) が \(\mathbb R^3\) の基底になるための \(c\) の条件を求めよ．


ステップ1　行列式を計算する

3本のベクトルが \(\mathbb R^3\) の基底になる条件は、並べた行列の行列式が \(0\) でないことです。第3行で展開します。

\[ \begin{vmatrix}-1&1&c\\1&-1&0\\1&0&-1\end{vmatrix}=1\cdot\begin{vmatrix}1&c\\-1&0\end{vmatrix}+(-1)\cdot\begin{vmatrix}-1&1\\1&-1\end{vmatrix}=c-0=c \]


答え

\[ c\neq0 \]


検算

\(c=0\) のとき \(\boldsymbol{a}_1+\boldsymbol{a}_2+\boldsymbol{a}_3=\boldsymbol{0}\) となり、確かに1次従属です。


#### (15) 基底変換行列

問題文 (15)

\(c=1\) とする．基底 \(\mathcal A\) から基底 \(\mathcal B=(\boldsymbol{b}_1,\boldsymbol{b}_2,\boldsymbol{b}_3)\) への基底変換行列を求めよ．


ステップ1　関係式を書く

求める行列 \(P\) は \([\,\boldsymbol{b}_1\ \boldsymbol{b}_2\ \boldsymbol{b}_3\,]=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\ \boldsymbol{a}_3\,]P\) をみたします。\([\,\boldsymbol{a}_1\ \boldsymbol{a}_2\ \boldsymbol{a}_3\,|\,\boldsymbol{b}_1\ \boldsymbol{b}_2\ \boldsymbol{b}_3\,]\) を簡約化すると、右側が \(P\) になります。

ステップ2　簡約化する

\[ \left[\begin{array}{rrr|rrr}-1&1&1&0&1&-1\\1&-1&0&1&-1&1\\1&0&-1&-1&1&0\end{array}\right] \]

①と③を入れ替える。

\[ \left[\begin{array}{rrr|rrr}1&0&-1&-1&1&0\\1&-1&0&1&-1&1\\-1&1&1&0&1&-1\end{array}\right] \]

②−①、③＋①

\[ \begin{aligned}\text{②：}&\ (1,\,-1,\,0,\,1,\,-1,\,1)-(1,\,0,\,-1,\,-1,\,1,\,0)\\&=(0,\,-1,\,1,\,2,\,-2,\,1)\\\text{③：}&\ (-1,\,1,\,1,\,0,\,1,\,-1)+(1,\,0,\,-1,\,-1,\,1,\,0)\\&=(0,\,1,\,0,\,-1,\,2,\,-1)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&-1&-1&1&0\\0&-1&1&2&-2&1\\0&1&0&-1&2&-1\end{array}\right] \]

②と③を入れ替える。

\[ \left[\begin{array}{rrr|rrr}1&0&-1&-1&1&0\\0&1&0&-1&2&-1\\0&-1&1&2&-2&1\end{array}\right] \]

③＋②

\[ \begin{aligned}\text{③：}&\ (0,\,-1,\,1,\,2,\,-2,\,1)+(0,\,1,\,0,\,-1,\,2,\,-1)\\&=(0,\,0,\,1,\,1,\,0,\,0)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&-1&-1&1&0\\0&1&0&-1&2&-1\\0&0&1&1&0&0\end{array}\right] \]

①＋③

\[ \begin{aligned}\text{①：}&\ (1,\,0,\,-1,\,-1,\,1,\,0)+(0,\,0,\,1,\,1,\,0,\,0)\\&=(1,\,0,\,0,\,0,\,1,\,0)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&0&0&1&0\\0&1&0&-1&2&-1\\0&0&1&1&0&0\end{array}\right] \]


答え

\[ \begin{bmatrix}0&1&0\\-1&2&-1\\1&0&0\end{bmatrix} \]


検算

第1列は \(\boldsymbol{b}_1=-\boldsymbol{a}_2+\boldsymbol{a}_3\) を表します。\(-1+1=0\)、\(1+0=1\)、\(0-1=-1\) で一致します。


#### (16) 標準基底に関する表現行列

問題文 (16)

\(\mathbb R^3\) の標準基底に関する \(f\) の表現行列を求めよ．


ステップ1　関係式を書く

求める行列を \(F\) とすると \(f(\boldsymbol{x})=F\boldsymbol{x}\) です。与えられた3つの条件を横に並べて、1つの式にします。

\[ F\begin{bmatrix}-1&1&1\\1&-1&0\\1&0&-1\end{bmatrix}=\begin{bmatrix}1&-1&1\\1&-2&-1\\0&3&-3\end{bmatrix} \]

左の行列は、\(c=1\) のときの \(A=[\,\boldsymbol{a}_1\ \boldsymbol{a}_2\ \boldsymbol{a}_3\,]\) です。

ステップ2　逆行列を求める

(15) と同じ操作で \(A^{-1}\) が求まります。

\[ \left[\begin{array}{rrr|rrr}-1&1&1&1&0&0\\1&-1&0&0&1&0\\1&0&-1&0&0&1\end{array}\right] \]

①と③を入れ替える。

\[ \left[\begin{array}{rrr|rrr}1&0&-1&0&0&1\\1&-1&0&0&1&0\\-1&1&1&1&0&0\end{array}\right] \]

②−①、③＋①

\[ \begin{aligned}\text{②：}&\ (1,\,-1,\,0,\,0,\,1,\,0)-(1,\,0,\,-1,\,0,\,0,\,1)\\&=(0,\,-1,\,1,\,0,\,1,\,-1)\\\text{③：}&\ (-1,\,1,\,1,\,1,\,0,\,0)+(1,\,0,\,-1,\,0,\,0,\,1)\\&=(0,\,1,\,0,\,1,\,0,\,1)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&-1&0&0&1\\0&-1&1&0&1&-1\\0&1&0&1&0&1\end{array}\right] \]

②と③を入れ替える。

\[ \left[\begin{array}{rrr|rrr}1&0&-1&0&0&1\\0&1&0&1&0&1\\0&-1&1&0&1&-1\end{array}\right] \]

③＋②

\[ \begin{aligned}\text{③：}&\ (0,\,-1,\,1,\,0,\,1,\,-1)+(0,\,1,\,0,\,1,\,0,\,1)\\&=(0,\,0,\,1,\,1,\,1,\,0)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&-1&0&0&1\\0&1&0&1&0&1\\0&0&1&1&1&0\end{array}\right] \]

①＋③

\[ \begin{aligned}\text{①：}&\ (1,\,0,\,-1,\,0,\,0,\,1)+(0,\,0,\,1,\,1,\,1,\,0)\\&=(1,\,0,\,0,\,1,\,1,\,1)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&0&1&1&1\\0&1&0&1&0&1\\0&0&1&1&1&0\end{array}\right] \]

ステップ3　右から掛ける

\[ F=\begin{bmatrix}1&-1&1\\1&-2&-1\\0&3&-3\end{bmatrix}\begin{bmatrix}1&1&1\\1&0&1\\1&1&0\end{bmatrix}=\begin{bmatrix}1&2&0\\-2&0&-1\\0&-3&3\end{bmatrix} \]


答え

\[ \begin{bmatrix}1&2&0\\-2&0&-1\\0&-3&3\end{bmatrix} \]


検算

\[ \begin{bmatrix}1&2&0\\-2&0&-1\\0&-3&3\end{bmatrix}\begin{bmatrix}-1\\1\\1\end{bmatrix}=\begin{bmatrix}1\\1\\0\end{bmatrix} \]


注意する点

\(A^{-1}\) は右から掛けます。左から掛けると別の行列になります。


#### (17) 基底 \(\mathcal A\) に関する表現行列

問題文 (17)

\(c=1\) とする．\(f\) の基底 \(\mathcal A\) に関する表現行列を求めよ．


ステップ1　関係式を書く

求める行列を \(Q\) とすると、\([\,f(\boldsymbol{a}_1)\ f(\boldsymbol{a}_2)\ f(\boldsymbol{a}_3)\,]=AQ\) です。左辺は問題文で与えられた3本のベクトルなので、\(A^{-1}\) を左から掛けます。

ステップ2　計算する

\[ Q=\begin{bmatrix}1&1&1\\1&0&1\\1&1&0\end{bmatrix}\begin{bmatrix}1&-1&1\\1&-2&-1\\0&3&-3\end{bmatrix}=\begin{bmatrix}2&0&-3\\1&2&-2\\2&-3&0\end{bmatrix} \]


答え

\[ \begin{bmatrix}2&0&-3\\1&2&-2\\2&-3&0\end{bmatrix} \]


検算

第1列は \(f(\boldsymbol{a}_1)=2\boldsymbol{a}_1+\boldsymbol{a}_2+2\boldsymbol{a}_3\) を表します。成分は \(-2+1+2=1\)、\(2-1+0=1\)、\(2+0-2=0\) で一致します。


注意する点

公式 \(A^{-1}FA\) でも求まりますが、\(FA\) は問題文の行列そのものなので、(16) の結果を使わずに計算できます。


### 大問7　固有値と行列の極限

問題文 大問7

3 次正方行列 \(M=\begin{bmatrix}1&-1&2\\2&4&-4\\1&1&0\end{bmatrix}\) に対して，以下の設問に答えよ．


#### (18) 固有値

問題文 (18)

\(M\) の固有値をすべて求めよ．


ステップ1　共通因数を作る

②−2×③ を行うと、②から \(\lambda-2\) をくくり出せます。

\[ \begin{vmatrix}\lambda-1&1&-2\\-2&\lambda-4&4\\-1&-1&\lambda\end{vmatrix}=\begin{vmatrix}\lambda-1&1&-2\\0&\lambda-2&4-2\lambda\\-1&-1&\lambda\end{vmatrix}=(\lambda-2)\begin{vmatrix}\lambda-1&1&-2\\0&1&-2\\-1&-1&\lambda\end{vmatrix} \]

ステップ2　展開する

①−② を行うと、第1行が \(\lambda-1,0,0\) になります。

\[ (\lambda-2)\begin{vmatrix}\lambda-1&0&0\\0&1&-2\\-1&-1&\lambda\end{vmatrix}=(\lambda-2)(\lambda-1)\begin{vmatrix}1&-2\\-1&\lambda\end{vmatrix}=(\lambda-1)(\lambda-2)^2 \]


答え

\[ 1,\ 2 \]


検算

固有値の和 \(1+2+2=5\) は、対角成分の和 \(1+4+0=5\) と一致します。


#### (19) 固有空間の基底

問題文 (19)

\(M\) の最小の固有値に対する固有空間の基底を１つ求めよ．ただし，基底をなすベクトルはすべての成分が整数となるように選ぶこと．


ステップ1　固有値 \(1\) の連立方程式を解く

\((E-M)\boldsymbol{x}=\boldsymbol{0}\) を解きます。

\[ \begin{bmatrix}0&1&-2\\-2&-3&4\\-1&-1&1\end{bmatrix} \]

①と③を入れ替える。

\[ \begin{bmatrix}-1&-1&1\\-2&-3&4\\0&1&-2\end{bmatrix} \]

①÷\((-1)\)

\[ \begin{bmatrix}1&1&-1\\-2&-3&4\\0&1&-2\end{bmatrix} \]

②＋2×①

\[ \begin{aligned}\text{②：}&\ (-2,\,-3,\,4)+2(1,\,1,\,-1)\\&=(0,\,-1,\,2)\end{aligned} \]

\[ \begin{bmatrix}1&1&-1\\0&-1&2\\0&1&-2\end{bmatrix} \]

③＋②

\[ \begin{aligned}\text{③：}&\ (0,\,1,\,-2)+(0,\,-1,\,2)\\&=(0,\,0,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&1&-1\\0&-1&2\\0&0&0\end{bmatrix} \]

②÷\((-1)\)

\[ \begin{bmatrix}1&1&-1\\0&1&-2\\0&0&0\end{bmatrix} \]

①−②

\[ \begin{aligned}\text{①：}&\ (1,\,1,\,-1)-(0,\,1,\,-2)\\&=(1,\,0,\,1)\end{aligned} \]

\[ \begin{bmatrix}1&0&1\\0&1&-2\\0&0&0\end{bmatrix} \]

ステップ2　解を書く

\(x_1=-x_3\)、\(x_2=2x_3\) です。\(x_3=1\) とします。


答え

\[ \left(\begin{bmatrix}-1\\2\\1\end{bmatrix}\right) \]


検算

\[ \begin{bmatrix}1&-1&2\\2&4&-4\\1&1&0\end{bmatrix}\begin{bmatrix}-1\\2\\1\end{bmatrix}=\begin{bmatrix}-1\\2\\1\end{bmatrix} \]


#### (20) 行列の極限

問題文 (20)

行列 \(N=\displaystyle\lim_{n\to\infty}2^{-n}M^n\) を求めよ．ただし，\(N\) は「\(M\) の \(n\) 乗 \(M^n\) の \((i,j)\) 成分を \(m_{ij}(n)\) と書いたとき \(\displaystyle\lim_{n\to\infty}2^{-n}m_{ij}(n)\) を \((i,j)\) 成分とする 3 次正方行列」を表す．


ステップ1　固有値 \(2\) の固有空間を求める

\((2E-M)\boldsymbol{x}=\boldsymbol{0}\) を解きます。

\[ \begin{bmatrix}1&1&-2\\-2&-2&4\\-1&-1&2\end{bmatrix} \]

②＋2×①、③＋①

\[ \begin{aligned}\text{②：}&\ (-2,\,-2,\,4)+2(1,\,1,\,-2)\\&=(0,\,0,\,0)\\\text{③：}&\ (-1,\,-1,\,2)+(1,\,1,\,-2)\\&=(0,\,0,\,0)\end{aligned} \]

\[ \begin{bmatrix}1&1&-2\\0&0&0\\0&0&0\end{bmatrix} \]

\(x_1=-x_2+2x_3\) なので、2次元の固有空間の基底は次の2本です。

\[ \begin{bmatrix}-1\\1\\0\end{bmatrix},\qquad\begin{bmatrix}2\\0\\1\end{bmatrix} \]

ステップ2　対角化する

(19) のベクトルと合わせて、固有値 \(2,2,1\) の順に並べます。

\[ P=\begin{bmatrix}-1&2&-1\\1&0&2\\0&1&1\end{bmatrix},\qquad P^{-1}MP=\begin{bmatrix}2&0&0\\0&2&0\\0&0&1\end{bmatrix} \]

ステップ3　\(P^{-1}\) を求める

\[ \left[\begin{array}{rrr|rrr}-1&2&-1&1&0&0\\1&0&2&0&1&0\\0&1&1&0&0&1\end{array}\right] \]

①と②を入れ替える。

\[ \left[\begin{array}{rrr|rrr}1&0&2&0&1&0\\-1&2&-1&1&0&0\\0&1&1&0&0&1\end{array}\right] \]

②＋①

\[ \begin{aligned}\text{②：}&\ (-1,\,2,\,-1,\,1,\,0,\,0)+(1,\,0,\,2,\,0,\,1,\,0)\\&=(0,\,2,\,1,\,1,\,1,\,0)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&2&0&1&0\\0&2&1&1&1&0\\0&1&1&0&0&1\end{array}\right] \]

②と③を入れ替える。

\[ \left[\begin{array}{rrr|rrr}1&0&2&0&1&0\\0&1&1&0&0&1\\0&2&1&1&1&0\end{array}\right] \]

③−2×②

\[ \begin{aligned}\text{③：}&\ (0,\,2,\,1,\,1,\,1,\,0)-2(0,\,1,\,1,\,0,\,0,\,1)\\&=(0,\,0,\,-1,\,1,\,1,\,-2)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&2&0&1&0\\0&1&1&0&0&1\\0&0&-1&1&1&-2\end{array}\right] \]

③÷\((-1)\)

\[ \left[\begin{array}{rrr|rrr}1&0&2&0&1&0\\0&1&1&0&0&1\\0&0&1&-1&-1&2\end{array}\right] \]

①−2×③、②−③

\[ \begin{aligned}\text{①：}&\ (1,\,0,\,2,\,0,\,1,\,0)-2(0,\,0,\,1,\,-1,\,-1,\,2)\\&=(1,\,0,\,0,\,2,\,3,\,-4)\\\text{②：}&\ (0,\,1,\,1,\,0,\,0,\,1)-(0,\,0,\,1,\,-1,\,-1,\,2)\\&=(0,\,1,\,0,\,1,\,1,\,-1)\end{aligned} \]

\[ \left[\begin{array}{rrr|rrr}1&0&0&2&3&-4\\0&1&0&1&1&-1\\0&0&1&-1&-1&2\end{array}\right] \]

ステップ4　極限をとる

\(2^{-n}M^n=P\,(2^{-n}D^n)\,P^{-1}\) で、\(D^n\) の対角成分は \(2^n,2^n,1\) です。\(2^{-n}\) を掛けると \(1,1,2^{-n}\) となり、\(n\to\infty\) で最後の成分だけが \(0\) になります。

\[ N=\begin{bmatrix}-1&2&-1\\1&0&2\\0&1&1\end{bmatrix}\begin{bmatrix}1&0&0\\0&1&0\\0&0&0\end{bmatrix}\begin{bmatrix}2&3&-4\\1&1&-1\\-1&-1&2\end{bmatrix}=\begin{bmatrix}0&-1&2\\2&3&-4\\1&1&-1\end{bmatrix} \]


答え

\[ \begin{bmatrix}0&-1&2\\2&3&-4\\1&1&-1\end{bmatrix} \]


検算

\(N\) は、固有値 \(2\) の固有ベクトルを変えず、固有値 \(1\) の固有ベクトルを \(\boldsymbol{0}\) に写す行列です。\(M-E\) も同じ性質をもつので \(N=M-E\) となるはずで、\(M\) の対角成分から \(1\) を引くと確かに一致します。


注意する点

\(P\) の列の順番と、対角行列の固有値の順番をそろえます。(19) のベクトルを第3列に置いたので、\(1\) は \((3,3)\) 成分に来ます。


## 原稿メモ（ページには載せない）

- 期末対策ページ（数学演習第二_期末対策.md）と同じ形式の元原稿です。「検算」「注意する点」は普通の段落で、囲みにはしていません。
- 問題文は問題用紙の写し、答えは公式解答と照合済みです。解き方の文章と検算は書き下ろしです。
- 図は［図：…］の行に描く内容を書いています。
- 公式の解説 (1) の原始関数の第2項は \(\dfrac32y\) と印刷されていますが、正しくは \(\dfrac32y^2\) です（答えには影響しません）。この原稿では正しい形で計算しています。
