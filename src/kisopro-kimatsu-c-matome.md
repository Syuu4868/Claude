期末対策まとめ　C言語（第11〜15回）
基礎プログラミングおよび演習　期末試験対策（教科書 基本編・完全編 #11〜#15 の ex の節）

# 期末対策まとめ　C言語（第11〜15回）

期末試験は、全問が「選択肢の行を並べ替えてプログラムを作る」形式です。正解のどれかに一致すれば2点、そこから1か所の挿入・削除・変更・隣どうしの入れ替えで作れる答えなら部分点1点です。難しさには幅があり、易しい問題から先に解くことが勧められています。試験中はテキストの PDF を見られ、問題の順番は人ごとにランダムです（出典：FP26 Students' GUIDE「期末試験について」）。

このページは、教科書で ex（試験範囲の必須内容）が付いた節を回ごとにまとめたものです。各回の「例」は模擬試験の問題の完成コードと、それを実際に動かしたときの表示です（gcc 13 でコンパイルして確かめた）。

## 試験直前に見る一覧

### プログラムの形

```c
#include <stdio.h>

int triarea(…) {     ← 本題の関数（main より前に書くか、プロトタイプ宣言を置く）
    …
}

int main(void) {
    変数の宣言;
    入力（scanf など）;
    関数を呼ぶ;
    printf で出力;
    return 0;
}
```

コンパイルは `gcc ファイル名.c`、実行は `./a.out`。数学関数（sqrt など）を使うときは `#include <math.h>` を書き、`gcc ファイル名.c -lm` とする。文字列の関数は `<string.h>`、`atoi` などは `<stdlib.h>`、`bool` は `<stdbool.h>`。

### printf と scanf の書式

| 書式 | 意味 |
|---|---|
| `%d` | int（整数） |
| `%f` | printf で double を表示（小数点以下6桁） |
| `%lf` | scanf で double を読む（scanf の %f は float 用なので double には使わない） |
| `%g` | 実数を短い形で表示（7.5 や 3.5 など） |
| `%c` | 1文字（char） |
| `%s` | 文字列（char の配列の先頭アドレスを渡す） |
| `%3d` | 3文字幅で右にそろえて表示 |
| `%.3f` | 小数点以下3桁で表示 |
| `\n` | 改行 |

scanf には変数のアドレスを渡す（`scanf("%d", &x);`）。配列の要素は `&a[i]` または `a+i`。

### Ruby と C の対比

- 変数：Ruby は宣言なしで `x = 1` ／ C は型を宣言して `int x = 1;`（使う前に宣言が必要）
- 文の終わり：Ruby は改行 ／ C は `;`。かたまりは Ruby が `end`、C が `{` … `}`
- 関数：Ruby `def f(x)` … `end` ／ C `int f(int x) {` … `}`（返り値と引数に型を書く、返り値がなければ `void`）
- 枝分かれ：Ruby `if 条件` … `elsif` … `else` … `end` ／ C `if(条件) {` … `} else if(条件) {` … `} else {` … `}`
- 繰り返し：Ruby `while 条件 do` … `end` ／ C `while(条件) {` … `}`
- 回数の決まった繰り返し：Ruby `1.step(n) do |i|` … `end` ／ C `for(i = 1; i <= n; ++i) {` … `}`
- 割り算：どちらも整数どうしは切り捨て。C で実数にするときは `2.0` で割るか `(double)s / n`
- べき乗：Ruby `x**2` ／ C は `x * x`（`^` はべき乗ではない）、平方根はどちらも sqrt（Ruby `Math.sqrt`）
- 配列：Ruby `Array.new(100, 0)`、長さは `a.length` ／ C `int a[100];`、長さは分からないので要素数 n を一緒に渡す
- 文字列：Ruby は文字列オブジェクト ／ C は char の配列で、最後にナル文字 `'\0'` が置かれる
- 文字列の比較：Ruby `a == b` ／ C `strcmp(a, b) == 0`
- レコード：Ruby `Pixel = Struct.new(:r, :g, :b)`、`p.r` ／ C `struct color { unsigned char r, g, b; };`、`c.r`、ポインタなら `p->r`
- 何もない：Ruby `nil` ／ C `NULL`。真偽は Ruby `true`・`false` ／ C は 0 が偽、0 以外が真（`<stdbool.h>` で `bool`・`true`・`false`）
- 1増やす：Ruby `i = i + 1` ／ C は `i = i + 1` のほかに `++i`、`i++`

### 並べ替え問題で間違えやすい所

注意

- 文の終わりの `;` を忘れない。プロトタイプ宣言にも `;` が付く。関数の本体の `{` の後ろには付けない。
- double を scanf で読むときは `%lf`。scanf には `&x` のようにアドレスを渡す。
- `(a + b) / 2` は int どうしなら切り捨て。`(double)(s / n)` は切り捨ててから実数にするだけ。
- `^` はべき乗ではない。2乗は `x * x`。
- 配列の添字は 0 から n-1。`for(i = 0; i <= n; ++i)` だと配列の外を読む。
- ポインタ p の指す先の値は `*p`。`p = q;` はアドレスを付け替えるだけで中身は変わらない。
- 構造体の欄は、構造体そのものなら `c.r`、構造体へのポインタなら `p->r`。
- 文字列の終わりは `'\0'`（ナル文字）。`'0'` は数字の 0 の文字で別物。
- 文字列を `==` で比べるとアドレスの比較になる。`strcmp` を使う。
- 自作のヘッダは `#include "color.h"`、標準のヘッダは `#include <stdio.h>`。

## 第11〜15回

C 言語の回は、まず Ruby と同じことを C で書く方法（第11回）を学び、次に C に特有のポインタ・配列・構造体・文字列（第12〜15回）を学びます。第14回はチームでの開発の総合実習です。

### 第11回　C言語入門・型と宣言（#11）

C 言語はコンパイルしてから実行する言語です。すべての変数に型があり、使う前に宣言します。主な型は int（整数）、double（実数）、char（文字）です。関数は「返り値の型　名前(型 引数, …) { … }」の形で書き、返り値がなければ void とします。プログラムは main 関数から実行されます。

演算子は Ruby とほぼ同じですが、整数どうしの割り算は切り捨てで、`%` が余りです。`++i` は i を1増やします。`(double)s` のように型名をかっこで書くと値の型を変えられます（キャスト）。`条件 ? 値1 : 値2` は、条件が成り立てば値1、そうでなければ値2 になる式です。

繰り返しには while と for があります。`for(初期設定; 条件; 更新) { 本体 }` は「初期設定を1回行い、条件を調べて成り立てば本体と更新を実行する、をくり返す」という意味です。

注意

- 合計を入れる変数は `int i, s = 0;` のように宣言と同時に 0 にしておく。
- `n - 1;` は計算するだけで n は変わらない。`n = n - 1;` と書く。
- 区間2分法では、f(c) < 0 なら解は c より右にあるので a = c、そうでなければ b = c とする（完全編）。

例　最初の C の関数（模擬試験の問題の完成コード）

(A)　底辺 w と高さ h（実数）を受け取り、三角形の面積を double で返す関数 triarea を書け。

```c
double triarea(double w, double h) {
    return w * h / 2.0;
}
```

動かすコード

```c
int main(void) {
    printf("%g\n", triarea(3, 5));
    return 0;
}
```

表示

```
7.5
```

(B)　整数 a, b を受け取り、その平均を double で（切り捨てずに）返す関数 average を書け。

```c
double average(int a, int b) {
    return (a + b) / 2.0;
}
```

動かすコード

```c
int main(void) {
    printf("%g\n", average(3, 4));
    return 0;
}
```

表示

```
3.5
```


例　main で入力して表示する（模擬試験の問題の完成コード）

前提のコード

```c
double triarea(double w, double h) {
    return w * h / 2.0;
}
double average(int a, int b) {
    return (a + b) / 2.0;
}
```

(A)　上の triarea を使い、w、h の順に実数を2つ読み込んで三角形の面積を表示する main を書け。

```c
int main(void) {
    double w, h;
    scanf("%lf", &w);
    scanf("%lf", &h);
    printf("%g\n", triarea(w, h));
    return 0;
}
```

表示

```
（入力）3 5
7.5
```

(B)　上の average を使い、a、b の順に整数を2つ読み込んで平均を表示する main を書け。

```c
int main(void) {
    int a, b;
    scanf("%d", &a);
    scanf("%d", &b);
    printf("%g\n", average(a, b));
    return 0;
}
```

表示

```
（入力）3 4
3.5
```


例　if 文（模擬試験の問題の完成コード）

(A)　整数 a の絶対値を返す関数 iabs1 を書け。

```c
int iabs1(int a) {
    if(a < 0) {
        return -a;
    } else {
        return a;
    }
}
```

動かすコード

```c
int main(void) {
    printf("%d %d %d\n", iabs1(-3), iabs1(5), iabs1(0));
    return 0;
}
```

表示

```
3 5 0
```

(B)　整数 a, b の大きい方を返す関数 max2 を書け。

```c
int max2(int a, int b) {
    if(a > b) {
        return a;
    } else {
        return b;
    }
}
```

動かすコード

```c
int main(void) {
    printf("%d %d %d\n", max2(3, 8), max2(9, 2), max2(4, 4));
    return 0;
}
```

表示

```
8 9 4
```

(C)　整数 a, b, c のうち最大のものを返す関数 max3 を書け。

```c
int max3(int a, int b, int c) {
    if(a > b && a > c) {
        return a;
    } else if(b > c) {
        return b;
    } else {
        return c;
    }
}
```

動かすコード

```c
int main(void) {
    printf("%d %d %d %d %d\n", max3(1, 2, 3), max3(3, 2, 1), max3(2, 3, 1), max3(5, 5, 1), max3(3, 2, 5));
    return 0;
}
```

表示

```
3 3 3 5 5
```

(D)　整数 a が正なら 1、負なら -1、0 なら 0 を返す関数 sign を書け。

```c
int sign(int a) {
    if(a > 0) {
        return 1;
    } else if(a < 0) {
        return -1;
    } else {
        return 0;
    }
}
```

動かすコード

```c
int main(void) {
    printf("%d %d %d\n", sign(5), sign(-2), sign(0));
    return 0;
}
```

表示

```
1 -1 0
```


例　for 文（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、1 から n までの和を返す関数 sum1 を for を使って書け。

```c
int sum1(int n) {
    int i, s = 0;
    for(i = 1; i <= n; ++i) {
        s = s + i;
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", sum1(10), sum1(1));
    return 0;
}
```

表示

```
55 1
```

(B)　0 以上の整数 n を受け取り、n の階乗を返す関数 fact を for を使って書け。

```c
int fact(int n) {
    int i, s = 1;
    for(i = 1; i <= n; ++i) {
        s = s * i;
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", fact(5), fact(0));
    return 0;
}
```

表示

```
120 1
```

(C)　正の整数 n を受け取り、\(1^2+2^2+\cdots+n^2\) を返す関数 sumsq を書け。

```c
int sumsq(int n) {
    int i, s = 0;
    for(i = 1; i <= n; ++i) {
        s = s + i * i;
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", sumsq(3), sumsq(10));
    return 0;
}
```

表示

```
14 385
```

(D)　正の整数 n を受け取り、n 以下の正の奇数の和を返す関数 sumodd を書け。

```c
int sumodd(int n) {
    int i, s = 0;
    for(i = 1; i <= n; i = i + 2) {
        s = s + i;
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", sumodd(9), sumodd(10));
    return 0;
}
```

表示

```
25 25
```

(E)　1 から n までを3文字幅で横に並べて表示し、20個ごとと最後に改行する関数 times1 を書け（教科書の例題）。

```c
void times1(int n) {
    int i;
    for(i = 1; i <= n; ++i) {
        printf("%3d", i);
        if(i % 20 == 0 || i == n) { printf("\n"); }
    }
}
```

動かすコード

```c
int main(void) {
    times1(25);
    return 0;
}
```

表示

```
  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20
 21 22 23 24 25
```


例　while 文と Ruby からの書き換え（模擬試験の問題の完成コード）

(A)　正の整数 x, y を受け取り、「大きい方から小さい方を引く」ことを x と y が等しくなるまで繰り返して最大公約数を返す関数 gcd を書け（教科書 #4 の gcd を while にしたもの）。

```c
int gcd(int x, int y) {
    while(x != y) {
        if(x > y) {
            x = x - y;
        } else {
            y = y - x;
        }
    }
    return x;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", gcd(48, 18), gcd(7, 5));
    return 0;
}
```

表示

```
6 1
```

(B)　正の整数 n を受け取り、n, n-1, …, 1 を1行ずつ表示する関数 countdown を書け（教科書 #2 の countdown の sleep を除いたもの）。

```c
void countdown(int n) {
    while(n > 0) {
        printf("%d\n", n);
        n = n - 1;
    }
}
```

動かすコード

```c
int main(void) {
    countdown(3);
    return 0;
}
```

表示

```
3
2
1
```


例　演算子と型変換（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、各けたの数字の和を返す関数 digitsum を書け（例: 1234 なら 10）。

```c
int digitsum(int n) {
    int s = 0;
    while(n > 0) {
        s = s + n % 10;
        n = n / 10;
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", digitsum(1234), digitsum(7));
    return 0;
}
```

表示

```
10 7
```

(B)　合計 s と個数 n（どちらも int）を受け取り、平均を切り捨てずに double で返す関数 mean2 を書け。

```c
double mean2(int s, int n) {
    return (double)s / n;
}
```

動かすコード

```c
int main(void) {
    printf("%g\n", mean2(7, 2));
    return 0;
}
```

表示

```
3.5
```

(C)　整数 n が偶数なら 1、奇数なら 0 を返す関数 iseven を書け。

```c
int iseven(int n) {
    return n % 2 == 0;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", iseven(4), iseven(7));
    return 0;
}
```

表示

```
1 0
```


例　区間2分法（模擬試験の問題の完成コード）

前提のコード

```c
double f(double x) {
    return x * x - 2.0;
}
```

(A)　関数 f は区間 [a, b] で単調増加、f(a) < 0、f(b) > 0 とする。区間2分法で f(x) = 0 の解を求めて返す関数 bisect を書け（区間の幅が \(10^{-10}\) 以下になったら止める）。

```c
double bisect(double a, double b) {
    double c;
    while(b - a > 1e-10) {
        c = (a + b) / 2.0;
        if(f(c) < 0) {
            a = c;
        } else {
            b = c;
        }
    }
    return (a + b) / 2.0;
}
```

動かすコード

```c
int main(void) {
    printf("%.6f\n", bisect(0.0, 2.0));
    return 0;
}
```

表示

```
1.414214
```


### 第12回　アドレスとポインタ・配列（#12）

変数はメモリ上のどこかに置かれていて、その場所をアドレスと言います。`&x` で変数 x のアドレスが得られ、アドレスを入れる変数をポインタと呼びます（`int *p;`）。`*p` で p が指している場所の中身を読み書きできます。関数に変数のアドレスを渡せば、関数の中から呼び出し側の変数を書き換えられます（教科書の sort2）。

配列は `int a[100];` のように型と要素数を書いて宣言し、`= { 1, 2, 3 }` で初期値を入れられます。配列の名前は先頭の要素のアドレスを表し、`a+i` は「i 個先の要素のアドレス」、`*(a+i)` は `a[i]` と同じです（ポインタ演算）。関数に配列を渡すと先頭のアドレスが渡されるので、要素数を一緒に渡し、関数の中で書き換えると呼び出し側の配列が変わります。

注意

- 入れ替えは `int t = *p; *p = *q; *q = t;` の3行。
- 関数を呼ぶ側は `swap(&x, &y);` とアドレスを渡す。
- 最大値の初期値は `a[0]`。fib[30] まで使う配列の要素数は 31。

例　ポインタを渡す関数（模擬試験の問題の完成コード）

(A)　2つの int 変数のアドレスを受け取り、その中身を入れ替える関数 swap を書け。

```c
void swap(int *p, int *q) {
    int t = *p;
    *p = *q;
    *q = t;
}
```

動かすコード

```c
int main(void) {
    int x = 1, y = 2;
    swap(&x, &y);
    printf("%d %d\n", x, y);
    return 0;
}
```

表示

```
2 1
```

(B)　整数 a, b と、結果を入れる変数のアドレス p, q を受け取り、小さい方を *p に、大きい方を *q に入れる関数 sort2 を書け（教科書の sort2 の int 版）。

```c
void sort2(int a, int b, int *p, int *q) {
    if(a < b) {
        *p = a;
        *q = b;
    } else {
        *p = b;
        *q = a;
    }
}
```

動かすコード

```c
int main(void) {
    int x, y;
    sort2(5, 3, &x, &y);
    printf("%d %d\n", x, y);
    sort2(1, 4, &x, &y);
    printf("%d %d\n", x, y);
    return 0;
}
```

表示

```
3 5
1 4
```

(C)　整数 a, b を受け取り、商を *q に、余りを *r に入れる関数 divmod を書け。

```c
void divmod(int a, int b, int *q, int *r) {
    *q = a / b;
    *r = a % b;
}
```

動かすコード

```c
int main(void) {
    int q, r;
    divmod(17, 5, &q, &r);
    printf("%d %d\n", q, r);
    return 0;
}
```

表示

```
3 2
```


例　アドレスを渡して呼び出す（模擬試験の問題の完成コード）

前提のコード

```c
void swap(int *p, int *q) {
    int t = *p;
    *p = *q;
    *q = t;
}
void divmod(int a, int b, int *q, int *r) {
    *q = a / b;
    *r = a % b;
}
```

(A)　上の swap を使い、x = 3、y = 7 を入れ替えてから「7 3」と表示する main を書け。

```c
int main(void) {
    int x = 3, y = 7;
    swap(&x, &y);
    printf("%d %d\n", x, y);
    return 0;
}
```

表示

```
7 3
```

(B)　上の divmod を使い、17 を 5 で割った商と余りを「3 2」と表示する main を書け。

```c
int main(void) {
    int q, r;
    divmod(17, 5, &q, &r);
    printf("%d %d\n", q, r);
    return 0;
}
```

表示

```
3 2
```


例　配列を受け取る関数（模擬試験の問題の完成コード）

(A)　要素数 n と int の配列 a を受け取り、要素の合計を返す関数 iarraysum を書け。

```c
int iarraysum(int n, int a[]) {
    int i, s = 0;
    for(i = 0; i < n; ++i) {
        s = s + a[i];
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 7, 2, 7, 5 };
    printf("%d\n", iarraysum(5, a));
    return 0;
}
```

表示

```
24
```

(B)　要素数 n（1 以上）と int の配列 a を受け取り、最大値を返す関数 iarraymax を書け。

```c
int iarraymax(int n, int a[]) {
    int i, m = a[0];
    for(i = 1; i < n; ++i) {
        if(a[i] > m) {
            m = a[i];
        }
    }
    return m;
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 7, 2, 7, 5 };
    int b[2] = { -4, -9 };
    printf("%d %d\n", iarraymax(5, a), iarraymax(2, b));
    return 0;
}
```

表示

```
7 -4
```

(C)　配列 a の中で値 x が最初に現れる位置を返し、なければ -1 を返す関数 iindex を書け（教科書の演習）。

```c
int iindex(int n, int a[], int x) {
    int i;
    for(i = 0; i < n; ++i) {
        if(a[i] == x) {
            return i;
        }
    }
    return -1;
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 7, 2, 7, 5 };
    printf("%d %d %d\n", iindex(5, a, 7), iindex(5, a, 4), iindex(5, a, 3));
    return 0;
}
```

表示

```
1 -1 0
```

(D)　配列 a の中に値 x がいくつあるかを返す関数 icount を書け。

```c
int icount(int n, int a[], int x) {
    int i, c = 0;
    for(i = 0; i < n; ++i) {
        if(a[i] == x) {
            c = c + 1;
        }
    }
    return c;
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 7, 2, 7, 5 };
    printf("%d %d %d\n", icount(5, a, 7), icount(5, a, 4), icount(5, a, 3));
    return 0;
}
```

表示

```
2 0 1
```

(E)　配列 a の要素の平均を double で返す関数 iarrayavg を書け。

```c
double iarrayavg(int n, int a[]) {
    int i, s = 0;
    for(i = 0; i < n; ++i) {
        s = s + a[i];
    }
    return (double)s / n;
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 7, 2, 7, 5 };
    printf("%g\n", iarrayavg(5, a));
    return 0;
}
```

表示

```
4.8
```

(F)　配列 a の全要素を2倍に書き換える関数 idouble を書け。

```c
void idouble(int n, int a[]) {
    int i;
    for(i = 0; i < n; ++i) {
        a[i] = a[i] * 2;
    }
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 7, 2, 7, 5 };
    idouble(5, a);
    printf("%d %d %d %d %d\n", a[0], a[1], a[2], a[3], a[4]);
    return 0;
}
```

表示

```
6 14 4 14 10
```


例　配列を並べ替える関数（模擬試験の問題の完成コード）

(A)　要素数 n の配列 a の並びを逆順に書き換える関数 ireverse を書け。

```c
void ireverse(int n, int a[]) {
    int i, t;
    for(i = 0; i < n / 2; ++i) {
        t = a[i];
        a[i] = a[n-1-i];
        a[n-1-i] = t;
    }
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 1, 2, 3, 4, 5 };
    int b[4] = { 1, 2, 3, 4 };
    ireverse(5, a);
    ireverse(4, b);
    printf("%d %d %d %d %d\n", a[0], a[1], a[2], a[3], a[4]);
    printf("%d %d %d %d\n", b[0], b[1], b[2], b[3]);
    return 0;
}
```

表示

```
5 4 3 2 1
4 3 2 1
```

(B)　要素数 n（1 以上）の配列 a で、最小値が最初に現れる位置を返す関数 iminpos を書け。

```c
int iminpos(int n, int a[]) {
    int i, k = 0;
    for(i = 0; i < n; ++i) {
        if(a[i] < a[k]) {
            k = i;
        }
    }
    return k;
}
```

動かすコード

```c
int main(void) {
    int a[5] = { 3, 1, 2, 1, 5 };
    int b[5] = { 5, 4, 3, 2, 1 };
    printf("%d %d\n", iminpos(5, a), iminpos(5, b));
    return 0;
}
```

表示

```
1 4
```


例　配列の入出力とポインタ演算（模擬試験の問題の完成コード）

(A)　配列 a の n 個の要素を2文字幅（前に空白1つ）で横に並べ、10個ごとと最後に改行して表示する関数 piarray を書け（教科書の例題）。

```c
void piarray(int n, int a[]) {
    int i;
    for(i = 0; i < n; ++i) {
        printf(" %2d", a[i]);
        if(i % 10 == 9 || i == n-1) { printf("\n"); }
    }
}
```

動かすコード

```c
int main(void) {
    int a[12] = { 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 };
    piarray(12, a);
    return 0;
}
```

表示

```
  1  2  3  4  5  6  7  8  9 10
 11 12
```

(B)　「番号> 」と表示してから整数を1つ読み込むことを n 回くり返し、配列 a に入れる関数 riarray を書け（教科書の例題）。

```c
void riarray(int n, int a[]) {
    int i;
    for(i = 0; i < n; ++i) {
        printf("%d> ", i+1);
        scanf("%d", a+i);
    }
}
```

動かすコード

```c
int main(void) {
    int a[3];
    riarray(3, a);
    printf("\n%d %d %d\n", a[0], a[1], a[2]);
    return 0;
}
```

表示

```
（入力）4 5 6
1> 2> 3> 
4 5 6
```

(C)　要素数 n と配列の先頭を指すポインタ a を受け取り、*(a + i) の形で要素を読んで合計を返す関数 psum を書け。

```c
int psum(int n, int *a) {
    int i, s = 0;
    for(i = 0; i < n; ++i) {
        s = s + *(a + i);
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    int a[4] = { 10, 20, 30, 40 };
    printf("%d\n", psum(4, a));
    return 0;
}
```

表示

```
100
```


例　配列で記録する（動的計画法）（模擬試験の問題の完成コード）

(A)　fib[0] = fib[1] = 1、fib[i] = fib[i-1] + fib[i-2] として fib[30] までを配列に順に計算し、fib[30] を表示する main を書け。

```c
int main(void) {
    int i, fib[31] = { 1, 1 };
    for(i = 2; i <= 30; ++i) {
        fib[i] = fib[i-1] + fib[i-2];
    }
    printf("%d\n", fib[30]);
    return 0;
}
```

表示

```
1346269
```


### 第13回　構造体とファイルの分割（#13）

構造体は、いくつかの欄（フィールド）をまとめた型です。`struct color { unsigned char r, g, b; };` のように定義し、`struct color c = { 100, 200, 50 };` で変数を作り、`c.r` で欄を使います。構造体は値として関数に渡したり返したりでき、そのときは中身がコピーされます。関数の中から呼び出し側の構造体を書き換えたいときは、構造体へのポインタを渡し、`p->r` で欄を使います（`(*p).r` と同じ）。

大きなプログラムはファイルに分けます。関数の本体は .c ファイルに、ほかのファイルから使うための構造体の定義と関数のプロトタイプ宣言（「型　名前(引数の型);」）はヘッダファイル（.h）に書き、使う側で `#include "color.h"` とします。コンパイルは `gcc main.c color.c` のようにすべての .c を並べます。

注意

- 値で受け取った構造体を関数の中で書き換えても、呼び出し側は変わらない。
- ヘッダには本体（`{` … `}`）を書かず、プロトタイプは `;` で終える。

例　構造体 color（模擬試験の問題の完成コード）

前提のコード

```c
struct color { unsigned char r, g, b; };
```

(A)　struct color を受け取り、r, g, b の値を空白で区切って1行に表示する関数 showcolor を書け。

```c
void showcolor(struct color c) {
    printf("%d %d %d\n", c.r, c.g, c.b);
}
```

動かすコード

```c
int main(void) {
    struct color c = { 10, 200, 30 };
    showcolor(c);
    return 0;
}
```

表示

```
10 200 30
```

(B)　2つの色を受け取り、r, g, b それぞれの平均（整数）を持つ色を返す関数 mixcolor を書け（教科書の例題）。

```c
struct color mixcolor(struct color c, struct color d) {
    struct color ret = { (c.r+d.r)/2, (c.g+d.g)/2, (c.b+d.b)/2 };
    return ret;
}
```

動かすコード

```c
int main(void) {
    struct color w = { 255, 255, 255 };
    struct color c1 = { 10, 100, 120 };
    struct color m = mixcolor(w, c1);
    printf("%d %d %d\n", m.r, m.g, m.b);
    return 0;
}
```

表示

```
132 177 187
```

(C)　色を指すポインタを受け取り、r, g, b をすべて半分（整数）にする関数 makedarker を書け（教科書の例題）。

```c
void makedarker(struct color *p) {
    p->r = p->r / 2;
    p->g = p->g / 2;
    p->b = p->b / 2;
}
```

動かすコード

```c
int main(void) {
    struct color c = { 100, 51, 7 };
    makedarker(&c);
    printf("%d %d %d\n", c.r, c.g, c.b);
    return 0;
}
```

表示

```
50 25 3
```


例　構造体 person（模擬試験の問題の完成コード）

前提のコード

```c
struct person { char *name; int age; double weight, height; };
```

(A)　struct person を値で受け取り、BMI（体重 ÷ 身長の2乗、身長はメートル）を返す関数 bmi を書け。

```c
double bmi(struct person p) {
    return p.weight / (p.height * p.height);
}
```

動かすコード

```c
int main(void) {
    struct person kn = { "kuno", 20, 55.0, 1.83 };
    printf("%.2f\n", bmi(kn));
    return 0;
}
```

表示

```
16.42
```

(B)　(A) と同じだが、struct person へのポインタを受け取る関数 bmip を書け。

```c
double bmip(struct person *p) {
    return p->weight / (p->height * p->height);
}
```

動かすコード

```c
int main(void) {
    struct person kn = { "kuno", 20, 55.0, 1.83 };
    printf("%.2f\n", bmip(&kn));
    return 0;
}
```

表示

```
16.42
```

(C)　struct person へのポインタを受け取り、年齢 age を1増やす関数 birthday を書け。

```c
void birthday(struct person *p) {
    p->age = p->age + 1;
}
```

動かすコード

```c
int main(void) {
    struct person kn = { "kuno", 20, 55.0, 1.83 };
    birthday(&kn);
    printf("%d\n", kn.age);
    return 0;
}
```

表示

```
21
```


例　ヘッダファイル（模擬試験の問題の完成コード）

(A)　関数の本体は color.c に書いてある。構造体 color の定義と、showcolor・makedarker・mixcolor の3つのプロトタイプ宣言だけを持つヘッダファイル color.h の中身を書け。

```c
struct color { unsigned char r, g, b; };
void showcolor(struct color c);
void makedarker(struct color *p);
struct color mixcolor(struct color c, struct color d);
```

動かすコード

```c
#include <stdio.h>
#include "color.h"
int main(void) {
    struct color c1 = { 100, 200, 50 };
    makedarker(&c1);
    showcolor(c1);
    return 0;
}
```

表示

```
50 100 25
```

(B)　color.h と color.c はできているものとする。色 (100, 200, 50) を makedarker で暗くしてから showcolor で表示する main.c を書け（#include の行も含める）。

```c
#include <stdio.h>
#include "color.h"
int main(void) {
    struct color c1 = { 100, 200, 50 };
    makedarker(&c1);
    showcolor(c1);
    return 0;
}
```

表示

```
50 100 25
```


### 第14回　チームによるソフトウェア開発（#14）

ex の節は「C 言語の機能と共同作業」です。プログラムは大きさが2倍になると、作ったり理解したりする手間が4倍くらいになります。どの部分もほかの部分と関わる可能性があるためです。そこで、プログラムを互いにほとんど関係しない部分に分け、部分ごとの独立性を高めることが大切です。

C 言語では、特定の用途の機能の集まりを1つのファイルにまとめるのが定石です。ほかのファイルから使ってほしくない広域変数や関数には `static` を付け、そのファイルの中だけで使えるようにします。ほかのファイルから呼んでほしい関数のプロトタイプ宣言は、そのファイルに対応するヘッダファイルに用意します。ある機能をほかから呼び出すときに使う関数の集まりを API と呼びます。

この回は総合実習なので、模擬試験の問題は入れていません。ヘッダファイルの書き方は第13回の問題で練習できます。

### 第15回　C 言語の文字列操作（#15）

char は1文字を表す型で、中身は文字コード（ASCII）という整数です。`'A'` のように一重引用符で書くと文字定数、`"abc"` のように二重引用符で書くと文字列です。C の文字列は char の配列で、最後にナル文字 `'\0'`（文字コード 0）が置かれ、そこで終わりと分かります。そのため文字列を処理するループは `s[i] != '\0'` の間くり返す形になり、要素数を渡す必要はありません。

文字は数として計算できるので、`s[i] - 'a' + 'A'` で小文字を大文字に、`s[i] - '0'` で数字の文字を数に変えられます。文字列ライブラリ（`<string.h>`）には、長さを返す strlen、コピーする strcpy、後ろにつなげる strcat、比べる strcmp（等しければ 0）などがあります。

1行の入力には教科書の getl を使います。scanf で数を読んだ後に文字列を読むと、残った改行が読まれてしまうので、入力はすべて文字列で読み、`atoi`（整数に）や `atof`（実数に）で数に変えます（`<stdlib.h>`）。

注意

- 文字列をコピーしたら、最後に `'\0'` を入れる。
- `printf("%s", s+i)` は i 文字目から後ろを表示する。`s[i]` は1文字なので `%s` に渡せない。
- 文字列の比較は `strcmp(a, b) == 0`。
- switch の case には文字定数 `'a'` を書く。break を書かないと次の case に続けて進む（完全編）。

例　文字列を1文字ずつ調べる（模擬試験の問題の完成コード）

(A)　文字列 s を受け取り、その長さ（ナル文字の前までの文字数）を返す関数 mystrlen を書け。

```c
int mystrlen(char s[]) {
    int i = 0;
    while(s[i] != '\0') {
        ++i;
    }
    return i;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", mystrlen("hello"), mystrlen(""));
    return 0;
}
```

表示

```
5 0
```

(B)　文字列 s と文字 c を受け取り、s の中に c が何個あるかを返す関数 countc を書け。

```c
int countc(char s[], char c) {
    int i, k = 0;
    for(i = 0; s[i] != '\0'; ++i) {
        if(s[i] == c) {
            ++k;
        }
    }
    return k;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", countc("banana", 'a'), countc("banana", 'z'));
    return 0;
}
```

表示

```
3 0
```

(C)　文字列を「先頭から」「1つ先から」「2つ先から」…とナル文字に来るまで1行ずつ表示する関数 printtriangle を書け（教科書の例題）。

```c
void printtriangle(char s[]) {
    int i = 0;
    while(s[i] != '\0') {
        printf("%s\n", s+i);
        ++i;
    }
}
```

動かすコード

```c
int main(void) {
    printtriangle("abcd");
    return 0;
}
```

表示

```
abcd
bcd
cd
d
```

(D)　文字列 s の中の英小文字をすべて大文字に書き換える関数 toupper2 を書け。

```c
void toupper2(char s[]) {
    int i;
    for(i = 0; s[i] != '\0'; ++i) {
        if('a' <= s[i] && s[i] <= 'z') {
            s[i] = s[i] - 'a' + 'A';
        }
    }
}
```

動かすコード

```c
int main(void) {
    char s[] = "Hello, World1";
    toupper2(s);
    printf("%s\n", s);
    return 0;
}
```

表示

```
HELLO, WORLD1
```


例　文字列を作る・変換する（模擬試験の問題の完成コード）

(A)　文字列 s を配列 d にコピーする（最後にナル文字も入れる）関数 mystrcpy を書け。

```c
void mystrcpy(char d[], char s[]) {
    int i;
    for(i = 0; s[i] != '\0'; ++i) {
        d[i] = s[i];
    }
    d[i] = '\0';
}
```

動かすコード

```c
int main(void) {
    char d[100] = "zzzzzz";
    mystrcpy(d, "abc");
    printf("%s %d\n", d, (int)strlen(d));
    return 0;
}
```

表示

```
abc 3
```

(B)　数字だけから成る文字列 s を受け取り、それが表す整数を返す関数 myatoi を書け（atoi と同じ働き）。

```c
int myatoi(char s[]) {
    int i, n = 0;
    for(i = 0; s[i] != '\0'; ++i) {
        n = n * 10 + (s[i] - '0');
    }
    return n;
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", myatoi("1234"), myatoi("0"));
    return 0;
}
```

表示

```
1234 0
```

(C)　文字列 s を逆順に書き換える関数 revstr を書け（strlen を使ってよい）。

```c
void revstr(char s[]) {
    int i, n = strlen(s);
    char t;
    for(i = 0; i < n / 2; ++i) {
        t = s[i];
        s[i] = s[n-1-i];
        s[n-1-i] = t;
    }
}
```

動かすコード

```c
int main(void) {
    char s[] = "abcde";
    char u[] = "abcd";
    revstr(s);
    revstr(u);
    printf("%s %s\n", s, u);
    return 0;
}
```

表示

```
edcba dcba
```


例　文字列ライブラリを使う（模擬試験の問題の完成コード）

前提のコード

```c
bool getl(char s[], int lim) {
    int c, i = 0;
    for(c = getchar(); c != EOF && c != '\n'; c = getchar()) {
        s[i++] = c;
        if(i+1 >= lim) {
            break;
        }
    }
    s[i] = '\0';
    return c != EOF;
}
```

(A)　getl で2行読み込み、2つが同じ文字列なら same、違えば different と表示する main を書け。

```c
int main(void) {
    char a[100], b[100];
    getl(a, 100);
    getl(b, 100);
    if(strcmp(a, b) == 0) {
        printf("same\n");
    } else {
        printf("different\n");
    }
    return 0;
}
```

表示

```
（入力）abc ／ abc
same
```

(B)　getl で1行読み込み、そこに書かれた整数の2倍を表示する main を書け（atoi を使う）。

```c
int main(void) {
    char buf[100];
    int n;
    getl(buf, 100);
    n = atoi(buf);
    printf("%d\n", n * 2);
    return 0;
}
```

表示

```
（入力）21
42
```

(C)　getl で2行読み込み、1行目のうしろに2行目をつなげて表示する main を書け。

```c
int main(void) {
    char a[100], b[100];
    getl(a, 100);
    getl(b, 100);
    strcat(a, b);
    printf("%s\n", a);
    return 0;
}
```

表示

```
（入力）ab ／ cd
abcd
```

(D)　getl で1行読み込み、その長さを表示する main を書け。

```c
int main(void) {
    char a[100];
    getl(a, 100);
    printf("%d\n", (int)strlen(a));
    return 0;
}
```

表示

```
（入力）hello
5
```


例　switch 文（模擬試験の問題の完成コード）

(A)　文字 c が英小文字の母音（a, e, i, o, u）なら 1、そうでなければ 0 を返す関数 vowel を switch を使って書け。

```c
int vowel(char c) {
    switch(c) {
        case 'a': case 'e': case 'i': case 'o': case 'u':
        return 1;
        default:
        return 0;
    }
}
```

動かすコード

```c
int main(void) {
    printf("%d %d\n", vowel('e'), vowel('x'));
    return 0;
}
```

表示

```
1 0
```

(B)　文字列 s の中の英小文字の母音の個数を、switch を使って数えて返す関数 countvowel を書け。

```c
int countvowel(char s[]) {
    int i, k = 0;
    for(i = 0; s[i] != '\0'; ++i) {
        switch(s[i]) {
            case 'a': case 'e': case 'i': case 'o': case 'u':
            ++k;
            break;
        }
    }
    return k;
}
```

動かすコード

```c
int main(void) {
    printf("%d\n", countvowel("education"));
    return 0;
}
```

表示

```
5
```


例　2次元配列（模擬試験の問題の完成コード）

(A)　3行4列の int の2次元配列 a を受け取り、全要素の合計を返す関数 sum2d を書け。

```c
int sum2d(int a[3][4]) {
    int i, j, s = 0;
    for(i = 0; i < 3; ++i) {
        for(j = 0; j < 4; ++j) {
            s = s + a[i][j];
        }
    }
    return s;
}
```

動かすコード

```c
int main(void) {
    int a[3][4] = { { 1, 2, 3, 4 }, { 5, 6, 7, 8 }, { 9, 10, 11, 12 } };
    printf("%d\n", sum2d(a));
    return 0;
}
```

表示

```
78
```

(B)　3行4列の2次元配列 a の各行の合計を、配列 r の r[0], r[1], r[2] に入れる関数 rowsum を書け。

```c
void rowsum(int a[3][4], int r[3]) {
    int i, j;
    for(i = 0; i < 3; ++i) {
        r[i] = 0;
        for(j = 0; j < 4; ++j) {
            r[i] = r[i] + a[i][j];
        }
    }
}
```

動かすコード

```c
int main(void) {
    int a[3][4] = { { 1, 2, 3, 4 }, { 5, 6, 7, 8 }, { 9, 10, 11, 12 } };
    int r[3] = { 7, 7, 7 };
    rowsum(a, r);
    printf("%d %d %d\n", r[0], r[1], r[2]);
    return 0;
}
```

表示

```
10 26 42
```


## ページにするときのメモ

- 「例」の囲みは折りたたみ（最初は閉じた状態）にする。
- 例のコードと表示は、gcc 13（-std=c99 -Wall、警告なし）で実際にコンパイル・実行して確かめたもの。
- 完全編の内容（区間2分法、動的計画法、switch 文、多次元配列）は各回の中に入れ、節の名前に「完全編」と書いた。

