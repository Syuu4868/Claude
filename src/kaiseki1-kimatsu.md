解析学1 期末テスト対策
解析学1　期末テスト対策　範囲：微分方程式（第8回 8.1〜8.3，第9回 9.1・9.2），級数と整級数（教科書 6.1・6.2）　（試験範囲は未確認）

# 期末テスト対策

## 微分方程式（第8回・第9回）

### 微分方程式の用語（8.1・8.2）

定義 微分方程式と解

(1) 知りたい関数（例：\(N(t)\)，\(y(x)\)）を **未知関数** という．

(2) 未知関数の微分を含む方程式を **微分方程式**（DE）という．

(3) 微分方程式を満たす関数を求めることを **微分方程式を解く** といい，求めた関数を **微分方程式の解** という．

(4) どんな数でもよい定数を **任意定数** という（\(C\in\mathbb{R}\) と書く）．

(5) 任意定数を含んだ解を **一般解**，任意定数に値を代入した解を **特殊解** という．

(6) \(N(2026)=83\) や \(y(0)=e^{-1/2}\) のような条件を **初期条件** という．

定義 微分方程式の階数

式に現れる微分のうち，最高次の微分が \(n\) 階のとき，\(n\) 階の DE という．

例

(1) \(y''y-y'''y'+x=1\) は最高次が \(y'''\) なので 3 階の DE．

(2) \(2yy''''-(y''')^2=-4x\) は最高次が \(y''''\) なので 4 階の DE．

### 基本の形 \(y'=\gamma y\)（8.1）

定理 \(y'=\gamma y\) の一般解

\[
\frac{d}{dt}N(t)=\gamma N(t)\quad\text{の一般解は}\quad N(t)=Ce^{\gamma t}\quad(C\in\mathbb{R})
\]

注意

\(\gamma=1\) のときが授業の（ウ）で，一般解は \(N(t)=Ce^t\)．初期条件 \(N(a)=b\) があれば，\(Ce^{a}=b\) から \(C=be^{-a}\) と決まり，\(N(t)=be^{t-a}\) となる．

### \(n\) 回積分で解ける DE（8.2）

手順 \(\dfrac{d^ny}{dx^n}=f(x)\) の解き方

ステップ1　両辺を \(x\) で不定積分する．積分するたびに任意定数を 1 個ずつ付ける．

ステップ2　これを \(n\) 回くり返す．任意定数は \(n\) 個現れる．

ステップ3　\(\dfrac{\widetilde{C}_1}{2}\) のような定数倍は，改めて \(C_1\) とおき直してよい（\(\widetilde{C}_1\) が \(\mathbb{R}\) 全体を動けば \(\dfrac{\widetilde{C}_1}{2}\) も \(\mathbb{R}\) 全体を動く）．

例題

\[
\frac{d^3y}{dx^3}=\sin x
\]

の一般解は？

### 解答

ステップ1　\(\dfrac{d^2y}{dx^2}=-\cos x+\widetilde{C}_1\)

ステップ2　\(y'=-\sin x+\widetilde{C}_1x+C_2\)

ステップ3　もう一度積分し，\(C_1=\dfrac{\widetilde{C}_1}{2}\) とおき直す．

\[
y=\cos x+\dfrac{\widetilde{C}_1}{2}x^2+C_2x+C_3
\]

答え

\[
y=\cos x+C_1x^2+C_2x+C_3\quad(C_1,C_2,C_3\in\mathbb{R})
\]

### 変数分離形（8.3）

定義 変数分離形

\(y(x)\) に関する 1 階の DE で，

\[
\frac{dy}{dx}=f(x)g(y)
\]

の形のものを **変数分離形** という．

手順 変数分離形の解き方

ステップ1　\(g(y)\neq 0\) として両辺を \(g(y)\) で割り，\(\dfrac{1}{g(y)}\dfrac{dy}{dx}=f(x)\) にする．

ステップ2　両辺を \(x\) で積分する．左辺は \(\displaystyle\int\frac{1}{g(y)}\,dy\) になる．

ステップ3　\(y\) について解く．\(\log|y|=F(x)+C_1\) の形になったら，\(y=\pm e^{C_1}e^{F(x)}\) とし，\(\pm e^{C_1}\) を改めて \(C\) とおく．

ステップ4　\(g(y)=0\) となる定数関数（例：\(y\equiv 0\)）が解かどうかを調べ，一般解に含めてよいか確かめる．

ステップ5　求めた \(y(x)\) をもとの式に代入して確認する．初期条件があれば最後に代入して \(C\) を決める．

注意 つまずきやすい点

(1) \(\displaystyle\int\frac{1}{y}\,dy=\log|y|\) と絶対値を付ける．

(2) \(\pm e^{C_1}\) は 0 以外のすべての実数を動く．\(y\equiv 0\) も解なら，合わせて \(C\in\mathbb{R}\) と書ける．

(3) \(\cos x\) を積分すると \(\sin x\)（\(-\sin x\) ではない）．

(4) 初期条件は一般解を出してから代入する．\(e^0=1\) に注意．

例題 授業の例

\[
\frac{dy}{dx}=3x^2y
\]

の一般解は？

### 解答

ステップ1　\(y\neq 0\) として \(\dfrac{1}{y}\dfrac{dy}{dx}=3x^2\)

ステップ2　両辺を \(x\) で積分して \(\log|y|=x^3+C_1\quad(C_1\in\mathbb{R})\)

ステップ3　\(y=\pm e^{C_1}e^{x^3}\) より

\[
y(x)=C_2e^{x^3}\quad(C_2\in\mathbb{R}\setminus\{0\})
\]

ステップ4　\(y\equiv 0\) も解なので，合わせて一般解となる．

答え

\[
y(x)=Ce^{x^3}\quad(C\in\mathbb{R})
\]

例題 問3（レポート）

\[
y'=(\cos x)y
\]

(1) 一般解は？

(2) \(y(0)=e^{-1/2}\) を満たす解は？

### 解答

ステップ1　\(y\neq 0\) として \(\dfrac{1}{y}\dfrac{dy}{dx}=\cos x\)

ステップ2　両辺を \(x\) で積分して \(\log|y|=\sin x+C_1\quad(C_1\in\mathbb{R})\)

ステップ3　\(y=\pm e^{C_1}e^{\sin x}\)．\(y\equiv 0\) も解なので \(y(x)=Ce^{\sin x}\quad(C\in\mathbb{R})\)

ステップ4　\(y(0)=Ce^{\sin 0}=C\) なので \(C=e^{-1/2}\)

答え

\[
\text{(1)}\ y(x)=Ce^{\sin x}\ (C\in\mathbb{R}),\qquad\text{(2)}\ y(x)=e^{\sin x-1/2}
\]

### 同次形（9.1）

定義 同次形

\(y(x)\) に関する 1 階の DE で，

\[
\frac{dy}{dx}=f\left(\frac{y}{x}\right)
\]

の形のものを **同次形** という．

手順 同次形の解き方

ステップ1　\(y(x)=x\,z(x)\) とおき，未知関数を \(y(x)\) から \(z(x)\) に変える．積の微分より

\[
\frac{dy}{dx}=z+x\frac{dz}{dx}
\]

ステップ2　もとの式に代入すると，\(z(x)\) の変数分離形になる．

\[
z+x\frac{dz}{dx}=f(z)\iff\frac{dz}{dx}=\frac{1}{x}\bigl(f(z)-z\bigr)
\]

ステップ3　変数分離形の方法で \(z(x)\) を求める．

ステップ4　\(z=\dfrac{y}{x}\) を代入して \(y(x)\) の式に戻す．

例題 授業の例

\[
y'=-\frac{x}{y}
\]

を解け．

### 解答

ステップ1　\(f(t)=-\dfrac{1}{t}\) とおくと \(y'=f\left(\dfrac{y}{x}\right)\) なので同次形である．\(y(x)=x\,z(x)\) とおくと

\[
z+x\frac{dz}{dx}=-\frac{1}{z}\iff\frac{dz}{dx}=-\frac{1}{x}\left(z+\frac{1}{z}\right)
\]

ステップ2　\(z+\dfrac{1}{z}=\dfrac{z^2+1}{z}\) なので，変数を分離して両辺を 2 倍すると

\[
\frac{2z}{z^2+1}\frac{dz}{dx}=-\frac{2}{x}
\]

ステップ3　両辺を \(x\) で積分する．

\[
\begin{aligned}
&\log(z^2+1)=-2\log|x|+C_1\quad(C_1\in\mathbb{R})\\
&\iff\log\{(z^2+1)x^2\}=C_1\\
&\iff(z^2+1)x^2=e^{C_1}
\end{aligned}
\]

ステップ4　\(z=\dfrac{y}{x}\) を代入し，\(C=e^{C_1}\) とおく．

答え

\[
x^2+y^2=C\quad(C\text{ は定数})
\]

注意

(1) \(y=\pm\sqrt{C-x^2}\) と書いてもよい．

(2) \(C=e^{C_1}>0\) で，\(C\) は \(\mathbb{R}\) 全体を動くわけではない．そのため「\(C\) は任意定数」ではなく「\(C\) は定数」と書く（この授業のルール）．

例題 第9回 問1（教科書 p.163）

\[
y'=-\frac{x+2y}{y}
\]

を解け．

### 解答

ステップ1　右辺の分母と分子を \(x\) で割ると同次形と分かる．

\[
-\frac{x+2y}{y}=-\frac{1+2\frac{y}{x}}{\frac{y}{x}}=f\left(\frac{y}{x}\right),\quad f(t)=-\frac{1+2t}{t}
\]

ステップ2　\(y(x)=x\,z(x)\) とおくと

\[
\begin{aligned}
&z+x\frac{dz}{dx}=-\frac{1+2z}{z}\\
&\implies\frac{dz}{dx}=-\frac{1}{x}\left(\frac{1+2z}{z}+z\right)=-\frac{1}{x}\cdot\frac{(1+z)^2}{z}\\
&\implies\frac{z}{(1+z)^2}\frac{dz}{dx}=-\frac{1}{x}
\end{aligned}
\]

ステップ3　両辺を \(x\) で積分する．左辺は分子を \(z=(1+z)-1\) と見て分ける．

\[
\begin{aligned}
\int\frac{z}{(1+z)^2}\,dz&=\int\frac{1}{1+z}\,dz-\int\frac{1}{(1+z)^2}\,dz\\
&=\log|1+z|+\frac{1}{1+z}+C_1
\end{aligned}
\]

よって，定数をまとめて

\[
\log|1+z|+\frac{1}{1+z}=-\log|x|+C
\]

ステップ4　\(z=\dfrac{y}{x}\) を代入する．

\[
\log|1+z|=\log|x+y|-\log|x|,\qquad\frac{1}{1+z}=\frac{x}{x+y}
\]

なので，両辺の \(-\log|x|\) が消える．

答え

\[
\log|x+y|+\frac{x}{x+y}=C\quad(C\text{ は定数})
\]

補足

ステップ2 では \(1+z\neq 0\) として割っている．\(1+z=0\) にあたる \(y=-x\) も，代入すると \(y'=-1\)，右辺も \(-1\) となり解である．

### 1 階線形 DE（9.2）

定義 \(n\) 階線形微分方程式

\(y(x)\) に関する次の \(n\) 階の DE を **\(n\) 階線形微分方程式** という．

\[
y^{(n)}+p_{n-1}(x)y^{(n-1)}+\cdots+p_1(x)y'+p_0(x)y=q(x)
\]

ここで \(p_{n-1}(x),\ \ldots,\ p_0(x),\ q(x)\) は与えられた関数である．

(1) \(q(x)=0\) のとき **斉次**（せいじ），\(q(x)\neq 0\) のとき **非斉次** という．

(2) \(p_{n-1}(x),\ \ldots,\ p_0(x)\) がすべて定数のとき **定数係数** という．

例

(1) \(y'+(\sin x)y=\cos x\) は非斉次な 1 階線形 DE．

(2) \(y'+(\sin x)y=0\) は斉次な 1 階線形 DE．

(3) \(y''+5y'+6y=\cos x\) は非斉次な定数係数 2 階線形 DE．

手順 1 階線形 DE \(y'+p(x)y=q(x)\) の解き方

ステップ1　\(A'(x)=p(x)\) となる \(A(x)\) を 1 つ見つける（積分定数は付けなくてよい）．

ステップ2　両辺に \(e^{A(x)}\) を掛ける．積の微分より，左辺は 1 つの微分にまとまる．

\[
e^{A(x)}\bigl(y'+A'(x)y\bigr)=\frac{d}{dx}\bigl(e^{A(x)}y\bigr)
\]

ステップ3　両辺を \(x\) で積分する．

\[
e^{A(x)}y=\int e^{A(x)}q(x)\,dx
\]

ステップ4　右辺の積分を計算して任意定数 \(C\) を付け，両辺に \(e^{-A(x)}\) を掛けて \(y\) を求める．

注意 つまずきやすい点

(1) \(p(x)\) は符号ごと読み取る．\(y'-(\cos x)y=\cos x\) なら \(p(x)=-\cos x\)，\(A(x)=-\sin x\)．

(2) \(C\) は積分した時点で付ける．最後に \(e^{-A(x)}\) を掛けるとき，\(C\) にも掛かる．

例題 授業の例

\[
\frac{dy}{dx}+2xy=e^{-x^2}\cos x
\]

の一般解を求めよ．

### 解答

ステップ1　\(A(x)=x^2\) とおくと \(A'(x)=2x\) となる．

ステップ2　両辺に \(e^{x^2}\) を掛けると，\(e^{x^2}e^{-x^2}=1\) より

\[
\frac{d}{dx}\bigl(e^{x^2}y\bigr)=\cos x
\]

ステップ3　両辺を \(x\) で積分して

\[
e^{x^2}y=\sin x+C\quad(C\in\mathbb{R})
\]

答え

\[
y(x)=e^{-x^2}(\sin x+C)\quad(C\in\mathbb{R})
\]

例題 第9回 問2

\[
\frac{dy}{dx}-(\cos x)y=\cos x
\]

(1) 一般解は？

(2) \(y(0)=0\) を満たす解は？

### 解答

ステップ1　(1) \(A(x)=-\sin x\) とおくと \(A'(x)=-\cos x\) となる．

ステップ2　両辺に \(e^{-\sin x}\) を掛けて

\[
\frac{d}{dx}\bigl(e^{-\sin x}y\bigr)=e^{-\sin x}\cos x
\]

ステップ3　\(\bigl(-e^{-\sin x}\bigr)'=e^{-\sin x}\cos x\) なので，両辺を \(x\) で積分して

\[
e^{-\sin x}y=-e^{-\sin x}+C\quad(C\in\mathbb{R})
\]

ステップ4　両辺に \(e^{\sin x}\) を掛けて

\[
y(x)=-1+Ce^{\sin x}\quad(C\in\mathbb{R})
\]

ステップ5　(2) \(y(0)=-1+C=0\) より \(C=1\)．

答え

\[
\text{(1)}\ y(x)=-1+Ce^{\sin x}\ (C\in\mathbb{R}),\qquad\text{(2)}\ y(x)=-1+e^{\sin x}
\]

### 線形重ね合わせ（9.2）

定理 線形重ね合わせ

斉次な \(n\) 階線形 DE

\[
y^{(n)}+p_{n-1}(x)y^{(n-1)}+\cdots+p_1(x)y'+p_0(x)y=0\quad\cdots(\ast)
\]

の解を \(y_1(x)\)，\(y_2(x)\) とする．このとき，定数 \(C_1\)，\(C_2\) に対して \(C_1y_1(x)+C_2y_2(x)\) も \((\ast)\) の解となる．

### 証明

授業では「各自考えよ」とされた部分．

\(y=C_1y_1+C_2y_2\) とおくと，微分の線形性より \(k=0,1,\ldots,n\) に対して

\[
y^{(k)}=C_1y_1^{(k)}+C_2y_2^{(k)}\quad\cdots①
\]

\(p_n(x)=1\) とおき，①を \((\ast)\) の左辺に代入すると

\[
\sum_{k=0}^{n}p_k(x)y^{(k)}=C_1\sum_{k=0}^{n}p_k(x)y_1^{(k)}+C_2\sum_{k=0}^{n}p_k(x)y_2^{(k)}
\]

\(y_1\)，\(y_2\) は \((\ast)\) の解なので，右辺は \(C_1\cdot 0+C_2\cdot 0=0\)．よって \(y\) も \((\ast)\) の解である．

注意

この定理は斉次のときだけ使える．非斉次（\(q(x)\neq 0\)）では，解を足しても解になるとは限らない．

### 解き方の選び方

手順 1 階の DE を見たときの順番

ステップ1　\(y'=f(x)g(y)\) と積に分けられる → 変数分離形

ステップ2　右辺が \(\dfrac{y}{x}\) だけの式になる（分母と分子を \(x\) で割ってみる） → 同次形．\(y=xz\) とおく

ステップ3　\(y'+p(x)y=q(x)\) の形になる → 1 階線形．\(e^{A(x)}\) を掛ける

ステップ4　\(\dfrac{d^ny}{dx^n}=f(x)\) の形なら，階数によらず \(n\) 回積分する

### よく使う積分

補足 不定積分の表（積分定数は省略）

\[
\begin{aligned}
&\int x^n\,dx=\frac{x^{n+1}}{n+1}\ (n\neq -1),\qquad \int\frac{1}{x}\,dx=\log|x|\\
&\int e^{ax}\,dx=\frac{1}{a}e^{ax}\ (a\neq 0),\qquad \int\sin x\,dx=-\cos x,\qquad \int\cos x\,dx=\sin x\\
&\int\frac{1}{1+x^2}\,dx=\mathrm{Tan}^{-1}x,\qquad \int\frac{1}{\sqrt{1-x^2}}\,dx=\mathrm{Sin}^{-1}x
\end{aligned}
\]

## 級数と整級数（教科書 6.1・6.2）

問題と解答は「教科書 p.146 の解答例」「教科書 p.157 の解答例」のプリントによる．教科書は三宅敏恒『入門微分積分』（培風館）．

### 級数の収束と判定法（6.1）

定義 級数の収束

部分和 \(S_n=\displaystyle\sum_{k=1}^{n}a_k\) が \(n\to\infty\) で収束するとき，級数 \(\displaystyle\sum_{n=1}^{\infty}a_n\) は **収束する** といい，その極限を級数の **和** という．

定理 収束する級数の項

\[
\sum_{n=1}^{\infty}a_n\text{ が収束する}\implies\lim_{n\to\infty}a_n=0
\]

対偶から，\(a_n\) が 0 に収束しなければ級数は発散する．逆は成り立たない（\(\sum\frac{1}{n}\) は発散する）．

定理 比較原理

\(0\leq a_n\leq b_n\) とする．

(1) \(\sum b_n\) が収束すれば，\(\sum a_n\) も収束する．

(2) \(\sum a_n\) が発散すれば，\(\sum b_n\) も発散する．

定理 コーシーの判定法・ダランベールの判定法

\(a_n>0\) とし，次のどちらかの極限 \(L\) を求める．

\[
\text{コーシー：}L=\lim_{n\to\infty}\sqrt[n]{a_n},\qquad\text{ダランベール：}L=\lim_{n\to\infty}\frac{a_{n+1}}{a_n}
\]

\(L<1\) なら収束，\(L>1\)（\(L=\infty\) を含む）なら発散する．\(L=1\) のときは，この方法では判定できない．

手順 判定法の選び方

ステップ1　\((\cdots)^n\) や \((\cdots)^{n^2}\) がある → コーシー

ステップ2　\(n!\) や，\(n\) 個の積がある → ダランベール

ステップ3　\(L=1\) になった，または \(a_n\) が一般の数列 → 比較原理．\(a_n\to 0\) かどうかも確かめる

ステップ4　\(a_n=f(n)\) で \(f(x)\) が単調減少 → 広義積分と比べる（問題 6.1 の 5）

補足 よく使う極限

\[
\lim_{n\to\infty}\left(1+\frac{a}{n}\right)^n=e^a,\qquad\lim_{n\to\infty}\sqrt[n]{n}=1,\qquad\lim_{t\to 0}\frac{\sin t}{t}=1
\]

例題 問題 6.1 の 1

\(\displaystyle\sum_{n=1}^{\infty}a_n\) は収束する \(\implies\displaystyle\lim_{n\to\infty}a_n=0\) を示せ．

### 解答

第 \(n\) 項を部分和の差で表す．

\[
a_n=\sum_{k=1}^{n}a_k-\sum_{k=1}^{n-1}a_k\longrightarrow\sum_{k=1}^{\infty}a_k-\sum_{k=1}^{\infty}a_k=0\quad(n\to\infty)
\]

よって示せた．

例題 問題 6.1 の 2

級数の比較を用いてつぎを示せ．（\(a_n>0\)，\(b_n>0\)）

(1) \(\sum a_n\) は収束する \(\implies\sum a_n^k\ (k\geq 1)\) は収束する．

(2) \(\sum a_n\) は収束する \(\implies\sum\sqrt{a_na_{n+1}}\) は収束する．

(3) \(\sum a_n\)，\(\sum b_n\) は収束する \(\implies\sum a_nb_n\) は収束する．

### 解答

(1)　1 より \(\displaystyle\lim_{n\to\infty}a_n=0\)．収束する数列は有界なので，

\[
\exists M>0,\ \forall n\in\mathbb{N}\ [a_n\leq M]
\]

となる．これより

\[
a_n^k=a_n^{k-1}a_n\leq M^{k-1}a_n
\]

\(\sum M^{k-1}a_n\) は収束するので，比較原理より \(\sum a_n^k\) は収束する．

(2)　相加相乗平均の不等式より

\[
\sqrt{a_na_{n+1}}\leq\frac{a_n+a_{n+1}}{2}
\]

\(\sum\frac{a_n}{2}\) と \(\sum\frac{a_{n+1}}{2}\) は収束するので，比較原理より \(\sum\sqrt{a_na_{n+1}}\) は収束する．

(3)　(1) と同じく \(a_n\leq M\) となる \(M>0\) がある．これより

\[
a_nb_n\leq Mb_n
\]

\(\sum Mb_n\) は収束するので，比較原理より \(\sum a_nb_n\) は収束する．

例題 問題 6.1 の 3（コーシーの判定法）

\[
\begin{aligned}
&\text{(1)}\ \sum_{n=2}^{\infty}\left(\frac{n-1}{n}\right)^{n^2}\qquad\text{(2)}\ \sum_{n=1}^{\infty}\left(\frac{n+1}{n}\right)^{n^2}2^{-n}\\
&\text{(3)}\ \sum_{n=1}^{\infty}\left(\frac{n}{n+2}\right)^{n^2}e^n\qquad\text{(4)}\ \sum_{n=1}^{\infty}a^{n^2}b^n\ (a,b>0)
\end{aligned}
\]

### 解答

各級数の第 \(n\) 項を \(a_n\) とおく．

(1)

\[
\sqrt[n]{a_n}=\left(1-\frac{1}{n}\right)^n\to e^{-1}<1\quad\text{よって収束する．}
\]

(2)

\[
\sqrt[n]{a_n}=\left(1+\frac{1}{n}\right)^n2^{-1}\to\frac{e}{2}>1\quad\text{よって発散する．}
\]

(3)

\[
\sqrt[n]{a_n}=\left(\frac{n}{n+2}\right)^ne=\left(1+\frac{2}{n}\right)^{-n}e\to e^{-2}e=e^{-1}<1\quad\text{よって収束する．}
\]

(4)　\(\sqrt[n]{a_n}=a^nb\) なので

\[
\lim_{n\to\infty}\sqrt[n]{a_n}=\begin{cases}0&(0<a<1)\\b&(a=1)\\\infty&(a>1)\end{cases}
\]

よって，\(0<a<1\) のとき収束し，\(a>1\) のとき発散する．\(a=1\) のときは，\(0<b<1\) で収束し，\(b>1\) で発散する．\(a=b=1\) のときは各項が 1 なので発散する．

例題 問題 6.1 の 4（ダランベールの判定法）

\[
\begin{aligned}
&\text{(1)}\ \sum_{n=0}^{\infty}\frac{1}{n!}\qquad\text{(2)}\ \sum_{n=1}^{\infty}\frac{n^n}{n!}\qquad\text{(3)}\ \sum_{n=1}^{\infty}n\sin\frac{\pi}{2^n}\\
&\text{(4)}\ \sum_{n=1}^{\infty}\frac{(n!)^2}{(2n)!}\qquad\text{(5)}\ \sum_{n=1}^{\infty}\frac{(a+1)(2a+1)\cdots(na+1)}{(b+1)(2b+1)\cdots(nb+1)}\ (a,b>0)
\end{aligned}
\]

### 解答

各級数の第 \(n\) 項を \(a_n\) とおく．

(1)

\[
\frac{a_{n+1}}{a_n}=\frac{1}{n+1}\to 0<1\quad\text{よって収束する．}
\]

(2)

\[
\frac{a_{n+1}}{a_n}=\left(1+\frac{1}{n}\right)^n\to e>1\quad\text{よって発散する．}
\]

(3)　\(\dfrac{\sin t}{t}\to 1\ (t\to 0)\) が使える形に直す．

\[
\begin{aligned}
\frac{a_{n+1}}{a_n}&=\frac{n+1}{n}\cdot\frac{\sin\frac{\pi}{2^{n+1}}}{\sin\frac{\pi}{2^n}}\\
&=\frac{n+1}{n}\cdot\frac{1}{2}\cdot\frac{\sin\frac{\pi}{2^{n+1}}}{\frac{\pi}{2^{n+1}}}\cdot\frac{\frac{\pi}{2^n}}{\sin\frac{\pi}{2^n}}\to\frac{1}{2}<1
\end{aligned}
\]

よって収束する．

(4)

\[
\frac{a_{n+1}}{a_n}=\frac{(n+1)(n+1)}{(2n+2)(2n+1)}\to\frac{1}{4}<1\quad\text{よって収束する．}
\]

(5)

\[
\frac{a_{n+1}}{a_n}=\frac{(n+1)a+1}{(n+1)b+1}\to\frac{a}{b}
\]

よって，\(a<b\) のとき収束し，\(a>b\) のとき発散する．\(a=b\) のときは各項が 1 なので発散する．

例題 問題 6.1 の 5 (1)（積分評価）

\(f(x)\geq 0\) が区間 \([1,\infty)\) で単調減少のとき，\(\displaystyle\sum_{n=1}^{\infty}f(n)\) が収束する…（ア）必要十分条件は，広義積分 \(\displaystyle\int_1^{\infty}f(x)\,dx\) が収束する…（イ）ことであることを示せ．

### 解答

ステップ1　\(k\leq x\leq k+1\) で \(f(k+1)\leq f(x)\leq f(k)\) なので，

\[
f(k+1)\leq\int_k^{k+1}f(x)\,dx\leq f(k)\quad(k=1,2,\ldots)
\]

\(k=1,2,\ldots,n-1\) で足し合わせると

\[
\sum_{k=1}^{n-1}f(k+1)\leq\int_1^nf(x)\,dx\leq\sum_{k=1}^{n-1}f(k)\quad\cdots(\ast)
\]

ステップ2　（ア）\(\implies\)（イ）．\(a_n=\displaystyle\int_1^nf(x)\,dx\) とおく．\(f(x)\geq 0\) より \(\{a_n\}\) は単調増加で，\((\ast)\) の右の不等式から

\[
a_n\leq\sum_{k=1}^{n-1}f(k)\leq\sum_{k=1}^{\infty}f(k)<\infty
\]

\(\{a_n\}\) は単調増加かつ上に有界なので収束する．\(\displaystyle\int_1^Rf(x)\,dx\) は \(R\) について単調増加なので，広義積分も収束する．

ステップ3　（イ）\(\implies\)（ア）．\(b_n=\displaystyle\sum_{l=1}^{n}f(l)\) とおく．\(\{b_n\}\) は単調増加で，\((\ast)\) の左の不等式から

\[
b_n\leq f(1)+\int_1^nf(x)\,dx\leq f(1)+\int_1^{\infty}f(x)\,dx<\infty
\]

\(\{b_n\}\) は単調増加かつ上に有界なので収束する．以上で（ア）\(\iff\)（イ）が示せた．

### 整級数（6.2）

手順 収束半径 \(r\) の求め方

ステップ1　\(\displaystyle\sum a_nx^n\) の係数 \(a_n\) を読み取る．

ステップ2　次のどちらかで計算する（極限が 0 なら \(r=\infty\)，\(\infty\) なら \(r=0\)）．

\[
r=\left(\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|\right)^{-1},\qquad r=\left(\lim_{n\to\infty}\sqrt[n]{|a_n|}\right)^{-1}
\]

ステップ3　\(x^{2n}\) の形なら \(t=x^2\) とおいて \(t\) の収束半径 \(R\) を求め，\(r=\sqrt{R}\) とする．

定理 項別微分・項別積分

収束半径の内側では，整級数は項ごとに微分・積分してよい．収束半径は変わらない．

\[
\left(\sum_{n=0}^{\infty}a_nx^n\right)'=\sum_{n=1}^{\infty}na_nx^{n-1},\qquad\int_0^x\sum_{n=0}^{\infty}a_nt^n\,dt=\sum_{n=0}^{\infty}\frac{a_n}{n+1}x^{n+1}
\]

補足 覚えておくマクローリン展開

\[
\begin{aligned}
&\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n\ (|x|<1),\qquad e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!}\\
&\sin x=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1},\qquad\cos x=\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n)!}x^{2n}\\
&\log(1+x)=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}x^n\ (-1<x\leq 1)\\
&\mathrm{Tan}^{-1}x=\sum_{n=0}^{\infty}\frac{(-1)^n}{2n+1}x^{2n+1}\ (|x|\leq 1)\\
&\sqrt{1+x}=1+\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(2n-3)!!}{(2n)!!}x^n\ (|x|<1,\ (-1)!!=1)
\end{aligned}
\]

例題 問題 6.2 の 1

収束半径 \(r\) を求めよ．

\[
\begin{aligned}
&\text{(1)}\ \sum_{n=0}^{\infty}nx^n\qquad\text{(2)}\ \sum_{n=0}^{\infty}n!\,x^n\qquad\text{(3)}\ \sum_{n=0}^{\infty}\frac{x^{2n}}{2^n}\\
&\text{(4)}\ \sum_{n=1}^{\infty}\frac{n^n}{n!}x^n\qquad\text{(5)}\ \sum_{n=0}^{\infty}(\sqrt{n+1}-\sqrt{n})x^n\\
&\text{(6)}\ \sum_{n=0}^{\infty}a^{n^2}x^n\qquad\text{(7)}\ \sum_{n=1}^{\infty}\frac{(2n-1)!!}{(2n)!!}x^n\\
&\text{(8)}\ \sum_{n=1}^{\infty}\frac{(2n-1)!!}{n^n}x^n
\end{aligned}
\]

### 解答

各整級数の係数を \(a_n\) とおく．

(1)

\[
\left|\frac{a_{n+1}}{a_n}\right|=\frac{n+1}{n}\to 1\quad\text{よって } r=1
\]

(2)

\[
\left|\frac{a_{n+1}}{a_n}\right|=\frac{(n+1)!}{n!}=n+1\to\infty\quad\text{よって } r=0
\]

(3)　\(a_n=\dfrac{1}{2^n}\)，\(t=x^2\) とおくと，級数は \(\sum a_nt^n\) となる．

\[
\sqrt[n]{|a_n|}=\frac{1}{2}\quad\text{より } t\text{ の収束半径は } 2
\]

\(|x^2|<2\) より \(r=\sqrt{2}\)．

(4)

\[
\left|\frac{a_{n+1}}{a_n}\right|=\frac{(n+1)^n}{n^n}=\left(1+\frac{1}{n}\right)^n\to e\quad\text{よって } r=e^{-1}
\]

(5)　分母と分子をそれぞれ有理化する．

\[
\left|\frac{a_{n+1}}{a_n}\right|=\frac{\sqrt{n+2}-\sqrt{n+1}}{\sqrt{n+1}-\sqrt{n}}=\frac{\sqrt{n+1}+\sqrt{n}}{\sqrt{n+2}+\sqrt{n+1}}\to 1\quad\text{よって } r=1
\]

(6)　\(a=0\) のときは \(r=\infty\)．\(a\neq 0\) のとき

\[
\left|\frac{a_{n+1}}{a_n}\right|=|a|^{2n+1}\to\begin{cases}\infty&(|a|>1)\\1&(|a|=1)\\0&(0<|a|<1)\end{cases}
\]

よって，\(|a|>1\) のとき \(r=0\)，\(|a|=1\) のとき \(r=1\)，\(|a|<1\) のとき \(r=\infty\)．

(7)

\[
\left|\frac{a_{n+1}}{a_n}\right|=\frac{2n+1}{2n+2}\to 1\quad\text{よって } r=1
\]

(8)

\[
\left|\frac{a_{n+1}}{a_n}\right|=\frac{2n+1}{n+1}\left\{\left(1+\frac{1}{n}\right)^n\right\}^{-1}\to\frac{2}{e}\quad\text{よって } r=\frac{e}{2}
\]

例題 問題 6.2 の 2

マクローリン展開を求めよ．

\[
\begin{aligned}
&\text{(1)}\ \sqrt{1+x^2}\qquad\text{(2)}\ \frac{1}{\sqrt{1+x^2}}\qquad\text{(3)}\ \log(x+\sqrt{1+x^2})\\
&\text{(4)}\ \frac{1}{x^2+2x-3}\qquad\text{(5)}\ x\log(1+2x)\qquad\text{(6)}\ \frac{1}{(1+x)^2}\\
&\text{(7)}\ \sin\left(x+\frac{\pi}{4}\right)\qquad\text{(8)}\ \mathrm{Cos}^{-1}x\qquad\text{(9)}\ (1+x)^{3/2}
\end{aligned}
\]

### 解答

(1)　\(\sqrt{1+t}\) の展開に \(t=x^2\) を代入する．

\[
\sqrt{1+x^2}=1+\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(2n-3)!!}{(2n)!!}x^{2n}
\]

(2)　(1) の両辺を微分すると（右辺は項別微分）

\[
\frac{x}{\sqrt{1+x^2}}=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(2n-3)!!}{(2n-2)!!}x^{2n-1}
\]

両辺を \(x\) で割り，番号を 1 つずらして

\[
\frac{1}{\sqrt{1+x^2}}=\sum_{n=0}^{\infty}\frac{(-1)^n(2n-1)!!}{(2n)!!}x^{2n}
\]

(3)　微分すると (2) の関数になる．

\[
\bigl(\log(x+\sqrt{1+x^2})\bigr)'=\frac{1}{\sqrt{1+x^2}}
\]

\(x=0\) で値が 0 なので，(2) を項別積分して

\[
\log(x+\sqrt{1+x^2})=\sum_{n=0}^{\infty}\frac{(-1)^n(2n-1)!!}{(2n)!!\,(2n+1)}x^{2n+1}
\]

(4)　部分分数に分け，等比級数の形にする．

\[
\begin{aligned}
\frac{1}{x^2+2x-3}&=\frac{1}{4}\left(\frac{1}{x-1}-\frac{1}{x+3}\right)\\
&=-\frac{1}{4}\left\{\frac{1}{1-x}+\frac{1}{3}\cdot\frac{1}{1-\left(-\frac{x}{3}\right)}\right\}
\end{aligned}
\]

よって

\[
\frac{1}{x^2+2x-3}=-\frac{1}{4}\sum_{n=0}^{\infty}\left\{1+\frac{(-1)^n}{3^{n+1}}\right\}x^n
\]

(5)　まず \(\log(1+2x)\) を微分して展開する．

\[
\bigl(\log(1+2x)\bigr)'=\frac{2}{1+2x}=\sum_{n=0}^{\infty}(-1)^n2^{n+1}x^n
\]

項別積分して

\[
\log(1+2x)=\sum_{n=0}^{\infty}\frac{(-1)^n2^{n+1}}{n+1}x^{n+1}
\]

\(x\) を掛け，番号を 2 つずらして

\[
x\log(1+2x)=\sum_{n=2}^{\infty}\frac{(-1)^n2^{n-1}}{n-1}x^n
\]

(6)　等比級数の公式より

\[
\frac{1}{1+x}=\sum_{n=0}^{\infty}(-x)^n
\]

両辺を微分して

\[
\frac{-1}{(1+x)^2}=\sum_{n=1}^{\infty}(-1)^nnx^{n-1}
\]

両辺に \(-1\) を掛け，番号を 1 つずらして

\[
\frac{1}{(1+x)^2}=\sum_{n=0}^{\infty}(-1)^n(n+1)x^n
\]

(7)　加法定理より

\[
\begin{aligned}
\sin\left(x+\frac{\pi}{4}\right)&=\frac{1}{\sqrt{2}}(\sin x+\cos x)\\
&=\frac{1}{\sqrt{2}}\left(\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n+1)!}x^{2n+1}+\sum_{n=0}^{\infty}\frac{(-1)^n}{(2n)!}x^{2n}\right)
\end{aligned}
\]

(8)　(2) の \(x^2\) を \(-x^2\) に置きかえると，符号 \((-1)^n\) が打ち消し合って

\[
\frac{1}{\sqrt{1-x^2}}=\sum_{n=0}^{\infty}\frac{(2n-1)!!}{(2n)!!}x^{2n}
\]

\[
(\mathrm{Cos}^{-1}x)'=-\frac{1}{\sqrt{1-x^2}},\qquad\mathrm{Cos}^{-1}0=\frac{\pi}{2}
\]

なので，項別積分して

\[
\mathrm{Cos}^{-1}x=\frac{\pi}{2}-x-\sum_{n=1}^{\infty}\frac{(2n-1)!!}{(2n)!!}\cdot\frac{x^{2n+1}}{2n+1}
\]

(9)　微分すると \(\sqrt{1+x}\) の展開が使える．

\[
\bigl((1+x)^{3/2}\bigr)'=\frac{3}{2}\sqrt{1+x}=\frac{3}{2}+\frac{3}{2}\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(2n-3)!!}{(2n)!!}x^n
\]

\(x=0\) で値が 1 なので，項別積分して

\[
(1+x)^{3/2}=1+\frac{3}{2}x+\frac{3}{2}\sum_{n=1}^{\infty}\frac{(-1)^{n-1}(2n-3)!!}{(2n)!!\,(n+1)}x^{n+1}
\]

番号を 1 つずらし，\((2n-2)!!\cdot n=\dfrac{(2n)!!}{2}\) を使って整理すると

\[
(1+x)^{3/2}=1+\frac{3}{2}x+\sum_{n=2}^{\infty}\frac{3(-1)^n(2n-5)!!}{(2n)!!}x^n
\]

例題 問題 6.2 の 3

\(f^{(n)}(0)\) を求めよ．

\[
\begin{aligned}
&\text{(1)}\ x^2\log(1+x)\qquad\text{(2)}\ (1+x)e^{x^2}\\
&\text{(3)}\ \mathrm{Tan}^{-1}(2x)\qquad\text{(4)}\ \frac{x^2}{x^2-x-2}
\end{aligned}
\]

### 解答

\(f(x)=\displaystyle\sum_{n=0}^{\infty}a_nx^n\) のとき \(f^{(n)}(0)=n!\,a_n\) であることを用いる．

(1)　\(\log(1+x)\) の展開に \(x^2\) を掛け，番号を 2 つずらす．

\[
x^2\log(1+x)=\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}x^{n+2}=\sum_{n=3}^{\infty}\frac{(-1)^{n-1}}{n-2}x^n
\]

よって

\[
f^{(n)}(0)=0\ (n=0,1,2),\qquad f^{(n)}(0)=\frac{(-1)^{n-1}n!}{n-2}\ (n\geq 3)
\]

(2)　\(e^x\) の展開の \(x\) を \(x^2\) に置きかえる．

\[
(1+x)e^{x^2}=\sum_{k=0}^{\infty}\frac{x^{2k}+x^{2k+1}}{k!}
\]

\(x^{2k}\) と \(x^{2k+1}\) の係数はどちらも \(\dfrac{1}{k!}\) なので

\[
f^{(2k)}(0)=\frac{(2k)!}{k!},\qquad f^{(2k+1)}(0)=\frac{(2k+1)!}{k!}
\]

(3)　\(\mathrm{Tan}^{-1}x\) の展開の \(x\) を \(2x\) に置きかえる．

\[
\mathrm{Tan}^{-1}(2x)=\sum_{k=0}^{\infty}\frac{(-1)^k2^{2k+1}}{2k+1}x^{2k+1}
\]

偶数次の項はないので

\[
f^{(2k)}(0)=0,\qquad f^{(2k+1)}(0)=(-1)^k2^{2k+1}(2k)!
\]

(4)　分子の次数を下げてから部分分数に分ける．

\[
\begin{aligned}
\frac{x^2}{x^2-x-2}&=1+\frac{x+2}{x^2-x-2}=1-\frac{1}{3}\left(\frac{4}{2-x}+\frac{1}{1+x}\right)\\
&=1-\frac{1}{3}\left(\frac{2}{1-\frac{x}{2}}+\frac{1}{1-(-x)}\right)\\
&=1-\frac{1}{3}\sum_{n=0}^{\infty}\left\{\frac{1}{2^{n-1}}+(-1)^n\right\}x^n
\end{aligned}
\]

\(n=0\) の項は \(1-\dfrac{1}{3}(2+1)=0\) となるので

\[
f^{(0)}(0)=0,\qquad f^{(n)}(0)=-\frac{n!}{3}\left\{\frac{1}{2^{n-1}}+(-1)^n\right\}\ (n\geq 1)
\]
