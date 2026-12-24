解析学1 第9回 同次形の DE と1階線形 DE
解析学1　第9回　9.1〜9.2　（ノートの日付 12/11）

# 同次形の DE と1階線形 DE

## 復習

### \(\dfrac{d^n y}{dx^n} = f(x)\) のタイプ

\(n\) 回積分すればよい。任意定数は \(n\) 個現れる。

### \(\dfrac{dy}{dx} = 3x^2 y\)（変数分離形）

\(f(x) = 3x^2\)、\(g(y) = y\) として \(\dfrac{dy}{dx} = f(x)\,g(y)\) の形です。

\[ \frac{1}{y}\,\frac{dy}{dx} = 3x^2 \]

\(x\) で積分して

\[ \int \frac{1}{y}\,\frac{dy}{dx}\,dx = \int 3x^2\,dx \]

\[ \begin{aligned} &\implies \log|y| = x^3 + \tilde{C} \quad (\tilde{C} \in \mathbb{R}) \\ &\implies |y| = e^{\tilde{C}} \cdot e^{x^3} \\ &\implies y = \pm e^{\tilde{C}} \cdot e^{x^3} = C e^{x^3} \quad (C = \pm e^{\tilde{C}}) \end{aligned} \]

## 9.1　同次形の DE

DE = Differential Equation = 微分方程式

定義 9.1（同次形）

\(y(x)\) に関する1階の DE

\[ \frac{dy}{dx} = f\!\left(\frac{y}{x}\right) \quad \cdots (3) \]

を同次形の DE という。

例

\[ y' = -\frac{x}{y} \]

を考える。\(f(t) = -\dfrac{1}{t}\) とおくと、

\[ y' = -\frac{x}{y} = f\!\left(\frac{y}{x}\right) \]

なので、これは同次形である。

手順　(3) の解き方

\(y(x) = x\,z(x)\) とおいて、未知関数を \(y(x)\) から \(z(x)\) に変換する。実際に、

\[ (3)\ \text{の左辺} = \frac{dy}{dx} = \frac{d}{dx}(xz) = z + x\,\frac{dz}{dx} \]

(3) の右辺 \(= f(z)\) なので、

\[ \begin{aligned} &\iff z + x\,\frac{dz}{dx} = f(z) \\ &\iff \frac{dz}{dx} = \frac{1}{x}\,\bigl(f(z) - z\bigr) \quad \cdots (3)' \end{aligned} \]

となる。よって (3)′ を変数分離形の方法で解いて \(z(x)\) を求めて、\(y(x)\) に戻せばよい（\(y(x) = x\,z(x)\)）。

例題

\[ y' = -\frac{x}{y} \quad \cdots (1) \]

を解け。

### 解答

ステップ1　\(y(x) = x\,z(x)\) とおく

\[ (1)\ \text{の左辺} = \frac{d}{dx}(xz) = z + x\,\frac{dz}{dx}, \qquad (1)\ \text{の右辺} = -\frac{1}{z} \]

となる。よって

\[ \begin{aligned} (1) &\iff z + x\,\frac{dz}{dx} = -\frac{1}{z} \\ &\iff \frac{dz}{dx} = -\frac{1}{x}\left(z + \frac{1}{z}\right) \quad \cdots (1)' \end{aligned} \]

なので、これを変数分離形の方法で解く。

ステップ2　変数を分ける

\[ (1)' \iff \frac{2z}{z^2+1}\,\frac{dz}{dx} = -\frac{2}{x} \]

ステップ3　両辺を \(x\) で積分する

\[ \int \frac{2z}{z^2+1}\,\frac{dz}{dx}\,dx = -\int \frac{2}{x}\,dx \]

\[ \begin{aligned} &\iff \log(z^2+1) = -2\log|x| + C_1 \quad (C_1 \in \mathbb{R}) \\ &\iff \log(z^2+1) + \log x^2 = C_1 \\ &\iff \log\bigl\{(z^2+1)\,x^2\bigr\} = C_1 \\ &\iff (z^2+1)\,x^2 = e^{C_1} \end{aligned} \]

ステップ4　\(y(x)\) に戻す

\(z(x) = \dfrac{y(x)}{x}\) を代入して、\(C = e^{C_1}\) とおくと

答え

\[ y^2 + x^2 = C \quad (C\ \text{は定数}) \]

となる。これが解となる。\(y = \pm\sqrt{C - x^2}\) でもよい。

注意

\(C\) が \(\mathbb{R}\) 全体を動くわけではないので、「\(C\) は任意定数」ではなく「\(C\) は定数」と書いた。（この授業のルール）

例題　問1（教科書 p.163）

\[ y' = -\frac{x+2y}{y} \quad \cdots (1) \]

を解け。

### 解答

ステップ1　同次形であることを確かめる

右辺の分母と分子を \(x\) で割ると

\[ -\frac{x+2y}{y} = -\frac{1 + 2\,\dfrac{y}{x}}{\dfrac{y}{x}} = f\!\left(\frac{y}{x}\right) \qquad \left(f(t) = -\frac{1+2t}{t}\right) \]

ステップ2　\(y(x) = x\,z(x)\) とおく

\[ \begin{aligned} (1) &\implies z + x\,\frac{dz}{dx} = -\frac{1+2z}{z} \\ &\implies \frac{dz}{dx} = -\frac{1}{x}\left(\frac{1+2z}{z} + z\right) \\ &\implies \frac{dz}{dx} = -\frac{1}{x}\cdot\frac{(1+z)^2}{z} \end{aligned} \]

となる。よって

\[ \frac{z}{(1+z)^2}\,\frac{dz}{dx} = -\frac{1}{x} \]

となる。

ステップ3　両辺を \(x\) で積分する

\[ \int \frac{z}{(1+z)^2}\,\frac{dz}{dx}\,dx = -\int \frac{1}{x}\,dx \quad \cdots (5) \]

となる。左辺は分子を \(z = (1+z) - 1\) と見て分ける。

\[ \begin{aligned} \int \frac{z}{(1+z)^2}\,dz &= \int \frac{1}{1+z}\,dz - \int \frac{1}{(1+z)^2}\,dz \\ &= \log|1+z| + \frac{1}{1+z} + C_1 \end{aligned} \]

なので (5) に代入して

\[ \log|1+z| + \frac{1}{1+z} + C_1 = -\log|x| + C_2 \]

ステップ4　\(z = \dfrac{y}{x}\) を代入する

\[ \log\left|1 + \frac{y}{x}\right| = \log|x+y| - \log|x|, \qquad \frac{1}{1+z} = \frac{x}{x+y} \]

なので、\(C = C_2 - C_1\) とおくと

\[ \log|x+y| - \log|x| + \frac{x}{x+y} = -\log|x| + C \]

答え

\[ \log|x+y| + \frac{x}{x+y} = C \quad (C\ \text{は定数}) \]

## 9.2　1階線形 DE

定義 9.2（\(n\) 階線形微分方程式）

\(y(x)\) に関する次の \(n\) 階の DE を \(n\) 階線形微分方程式という。

\[ y^{(n)} + p_{n-1}(x)\,y^{(n-1)} + \cdots + p_1(x)\,y' + p_0(x)\,y = q(x) \]

ここで \(p_{n-1}(x),\ \ldots,\ p_1(x),\ p_0(x),\ q(x)\) は与えられた関数である。さらに \(q(x) = 0\) のときを斉次（せいじ）といい、\(q(x) \neq 0\) のときを非斉次という。

例

(1) \(y' + (\sin x)\,y = \cos x\) は非斉次な1階線形 DE である。

(2) \(y' + (\sin x)\,y = 0\) は斉次な1階線形 DE である。

(3) \(y'' + 5y' + 6y = \cos x\) は非斉次な定数係数2階線形 DE である。（\(p_{n-1}(x),\ \ldots,\ p_1(x),\ p_0(x)\) が定数）

例題

\[ \frac{dy}{dx} + 2x\,y = e^{-x^2}\cos x \quad \cdots (3) \]

の一般解を求めよ。

### 解答

ステップ1　\(A(x)\) を決める

\(A(x) = x^2\) とおくと、\(A'(x) = 2x\) となる。

\[ (3) \iff \frac{dy}{dx} + A'(x)\,y = e^{-x^2}\cos x \]

ステップ2　両辺に \(e^{A(x)}\) を掛ける

\[ e^{A(x)}\left(\frac{dy}{dx} + A'(x)\,y\right) = e^{A(x)}\,e^{-x^2}\cos x \quad \cdots (3)' \]

となる。ここで

\[ \frac{d}{dx}\bigl(e^{A(x)}\,y\bigr) = A'(x)\,e^{A(x)}\,y + e^{A(x)}\,y' = e^{A(x)}\bigl(y' + A'(x)\,y\bigr) \]

よって

\[ (3)' \iff \frac{d}{dx}\bigl(e^{A(x)}\,y\bigr) = e^{A(x)}\,e^{-x^2}\cos x \]

となる。

ステップ3　両辺を \(x\) で積分する

\[ e^{A(x)}\,y = \int e^{A(x)}\,e^{-x^2}\cos x\,dx \]

\(e^{A(x)}\,e^{-x^2} = e^{x^2}\,e^{-x^2} = 1\) なので

\[ \begin{aligned} &\iff e^{A(x)}\,y = \sin x + C \quad (C \in \mathbb{R}) \\ &\iff y = e^{-A(x)}(\sin x + C) \end{aligned} \]

答え

\[ y(x) = e^{-x^2}(\sin x + C) \quad (C \in \mathbb{R}) \]

例題　問2

\[ \frac{dy}{dx} - (\cos x)\,y = \cos x \quad \cdots (1) \]

(1) 一般解は？

(2) \(y(0) = 0\) を満たす解は？

### 解答

ステップ1　(1) \(A(x) = -\sin x\) とおくと \(A'(x) = -\cos x\) なので

\[ (1) \iff \frac{dy}{dx} + A'(x)\,y = \cos x \]

ステップ2　両辺に \(e^{A(x)}\) を掛けて

\[ e^{A(x)}\left(\frac{dy}{dx} + A'(x)\,y\right) = e^{A(x)}\cos x \iff \frac{d}{dx}\bigl(e^{A(x)}\,y\bigr) = e^{A(x)}\cos x \]

ステップ3　両辺を \(x\) で積分して

\[ e^{A(x)}\,y = \int e^{A(x)}\cos x\,dx = \int e^{-\sin x}\cos x\,dx \]

\(\bigl(-e^{-\sin x}\bigr)' = e^{-\sin x}\cos x\) なので

\[ e^{A(x)}\,y = -e^{-\sin x} + C \quad (C \in \mathbb{R}) \]

ステップ4　両辺に \(e^{-A(x)}\) を掛けて

\[ \begin{aligned} y &= e^{-A(x)}\bigl(-e^{-\sin x} + C\bigr) \\ &= e^{\sin x}\bigl(-e^{-\sin x} + C\bigr) \\ &= -1 + C e^{\sin x} \end{aligned} \]

よって一般解は

答え

\[ y(x) = -1 + C e^{\sin x} \quad (C \in \mathbb{R}) \]

ステップ5　(2) \(y(0) = -1 + C = 0 \iff C = 1\)

答え

\[ y(x) = -1 + e^{\sin x} \]

### 斉次な \(n\) 階線形 DE

\[ y^{(n)} + p_{n-1}(x)\,y^{(n-1)} + \cdots + p_1(x)\,y' + p_0(x)\,y = 0 \quad \cdots (\ast) \]

を考える（斉次な \(n\) 階線形 DE）。

定理（線形性）

\(y_1(x)\) と \(y_2(x)\) を \((\ast)\) の解とする。このとき \(C_1\,y_1(x) + C_2\,y_2(x)\) も \((\ast)\) の解となる。ただし \(C_1\) と \(C_2\) は定数。

### 証明

授業では「各自考えよ」とされた部分です（以下はノートにない補足）。

\(y(x) = C_1\,y_1(x) + C_2\,y_2(x)\) とおくと、\(k = 0, 1, \ldots, n\) に対して

\[ y^{(k)}(x) = C_1\,y_1^{(k)}(x) + C_2\,y_2^{(k)}(x) \quad \cdots ① \]

\(p_n(x) = 1\) とおいて、① を \((\ast)\) の左辺に代入すると

\[ \sum_{k=0}^{n} p_k(x)\,y^{(k)}(x) = C_1 \sum_{k=0}^{n} p_k(x)\,y_1^{(k)}(x) + C_2 \sum_{k=0}^{n} p_k(x)\,y_2^{(k)}(x) \]

\(y_1(x)\)、\(y_2(x)\) は \((\ast)\) の解なので、右辺は \(C_1 \cdot 0 + C_2 \cdot 0 = 0\) となる。よって \(y(x)\) も \((\ast)\) の解である。

課題：レポート　教科書 p.163　3 (2)(3)、4 (2)(3)
