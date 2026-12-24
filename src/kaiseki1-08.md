解析学1 第8回 微分方程式（人口モデル・n回積分・変数分離形）
解析学1　第8章　8.1〜8.3　（第8回　授業プリント p.1〜4）

# 微分方程式の入門

## 8.1 微分方程式を作る：人口予測の数学モデル

\(N(t)\) を時刻 \(t\)（time の \(t\)）における地球上の総人口とする．短い時間を \(\Delta t\) としたとき，

\[
\underbrace{N(t+\Delta t)-N(t)}_{\text{時刻 } t+\Delta t \text{ と時刻 } t \text{ の間の人口の変化}}=\underbrace{(\text{生まれた人の数})}_{B\text{ とする}}-\underbrace{(\text{亡くなった人の数})}_{D\text{ とする}}\quad\cdots(\text{ア})
\]

\(B\) と \(D\) は，\(N(t)\) と \(\Delta t\) に比例すると考えて，

\[
B=\alpha N(t)\Delta t\ (\alpha>0),\quad D=\beta N(t)\Delta t\ (\beta>0)
\]

とする．これらを（ア）に代入すると，

\[
N(t+\Delta t)-N(t)=\alpha N(t)\Delta t-\beta N(t)\Delta t
\]

よって，

\[
\frac{N(t+\Delta t)-N(t)}{\Delta t}=\gamma N(t)\quad(\gamma\overset{\text{def}}{=}\alpha-\beta)
\]

\(\Delta t\to 0\) とすれば，

\[
\frac{d}{dt}N(t)=\gamma N(t)\quad\cdots(\text{イ})
\]

となる．（イ）を満たす \(N(t)\) を見つければ時刻 \(t\) での人口 \(N(t)\) が分かる．

定義

(1) \(N(t)\) のような関数（知りたい関数）を **未知関数** という．

(2)（イ）のような未知関数の微分を含む方程式を **微分方程式** という．


\(\gamma=1\) として

\[
\frac{d}{dt}N(t)=N(t)\quad\cdots(\text{ウ})
\]

を考える．

例題 問1

（ウ）を満たす \(N(t)\) を求めよ．このことを，**微分方程式を解く** といい，求めた関数のことを **微分方程式の解** という．

### 解答

\(N(t)=Ce^t\)．ただし，\(C\) はどんな数でもよい．このことを，\(C\) は **任意定数** であるという．\(C\in\mathbb{R}\) と表すこともある．

定義

(1) \(N(t)=Ce^t\) のように，任意定数を含んだ解を **一般解** という．

(2) \(N(t)=2e^t\) のように，任意定数に適当な値を代入したものを **特殊解** という．

例題 問2

（ウ）かつ \(N(2026)=83\)（億人）を満たす解を求めよ．

### 解答

ステップ1　\(N(t)=Ce^t\)（\(C\in\mathbb{R}\)）は（ウ）を満たす．\(N(2026)=83\) より

\[
Ce^{2026}=83\iff C=83e^{-2026}
\]

ステップ2　よって，\(N(t)=83e^{t-2026}\) が \(\dfrac{d}{dt}N(t)=N(t)\) かつ \(N(2026)=83\) の解となる．

答え

\[
N(t)=83e^{t-2026}
\]

注意

(1) \(N(2026)=83\) のような条件を **初期条件** という．

(2) 上記の解（数学モデル）が現実と合うかどうかは別の考察が必要．

## 8.2 簡単に解ける DE

DE は Differential Equations（微分方程式）の頭文字．

例

(1) \(y''y-y'''y'+x=1\) は最高次が \(y'''\) なので 3 階の DE．

(2) \(2yy''''-(y''')^2=-4x\) は最高次が \(y''''\) なので 4 階の DE．

例題

3 階の DE：

\[
\frac{d^3y}{dx^3}=\sin x
\]

の一般解は？

### 解答

ステップ1　両辺を不定積分して，

\[
\frac{d^2y}{dx^2}=-\cos x+\widetilde{C}_1\quad(\widetilde{C}_1\in\mathbb{R})
\]

ステップ2　もう一度不定積分して，

\[
y'=-\sin x+\widetilde{C}_1x+C_2\quad(C_2\in\mathbb{R})
\]

ステップ3　さらに，

\[
y=\cos x+\frac{\widetilde{C}_1}{2}x^2+C_2x+C_3\quad(C_3\in\mathbb{R})
\]

となる．

ステップ4　\(C_1=\widetilde{C}_1/2\) として（\(\widetilde{C}_1\in\mathbb{R}\) のとき，\(\widetilde{C}_1/2\) も \(\mathbb{R}\) 全体を動く），一般解は，

答え

\[
y=\cos x+C_1x^2+C_2x+C_3\quad(C_1,C_2,C_3\in\mathbb{R})
\]

注意

いまの例より，

\[
\frac{d^ny}{dx^n}=f(x)
\]

の形の DE は \(n\) 回不定積分すると一般解が求まる．任意定数は \(n\) 個現れる．

## 8.3 変数分離形の DE

\(y(x)\) に関する 1 階の DE：

\[
\frac{dy}{dx}=f(x)g(y)\quad\cdots(\ast)
\]

を考える．このタイプを **変数分離形** という．

手順 変数分離形の解き方

\((\ast)\) を解くには，形式的には（\(g(y)=0\) の扱い等，厳密性には目をつぶって），

\[
\frac{1}{g(y)}\frac{dy}{dx}=f(x)
\]

として，両辺を \(x\) で積分すれば良い．

例題

\[
\frac{dy}{dx}=3x^2y
\]

の一般解は？

### 解答

ステップ1　形式的に \(y(x)\) を求める．

\[
\frac{dy}{dx}=3x^2y\implies\frac{1}{y}\frac{dy}{dx}=3x^2
\]

（「形式的に」なので \(y\neq 0\) と考える）

\[
\begin{aligned}
&\implies\int\frac{1}{y}\frac{dy}{dx}\,dx=\int 3x^2\,dx\\
&\implies\log|y|=x^3+C_1\quad(C_1\in\mathbb{R})\\
&\implies|y|=e^{x^3+C_1}=e^{C_1}e^{x^3}\\
&\implies y=e^{C_1}e^{x^3}\ \text{または}\ -e^{C_1}e^{x^3}
\end{aligned}
\]

（これを \(y=\pm e^{C_1}e^{x^3}\) とも書く）となる．ここで，

\[
C_2=e^{C_1}\ \text{または}\ -e^{C_1}\quad(\text{これを } C_2=\pm e^{C_1} \text{ とも書く})
\]

とすれば，

\[
y(x)=C_2e^{x^3}\quad(C_2\in\mathbb{R}\setminus\{0\})
\]

となる．

ステップ2　\(y\equiv 0\) は \((\ast)\) の解なので，ステップ1 と合わせて \(y(x)=Ce^{x^3}\ (C\in\mathbb{R})\) が一般解となる．

答え

\[
y(x)=Ce^{x^3}\quad(C\in\mathbb{R})
\]

注意

実際には，\(C_1\) や \(C_2\) の条件にあまりこだわらずに，\(y(x)=Ce^{x^3}\ (C\in\mathbb{R})\) が一般解になりそうだと予測できた時点で代入して確認すればよい．

\[
\frac{dy}{dx}=Ce^{x^3}\cdot 3x^2=3x^2y
\]

となり，一般解であることを確認できる．

例題 問3

\[
y'=(\cos x)y
\]

(1) 一般解は？

(2) \(y(0)=e^{-1/2}\) を満たす解は？

課題：今日の問3（レポート）．

### 解答

ステップ1　(1) \(y\neq 0\) のとき，両辺を \(y\) で割ると

\[
\frac{1}{y}\frac{dy}{dx}=\cos x\quad\cdots①
\]

ステップ2　①の両辺を \(x\) で積分すると

\[
\log|y|=\sin x+C_1\quad(C_1\in\mathbb{R})\quad\cdots②
\]

ステップ3　②より

\[
|y|=e^{C_1}e^{\sin x}\implies y=\pm e^{C_1}e^{\sin x}\quad\cdots③
\]

\(C_2=\pm e^{C_1}\) とおくと，

\[
y=C_2e^{\sin x}\quad(C_2\in\mathbb{R}\setminus\{0\})
\]

となる．

ステップ4　\(y\equiv 0\) も \(y'=(\cos x)y\) を満たすので，③と合わせて

\[
y(x)=Ce^{\sin x}\quad(C\in\mathbb{R})\quad\cdots④
\]

確認：\(y'(x)=Ce^{\sin x}\cdot\cos x=(\cos x)y(x)\) となり，解になっている．

ステップ5　(2) ④に \(x=0\) を代入すると

\[
y(0)=Ce^{\sin 0}=Ce^0=C\quad\cdots⑤
\]

\(y(0)=e^{-1/2}\) と⑤より \(C=e^{-1/2}\)．

答え

\[
\text{(1)}\ y(x)=Ce^{\sin x}\ (C\in\mathbb{R}),\qquad\text{(2)}\ y(x)=e^{\sin x-1/2}
\]

注意 つまずきやすい点

\(\cos x\) を積分すると \(\sin x\) である（\(-\sin x\) ではない）．また，(2) では \(\sin 0=0\) なので \(e^0=1\) となり，\(C\) がそのまま \(y(0)\) の値になる．
