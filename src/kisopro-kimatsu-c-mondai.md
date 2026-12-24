期末対策 模擬試験の問題集　C言語（第11〜15回）
基礎プログラミングおよび演習　期末試験対策（並べ替え問題）

# 期末対策 模擬試験の問題集　C言語（第11〜15回）

期末試験と同じ「並べ替え」形式の問題を、C言語（第11〜15回）の範囲から集めたものです。問題ごとに選択肢（ア、イ、ウ…）があり、そこから行を選んで上から順に並べ、プログラムを完成させます。同じ行を何度使ってもよく、使わない行もあります。

正解は選んだ行の記号を上から順に並べたもので書いてあります。正解が複数ある問題は「または」でつないでいます。「ほかの並べ方」は、ページにするときに動かして確かめて足したもので、本番の正解の一覧に入っているかは分かりません。ここに載っていない並べ方でも、正しく動くことがあります。本番の採点では、正解に一致すれば2点、1か所の挿入・削除・変更・隣どうしの入れ替えで正解になる答えなら部分点1点です。［易］［中］［難］は難しさの目安です。

正解のコードはすべて実際に動かして確かめました（gcc 13、-std=c99 -Wall で警告なし）。字下げは見やすさのために付けたもので、選択肢の行には字下げがありません。

## 第11回　最初の C の関数

まとめの節：第11回 最初の C プログラム

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`double triarea(double w, double h) {`
- イ　`int triarea(int w, int h) {`
- ウ　`return w * h / 2.0;`
- エ　`return w * h / 2;`
- オ　`double average(int a, int b) {`
- カ　`int average(int a, int b) {`
- キ　`return (a + b) / 2.0;`
- ク　`return (a + b) / 2;`
- ケ　`}`

### 問題 1　最初の C の関数(A)　［易］

概要：底辺と高さから三角形の面積を返す

底辺 w と高さ h（実数）を受け取り、三角形の面積を double で返す関数 triarea を書け。

正解：アウケ　または　アエケ

```c
double triarea(double w, double h) {
    return w * h / 2.0;
}
```

解説：w, h が double なので、w * h / 2 でも実数の割り算になる。int triarea にすると返り値が切り捨てられる。

### 問題 2　最初の C の関数(B)　［易］

概要：2つの整数の平均を実数で返す

整数 a, b を受け取り、その平均を double で（切り捨てずに）返す関数 average を書け。

正解：オキケ

```c
double average(int a, int b) {
    return (a + b) / 2.0;
}
```

解説：(a + b) / 2 は int どうしの割り算なので切り捨てになり、それを double で返しても 3 になる。

## 第11回　main で入力して表示する

まとめの節：第11回 最初の C プログラム（scanf と printf）

与えられるコード（問題の前提として最初から書かれている）

```c
double triarea(double w, double h) {
    return w * h / 2.0;
}
double average(int a, int b) {
    return (a + b) / 2.0;
}
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int main(void) {`
- イ　`double w, h;`
- ウ　`int w, h;`
- エ　`scanf("%lf", &w);`
- オ　`scanf("%lf", &h);`
- カ　`scanf("%lf", w);`
- キ　`scanf("%f", &w);`
- ク　`printf("%g\n", triarea(w, h));`
- ケ　`printf("%d\n", triarea(w, h));`
- コ　`int a, b;`
- サ　`scanf("%d", &a);`
- シ　`scanf("%d", &b);`
- ス　`scanf("%d", a);`
- セ　`printf("%g\n", average(a, b));`
- ソ　`return 0;`
- タ　`}`

### 問題 3　main で入力して表示する(A)　［中］

概要：実数を2つ読み込んで三角形の面積を表示する

上の triarea を使い、w、h の順に実数を2つ読み込んで三角形の面積を表示する main を書け。

正解：アイエオクソタ

```c
int main(void) {
    double w, h;
    scanf("%lf", &w);
    scanf("%lf", &h);
    printf("%g\n", triarea(w, h));
    return 0;
}
```

解説：double を読むときの書式は %lf。scanf には変数のアドレス（&w）を渡す。

### 問題 4　main で入力して表示する(B)　［中］

概要：整数を2つ読み込んで平均を表示する

上の average を使い、a、b の順に整数を2つ読み込んで平均を表示する main を書け。

正解：アコサシセソタ

```c
int main(void) {
    int a, b;
    scanf("%d", &a);
    scanf("%d", &b);
    printf("%g\n", average(a, b));
    return 0;
}
```

## 第11回　if 文

まとめの節：第11回 最初の C プログラム（if 文）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int iabs1(int a) {`
- イ　`int max2(int a, int b) {`
- ウ　`int max3(int a, int b, int c) {`
- エ　`int sign(int a) {`
- オ　`if(a < 0) {`
- カ　`if(a > 0) {`
- キ　`if(a > b) {`
- ク　`if(a > b && a > c) {`
- ケ　`if(a > b || a > c) {`
- コ　`} else if(b > c) {`
- サ　`} else if(a < 0) {`
- シ　`return -a;`
- ス　`return a;`
- セ　`return b;`
- ソ　`return c;`
- タ　`return 1;`
- チ　`return -1;`
- ツ　`return 0;`
- テ　`return (a < 0) ? -a : a;`
- ト　`} else {`
- ナ　`}`

### 問題 5　if 文(A)　［易］

概要：整数の絶対値を返す

整数 a の絶対値を返す関数 iabs1 を書け。

正解：アオシトスナナ　または　アテナ　または　アオシナスナ

ほかの並べ方：アカストシナナ　または　アカスナシナ

```c
int iabs1(int a) {
    if(a < 0) {
        return -a;
    } else {
        return a;
    }
}
```

### 問題 6　if 文(B)　［易］

概要：2つの整数の大きい方を返す

整数 a, b の大きい方を返す関数 max2 を書け。

正解：イキストセナナ

ほかの並べ方：イキスナセナ

```c
int max2(int a, int b) {
    if(a > b) {
        return a;
    } else {
        return b;
    }
}
```

### 問題 7　if 文(C)　［中］

概要：3つの整数の最大のものを返す

整数 a, b, c のうち最大のものを返す関数 max3 を書け。

正解：ウクスコセトソナナ

ほかの並べ方：ウクスコセナソナ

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

### 問題 8　if 文(D)　［易］

概要：正・負・0 を 1・-1・0 で返す

整数 a が正なら 1、負なら -1、0 なら 0 を返す関数 sign を書け。

正解：エカタサチトツナナ

ほかの並べ方：エカタサチナツナ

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

## 第11回　for 文

まとめの節：第11回 繰り返しの構文

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int sum1(int n) {`
- イ　`int fact(int n) {`
- ウ　`int sumsq(int n) {`
- エ　`int sumodd(int n) {`
- オ　`void times1(int n) {`
- カ　`int i, s = 0;`
- キ　`int i, s = 1;`
- ク　`int i;`
- ケ　`for(i = 1; i <= n; ++i) {`
- コ　`for(i = 1; i < n; ++i) {`
- サ　`for(i = 1; i <= n; i = i + 2) {`
- シ　`s = s + i;`
- ス　`s = s * i;`
- セ　`s = s + i * i;`
- ソ　`s = s + i^2;`
- タ　`return s;`
- チ　`printf("%3d", i);`
- ツ　`printf("%3d\n", i);`
- テ　`if(i % 20 == 0 || i == n) { printf("\n"); }`
- ト　`}`

### 問題 9　for 文(A)　［易］

概要：1 から n までの和を for で求める

正の整数 n を受け取り、1 から n までの和を返す関数 sum1 を for を使って書け。

正解：アカケシトタト

```c
int sum1(int n) {
    int i, s = 0;
    for(i = 1; i <= n; ++i) {
        s = s + i;
    }
    return s;
}
```

### 問題 10　for 文(B)　［易］

概要：n の階乗を for で求める

0 以上の整数 n を受け取り、n の階乗を返す関数 fact を for を使って書け。

正解：イキケストタト

```c
int fact(int n) {
    int i, s = 1;
    for(i = 1; i <= n; ++i) {
        s = s * i;
    }
    return s;
}
```

### 問題 11　for 文(C)　［易］

概要：1 から n までの2乗の和を求める

正の整数 n を受け取り、\(1^2+2^2+\cdots+n^2\) を返す関数 sumsq を書け。

正解：ウカケセトタト

```c
int sumsq(int n) {
    int i, s = 0;
    for(i = 1; i <= n; ++i) {
        s = s + i * i;
    }
    return s;
}
```

解説：C の ^ はべき乗ではなく、ビットごとの排他的論理和。2乗は i * i と書く。

### 問題 12　for 文(D)　［易］

概要：n 以下の正の奇数の和を求める

正の整数 n を受け取り、n 以下の正の奇数の和を返す関数 sumodd を書け。

正解：エカサシトタト

```c
int sumodd(int n) {
    int i, s = 0;
    for(i = 1; i <= n; i = i + 2) {
        s = s + i;
    }
    return s;
}
```

### 問題 13　for 文(E)　［中］

概要：1 から n までを20個ごとに改行して表示する

1 から n までを3文字幅で横に並べて表示し、20個ごとと最後に改行する関数 times1 を書け（教科書の例題）。

正解：オクケチテトト

```c
void times1(int n) {
    int i;
    for(i = 1; i <= n; ++i) {
        printf("%3d", i);
        if(i % 20 == 0 || i == n) { printf("\n"); }
    }
}
```

## 第11回　while 文と Ruby からの書き換え

まとめの節：第11回 繰り返しの構文

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int gcd(int x, int y) {`
- イ　`void countdown(int n) {`
- ウ　`while(x != y) {`
- エ　`while(x == y) {`
- オ　`while(n > 0) {`
- カ　`if(x > y) {`
- キ　`x = x - y;`
- ク　`y = y - x;`
- ケ　`} else {`
- コ　`return x;`
- サ　`printf("%d\n", n);`
- シ　`n = n - 1;`
- ス　`n - 1;`
- セ　`}`

### 問題 14　while 文と Ruby からの書き換え(A)　［中］

概要：最大公約数を引き算のくり返しで求める

正の整数 x, y を受け取り、「大きい方から小さい方を引く」ことを x と y が等しくなるまで繰り返して最大公約数を返す関数 gcd を書け（教科書 #4 の gcd を while にしたもの）。

正解：アウカキケクセセコセ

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

### 問題 15　while 文と Ruby からの書き換え(B)　［易］

概要：n から 1 までを1行ずつ表示する

正の整数 n を受け取り、n, n-1, …, 1 を1行ずつ表示する関数 countdown を書け（教科書 #2 の countdown の sleep を除いたもの）。

正解：イオサシセセ

```c
void countdown(int n) {
    while(n > 0) {
        printf("%d\n", n);
        n = n - 1;
    }
}
```

解説：n - 1; は計算するだけで n は変わらないので、繰り返しが終わらない。

## 第11回　演算子と型変換

まとめの節：第11回 C 言語の演算子

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int digitsum(int n) {`
- イ　`double mean2(int s, int n) {`
- ウ　`int iseven(int n) {`
- エ　`int s = 0;`
- オ　`while(n > 0) {`
- カ　`while(n >= 10) {`
- キ　`s = s + n % 10;`
- ク　`s = s + n / 10;`
- ケ　`n = n / 10;`
- コ　`n = n % 10;`
- サ　`return s;`
- シ　`return (double)s / n;`
- ス　`return (double)(s / n);`
- セ　`return n % 2 == 0;`
- ソ　`return n / 2 == 0;`
- タ　`}`

### 問題 16　演算子と型変換(A)　［中］

概要：各けたの数字の和を返す

正の整数 n を受け取り、各けたの数字の和を返す関数 digitsum を書け（例: 1234 なら 10）。

正解：アエオキケタサタ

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

解説：n % 10 で一の位が取り出せ、n / 10（整数の割り算）で一の位を捨てられる。

### 問題 17　演算子と型変換(B)　［易］

概要：合計と個数から平均を実数で返す

合計 s と個数 n（どちらも int）を受け取り、平均を切り捨てずに double で返す関数 mean2 を書け。

正解：イシタ

```c
double mean2(int s, int n) {
    return (double)s / n;
}
```

解説：(double)s で s を実数にしてから割る。(double)(s / n) は切り捨てた後に実数にするだけ。

### 問題 18　演算子と型変換(C)　［易］

概要：偶数なら 1、奇数なら 0 を返す

整数 n が偶数なら 1、奇数なら 0 を返す関数 iseven を書け。

正解：ウセタ

```c
int iseven(int n) {
    return n % 2 == 0;
}
```

## 第11回　区間2分法

まとめの節：第11回 完全編 f(x)=0 の求解（区間2分法）

与えられるコード（問題の前提として最初から書かれている）

```c
double f(double x) {
    return x * x - 2.0;
}
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`double bisect(double a, double b) {`
- イ　`double c;`
- ウ　`while(b - a > 1e-10) {`
- エ　`while(b - a < 1e-10) {`
- オ　`c = (a + b) / 2.0;`
- カ　`if(f(c) < 0) {`
- キ　`if(f(c) > 0) {`
- ク　`a = c;`
- ケ　`b = c;`
- コ　`} else {`
- サ　`return (a + b) / 2.0;`
- シ　`}`

### 問題 19　区間2分法(A)　［難］

概要：区間2分法で方程式の解を求める

関数 f は区間 [a, b] で単調増加、f(a) < 0、f(b) > 0 とする。区間2分法で f(x) = 0 の解を求めて返す関数 bisect を書け（区間の幅が \(10^{-10}\) 以下になったら止める）。

正解：アイウオカクコケシシサシ　または　アイウオキケコクシシサシ

ほかの並べ方：アウイオカクコケシシサシ　または　アウイオキケコクシシサシ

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

解説：f(c) < 0 なら解は c より右にあるので a を c に、そうでなければ b を c に置き換える。

## 第12回　ポインタを渡す関数

まとめの節：第12回 アドレスとポインタ型

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`void swap(int *p, int *q) {`
- イ　`void sort2(int a, int b, int *p, int *q) {`
- ウ　`void divmod(int a, int b, int *q, int *r) {`
- エ　`int t = *p;`
- オ　`int t = p;`
- カ　`*p = *q;`
- キ　`p = q;`
- ク　`*q = t;`
- ケ　`if(a < b) {`
- コ　`*p = a;`
- サ　`*q = b;`
- シ　`*p = b;`
- ス　`*q = a;`
- セ　`} else {`
- ソ　`*q = a / b;`
- タ　`*r = a % b;`
- チ　`q = a / b;`
- ツ　`}`

### 問題 20　ポインタを渡す関数(A)　［易］

概要：2つの変数の中身をポインタで入れ替える

2つの int 変数のアドレスを受け取り、その中身を入れ替える関数 swap を書け。

正解：アエカクツ

```c
void swap(int *p, int *q) {
    int t = *p;
    *p = *q;
    *q = t;
}
```

解説：p = q; はポインタ（アドレス）を書き換えるだけで、呼び出し側の変数は変わらない。中身は *p で読み書きする。

### 問題 21　ポインタを渡す関数(B)　［中］

概要：小さい方と大きい方をポインタで返す

整数 a, b と、結果を入れる変数のアドレス p, q を受け取り、小さい方を *p に、大きい方を *q に入れる関数 sort2 を書け（教科書の sort2 の int 版）。

正解：イケコサセシスツツ　または　イケコサセスシツツ　または　イケサコセシスツツ　または　イケサコセスシツツ

ほかの並べ方：イコケサセシスツツ　または　イコケサセスシツツ　または　イサケコセシスツツ　または　イサケコセスシツツ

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

### 問題 22　ポインタを渡す関数(C)　［易］

概要：商と余りをポインタで返す

整数 a, b を受け取り、商を *q に、余りを *r に入れる関数 divmod を書け。

正解：ウソタツ　または　ウタソツ

```c
void divmod(int a, int b, int *q, int *r) {
    *q = a / b;
    *r = a % b;
}
```

## 第12回　アドレスを渡して呼び出す

まとめの節：第12回 アドレスとポインタ型

与えられるコード（問題の前提として最初から書かれている）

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

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int main(void) {`
- イ　`int x = 3, y = 7;`
- ウ　`swap(&x, &y);`
- エ　`swap(x, y);`
- オ　`swap(*x, *y);`
- カ　`printf("%d %d\n", x, y);`
- キ　`int q, r;`
- ク　`divmod(17, 5, &q, &r);`
- ケ　`divmod(17, 5, q, r);`
- コ　`printf("%d %d\n", q, r);`
- サ　`return 0;`
- シ　`}`

### 問題 23　アドレスを渡して呼び出す(A)　［易］

概要：swap を呼び出して結果を表示する

上の swap を使い、x = 3、y = 7 を入れ替えてから「7 3」と表示する main を書け。

正解：アイウカサシ

```c
int main(void) {
    int x = 3, y = 7;
    swap(&x, &y);
    printf("%d %d\n", x, y);
    return 0;
}
```

### 問題 24　アドレスを渡して呼び出す(B)　［易］

概要：divmod を呼び出して商と余りを表示する

上の divmod を使い、17 を 5 で割った商と余りを「3 2」と表示する main を書け。

正解：アキクコサシ

```c
int main(void) {
    int q, r;
    divmod(17, 5, &q, &r);
    printf("%d %d\n", q, r);
    return 0;
}
```

## 第12回　配列を受け取る関数

まとめの節：第12回 配列型とポインタ演算

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int iarraysum(int n, int a[]) {`
- イ　`int iarraymax(int n, int a[]) {`
- ウ　`int iindex(int n, int a[], int x) {`
- エ　`int icount(int n, int a[], int x) {`
- オ　`double iarrayavg(int n, int a[]) {`
- カ　`void idouble(int n, int a[]) {`
- キ　`int i, s = 0;`
- ク　`int i, m = a[0];`
- ケ　`int i, c = 0;`
- コ　`int i;`
- サ　`for(i = 0; i < n; ++i) {`
- シ　`for(i = 0; i <= n; ++i) {`
- ス　`for(i = 1; i < n; ++i) {`
- セ　`s = s + a[i];`
- ソ　`if(a[i] > m) {`
- タ　`m = a[i];`
- チ　`if(a[i] == x) {`
- ツ　`return i;`
- テ　`c = c + 1;`
- ト　`a[i] = a[i] * 2;`
- ナ　`return s;`
- ニ　`return m;`
- ヌ　`return c;`
- ネ　`return -1;`
- ノ　`return (double)s / n;`
- ハ　`return s / n;`
- ヒ　`}`

### 問題 25　配列を受け取る関数(A)　［易］

概要：配列の要素の合計を返す

要素数 n と int の配列 a を受け取り、要素の合計を返す関数 iarraysum を書け。

正解：アキサセヒナヒ

```c
int iarraysum(int n, int a[]) {
    int i, s = 0;
    for(i = 0; i < n; ++i) {
        s = s + a[i];
    }
    return s;
}
```

解説：C の配列は自分の長さを知らないので、要素数 n を一緒に渡す。添字は 0 から n-1 まで（i <= n にすると配列の外を読む）。

### 問題 26　配列を受け取る関数(B)　［中］

概要：配列の最大値を返す

要素数 n（1 以上）と int の配列 a を受け取り、最大値を返す関数 iarraymax を書け。

正解：イクスソタヒヒニヒ　または　イクサソタヒヒニヒ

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

### 問題 27　配列を受け取る関数(C)　［中］

概要：値 x が最初に現れる位置を返す（なければ -1）

配列 a の中で値 x が最初に現れる位置を返し、なければ -1 を返す関数 iindex を書け（教科書の演習）。

正解：ウコサチツヒヒネヒ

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

### 問題 28　配列を受け取る関数(D)　［易］

概要：値 x が配列にいくつあるかを返す

配列 a の中に値 x がいくつあるかを返す関数 icount を書け。

正解：エケサチテヒヒヌヒ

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

### 問題 29　配列を受け取る関数(E)　［中］

概要：配列の要素の平均を実数で返す

配列 a の要素の平均を double で返す関数 iarrayavg を書け。

正解：オキサセヒノヒ

```c
double iarrayavg(int n, int a[]) {
    int i, s = 0;
    for(i = 0; i < n; ++i) {
        s = s + a[i];
    }
    return (double)s / n;
}
```

### 問題 30　配列を受け取る関数(F)　［易］

概要：配列の全要素を2倍に書き換える

配列 a の全要素を2倍に書き換える関数 idouble を書け。

正解：カコサトヒヒ

```c
void idouble(int n, int a[]) {
    int i;
    for(i = 0; i < n; ++i) {
        a[i] = a[i] * 2;
    }
}
```

解説：配列を渡すと先頭のアドレスが渡されるので、関数の中で書き換えると呼び出し側の配列が変わる。

## 第12回　配列を並べ替える関数

まとめの節：第12回 配列型とポインタ演算

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`void ireverse(int n, int a[]) {`
- イ　`int iminpos(int n, int a[]) {`
- ウ　`int i, t;`
- エ　`int i, k = 0;`
- オ　`for(i = 0; i < n / 2; ++i) {`
- カ　`for(i = 0; i < n; ++i) {`
- キ　`t = a[i];`
- ク　`a[i] = a[n-1-i];`
- ケ　`a[n-1-i] = t;`
- コ　`a[i] = a[n-i];`
- サ　`if(a[i] < a[k]) {`
- シ　`k = i;`
- ス　`return k;`
- セ　`}`

### 問題 31　配列を並べ替える関数(A)　［難］

概要：配列の並びを逆順に書き換える

要素数 n の配列 a の並びを逆順に書き換える関数 ireverse を書け。

正解：アウオキクケセセ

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

解説：最後の要素の添字は n-1。入れ替えは半分（n / 2 回）だけ。

### 問題 32　配列を並べ替える関数(B)　［中］

概要：最小値が最初に現れる位置を返す

要素数 n（1 以上）の配列 a で、最小値が最初に現れる位置を返す関数 iminpos を書け。

正解：イエカサシセセスセ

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

## 第12回　配列の入出力とポインタ演算

まとめの節：第12回 配列への入力、ポインタ演算

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`void piarray(int n, int a[]) {`
- イ　`void riarray(int n, int a[]) {`
- ウ　`int psum(int n, int *a) {`
- エ　`int i;`
- オ　`int i, s = 0;`
- カ　`for(i = 0; i < n; ++i) {`
- キ　`printf(" %2d", a[i]);`
- ク　`printf(" %2d", &a[i]);`
- ケ　`if(i % 10 == 9 || i == n-1) { printf("\n"); }`
- コ　`printf("%d> ", i+1);`
- サ　`scanf("%d", a+i);`
- シ　`scanf("%d", &a[i]);`
- ス　`scanf("%d", a[i]);`
- セ　`s = s + *(a + i);`
- ソ　`s = s + *a + i;`
- タ　`return s;`
- チ　`}`

### 問題 33　配列の入出力とポインタ演算(A)　［中］

概要：配列を10個ごとに改行して表示する

配列 a の n 個の要素を2文字幅（前に空白1つ）で横に並べ、10個ごとと最後に改行して表示する関数 piarray を書け（教科書の例題）。

正解：アエカキケチチ

```c
void piarray(int n, int a[]) {
    int i;
    for(i = 0; i < n; ++i) {
        printf(" %2d", a[i]);
        if(i % 10 == 9 || i == n-1) { printf("\n"); }
    }
}
```

### 問題 34　配列の入出力とポインタ演算(B)　［中］

概要：整数を n 個読み込んで配列に入れる

「番号> 」と表示してから整数を1つ読み込むことを n 回くり返し、配列 a に入れる関数 riarray を書け（教科書の例題）。

正解：イエカコサチチ　または　イエカコシチチ

```c
void riarray(int n, int a[]) {
    int i;
    for(i = 0; i < n; ++i) {
        printf("%d> ", i+1);
        scanf("%d", a+i);
    }
}
```

解説：a+i は「a から i 個先の要素のアドレス」で、&a[i] と同じ。scanf にはアドレスを渡す。

### 問題 35　配列の入出力とポインタ演算(C)　［中］

概要：ポインタ演算で配列の合計を求める

要素数 n と配列の先頭を指すポインタ a を受け取り、*(a + i) の形で要素を読んで合計を返す関数 psum を書け。

正解：ウオカセチタチ

```c
int psum(int n, int *a) {
    int i, s = 0;
    for(i = 0; i < n; ++i) {
        s = s + *(a + i);
    }
    return s;
}
```

解説：*a + i は「a[0] に i を足したもの」になり、*(a + i)（＝a[i]）とは違う。

## 第12回　配列で記録する（動的計画法）

まとめの節：第12回 完全編 動的計画法

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int main(void) {`
- イ　`int i, fib[31] = { 1, 1 };`
- ウ　`int i, fib[30] = { 1, 1 };`
- エ　`for(i = 2; i <= 30; ++i) {`
- オ　`for(i = 0; i <= 30; ++i) {`
- カ　`fib[i] = fib[i-1] + fib[i-2];`
- キ　`fib[i] = fib[i+1] + fib[i+2];`
- ク　`printf("%d\n", fib[30]);`
- ケ　`return 0;`
- コ　`}`

### 問題 36　配列で記録する（動的計画法）(A)　［中］

概要：フィボナッチ数を配列に記録しながら求める

fib[0] = fib[1] = 1、fib[i] = fib[i-1] + fib[i-2] として fib[30] までを配列に順に計算し、fib[30] を表示する main を書け。

正解：アイエカコクケコ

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

解説：fib[30] まで使うので要素数は 31 必要。一度計算した値を配列に残しておくので、再帰と違って同じ計算をくり返さない。

## 第13回　構造体 color

まとめの節：第13回 構造体の概念と定義、構造体のポインタ

与えられるコード（問題の前提として最初から書かれている）

```c
struct color { unsigned char r, g, b; };
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`void showcolor(struct color c) {`
- イ　`struct color mixcolor(struct color c, struct color d) {`
- ウ　`void makedarker(struct color *p) {`
- エ　`printf("%d %d %d\n", c.r, c.g, c.b);`
- オ　`printf("%d %d %d\n", c->r, c->g, c->b);`
- カ　`struct color ret = { (c.r+d.r)/2, (c.g+d.g)/2, (c.b+d.b)/2 };`
- キ　`return ret;`
- ク　`return c;`
- ケ　`p->r = p->r / 2;`
- コ　`p->g = p->g / 2;`
- サ　`p->b = p->b / 2;`
- シ　`p.r = p.r / 2;`
- ス　`}`

### 問題 37　構造体 color(A)　［易］

概要：色の r, g, b を1行に表示する

struct color を受け取り、r, g, b の値を空白で区切って1行に表示する関数 showcolor を書け。

正解：アエス

```c
void showcolor(struct color c) {
    printf("%d %d %d\n", c.r, c.g, c.b);
}
```

### 問題 38　構造体 color(B)　［中］

概要：2つの色の平均の色を返す

2つの色を受け取り、r, g, b それぞれの平均（整数）を持つ色を返す関数 mixcolor を書け（教科書の例題）。

正解：イカキス

```c
struct color mixcolor(struct color c, struct color d) {
    struct color ret = { (c.r+d.r)/2, (c.g+d.g)/2, (c.b+d.b)/2 };
    return ret;
}
```

### 問題 39　構造体 color(C)　［中］

概要：ポインタで色を半分の明るさにする

色を指すポインタを受け取り、r, g, b をすべて半分（整数）にする関数 makedarker を書け（教科書の例題）。

正解：ウケコサス　または　ウケサコス　または　ウコケサス　または　ウコサケス　または　ウサケコス　または　ウサコケス

```c
void makedarker(struct color *p) {
    p->r = p->r / 2;
    p->g = p->g / 2;
    p->b = p->b / 2;
}
```

解説：ポインタ p が指す構造体の欄は p->r と書く（(*p).r と同じ）。3行はどの順でもよい。

## 第13回　構造体 person

まとめの節：第13回 構造体の概念と定義、構造体のポインタ

与えられるコード（問題の前提として最初から書かれている）

```c
struct person { char *name; int age; double weight, height; };
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`double bmi(struct person p) {`
- イ　`double bmip(struct person *p) {`
- ウ　`void birthday(struct person *p) {`
- エ　`return p.weight / (p.height * p.height);`
- オ　`return p->weight / (p->height * p->height);`
- カ　`return p.weight / p.height * p.height;`
- キ　`p->age = p->age + 1;`
- ク　`p.age = p.age + 1;`
- ケ　`}`

### 問題 40　構造体 person(A)　［易］

概要：構造体を値で受け取って BMI を返す

struct person を値で受け取り、BMI（体重 ÷ 身長の2乗、身長はメートル）を返す関数 bmi を書け。

正解：アエケ

```c
double bmi(struct person p) {
    return p.weight / (p.height * p.height);
}
```

解説：p.weight / p.height * p.height は左から計算されるので、体重 ÷ 身長 × 身長 になる。

### 問題 41　構造体 person(B)　［易］

概要：構造体のポインタを受け取って BMI を返す

(A) と同じだが、struct person へのポインタを受け取る関数 bmip を書け。

正解：イオケ

```c
double bmip(struct person *p) {
    return p->weight / (p->height * p->height);
}
```

### 問題 42　構造体 person(C)　［易］

概要：ポインタで年齢を1増やす

struct person へのポインタを受け取り、年齢 age を1増やす関数 birthday を書け。

正解：ウキケ

```c
void birthday(struct person *p) {
    p->age = p->age + 1;
}
```

解説：値で受け取った構造体（struct person p）を書き換えても、呼び出し側には反映されない。

## 第13回　ヘッダファイル

まとめの節：第13回 ファイルの分割とヘッダファイル

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`struct color { unsigned char r, g, b; };`
- イ　`void showcolor(struct color c);`
- ウ　`void makedarker(struct color *p);`
- エ　`struct color mixcolor(struct color c, struct color d);`
- オ　`void showcolor(struct color c) {`
- カ　`#include <stdio.h>`
- キ　`#include "color.h"`
- ク　`#include <color.h>`
- ケ　`int main(void) {`
- コ　`struct color c1 = { 100, 200, 50 };`
- サ　`makedarker(&c1);`
- シ　`makedarker(c1);`
- ス　`showcolor(c1);`
- セ　`return 0;`
- ソ　`}`

### 問題 43　ヘッダファイル(A)　［中］

概要：ヘッダファイル color.h の中身を書く

関数の本体は color.c に書いてある。構造体 color の定義と、showcolor・makedarker・mixcolor の3つのプロトタイプ宣言だけを持つヘッダファイル color.h の中身を書け。

正解：アイウエ　または　アイエウ　または　アウイエ　または　アウエイ　または　アエイウ　または　アエウイ

```c
struct color { unsigned char r, g, b; };
void showcolor(struct color c);
void makedarker(struct color *p);
struct color mixcolor(struct color c, struct color d);
```

解説：ヘッダには宣言（プロトタイプ）だけを書き、本体は書かない。プロトタイプの最後には ; が付く。並びは自由だが、struct color の定義は使う前に置く。

### 問題 44　ヘッダファイル(B)　［中］

概要：color.h を使う main.c を書く

color.h と color.c はできているものとする。色 (100, 200, 50) を makedarker で暗くしてから showcolor で表示する main.c を書け（#include の行も含める）。

正解：カキケコサスセソ　または　キカケコサスセソ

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

解説：自分で作ったヘッダは "color.h"、標準ライブラリのヘッダは <stdio.h> と書く。

## 第15回　文字列を1文字ずつ調べる

まとめの節：第15回 文字列の扱い（ナル文字）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int mystrlen(char s[]) {`
- イ　`int countc(char s[], char c) {`
- ウ　`void printtriangle(char s[]) {`
- エ　`void toupper2(char s[]) {`
- オ　`int i = 0;`
- カ　`int i, k = 0;`
- キ　`int i;`
- ク　`while(s[i] != '\0') {`
- ケ　`while(s[i] != '0') {`
- コ　`for(i = 0; s[i] != '\0'; ++i) {`
- サ　`++i;`
- シ　`if(s[i] == c) {`
- ス　`if(s[i] = c) {`
- セ　`++k;`
- ソ　`printf("%s\n", s+i);`
- タ　`printf("%s\n", s[i]);`
- チ　`if('a' <= s[i] && s[i] <= 'z') {`
- ツ　`s[i] = s[i] - 'a' + 'A';`
- テ　`s[i] = s[i] - 'A' + 'a';`
- ト　`return i;`
- ナ　`return k;`
- ニ　`}`

### 問題 45　文字列を1文字ずつ調べる(A)　［易］

概要：文字列の長さを返す

文字列 s を受け取り、その長さ（ナル文字の前までの文字数）を返す関数 mystrlen を書け。

正解：アオクサニトニ

```c
int mystrlen(char s[]) {
    int i = 0;
    while(s[i] != '\0') {
        ++i;
    }
    return i;
}
```

解説：'\0' はナル文字（文字コード 0）。'0' は数字のゼロの文字で、別物。

### 問題 46　文字列を1文字ずつ調べる(B)　［易］

概要：文字 c が文字列に何個あるかを返す

文字列 s と文字 c を受け取り、s の中に c が何個あるかを返す関数 countc を書け。

正解：イカコシセニニナニ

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

### 問題 47　文字列を1文字ずつ調べる(C)　［中］

概要：文字列を1文字ずつ短くしながら表示する

文字列を「先頭から」「1つ先から」「2つ先から」…とナル文字に来るまで1行ずつ表示する関数 printtriangle を書け（教科書の例題）。

正解：ウオクソサニニ

```c
void printtriangle(char s[]) {
    int i = 0;
    while(s[i] != '\0') {
        printf("%s\n", s+i);
        ++i;
    }
}
```

解説：s+i は i 文字先のアドレスで、そこから後ろが文字列として表示される。s[i] は1文字（char）なので %s には渡せない。

### 問題 48　文字列を1文字ずつ調べる(D)　［中］

概要：英小文字を大文字に書き換える

文字列 s の中の英小文字をすべて大文字に書き換える関数 toupper2 を書け。

正解：エキコチツニニニ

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

解説：文字は文字コードの数として計算できる。s[i] - 'a' でアルファベットの何番目かが分かり、それに 'A' を足すと大文字になる。

## 第15回　文字列を作る・変換する

まとめの節：第15回 文字列の扱い、文字列から数値への変換

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`void mystrcpy(char d[], char s[]) {`
- イ　`int myatoi(char s[]) {`
- ウ　`void revstr(char s[]) {`
- エ　`int i;`
- オ　`int i, n = 0;`
- カ　`int i, n = strlen(s);`
- キ　`char t;`
- ク　`for(i = 0; s[i] != '\0'; ++i) {`
- ケ　`for(i = 0; i < n / 2; ++i) {`
- コ　`for(i = 0; i < n; ++i) {`
- サ　`d[i] = s[i];`
- シ　`d[i] = '\0';`
- ス　`n = n * 10 + (s[i] - '0');`
- セ　`n = n * 10 + s[i];`
- ソ　`t = s[i];`
- タ　`s[i] = s[n-1-i];`
- チ　`s[n-1-i] = t;`
- ツ　`return n;`
- テ　`}`

### 問題 49　文字列を作る・変換する(A)　［中］

概要：文字列を別の配列にコピーする

文字列 s を配列 d にコピーする（最後にナル文字も入れる）関数 mystrcpy を書け。

正解：アエクサテシテ　または　アエクサテサテ

```c
void mystrcpy(char d[], char s[]) {
    int i;
    for(i = 0; s[i] != '\0'; ++i) {
        d[i] = s[i];
    }
    d[i] = '\0';
}
```

解説：ループは s[i] が '\0' になったところで止まるので、そのときの i の位置に '\0' を入れて文字列を終わらせる。

### 問題 50　文字列を作る・変換する(B)　［難］

概要：数字の文字列を整数に変換する

数字だけから成る文字列 s を受け取り、それが表す整数を返す関数 myatoi を書け（atoi と同じ働き）。

正解：イオクステツテ

```c
int myatoi(char s[]) {
    int i, n = 0;
    for(i = 0; s[i] != '\0'; ++i) {
        n = n * 10 + (s[i] - '0');
    }
    return n;
}
```

解説：文字 '7' の文字コードは 7 ではない。'7' - '0' で数の 7 になる。

### 問題 51　文字列を作る・変換する(C)　［難］

概要：文字列を逆順に書き換える

文字列 s を逆順に書き換える関数 revstr を書け（strlen を使ってよい）。

正解：ウカキケソタチテテ　または　ウキカケソタチテテ

ほかの並べ方：ウカケキソタチテテ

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

## 第15回　文字列ライブラリを使う

まとめの節：第15回 文字列の入力、文字列ライブラリ、文字列から数値への変換

与えられるコード（問題の前提として最初から書かれている）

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

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int main(void) {`
- イ　`char a[100], b[100];`
- ウ　`char a[100];`
- エ　`char buf[100];`
- オ　`int n;`
- カ　`getl(a, 100);`
- キ　`getl(b, 100);`
- ク　`getl(buf, 100);`
- ケ　`if(strcmp(a, b) == 0) {`
- コ　`if(a == b) {`
- サ　`if(strcmp(a, b)) {`
- シ　`printf("same\n");`
- ス　`printf("different\n");`
- セ　`} else {`
- ソ　`n = atoi(buf);`
- タ　`n = buf;`
- チ　`printf("%d\n", n * 2);`
- ツ　`strcat(a, b);`
- テ　`strcpy(a, b);`
- ト　`printf("%s\n", a);`
- ナ　`printf("%d\n", (int)strlen(a));`
- ニ　`return 0;`
- ヌ　`}`

### 問題 52　文字列ライブラリを使う(A)　［中］

概要：2行読み込んで同じ文字列か調べる

getl で2行読み込み、2つが同じ文字列なら same、違えば different と表示する main を書け。

正解：アイカキケシセスヌニヌ

ほかの並べ方：アイキカケシセスヌニヌ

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

解説：a == b は2つの配列のアドレスを比べるので、中身が同じでも等しくならない。strcmp は等しいとき 0 を返す。

### 問題 53　文字列ライブラリを使う(B)　［中］

概要：読み込んだ整数の2倍を表示する

getl で1行読み込み、そこに書かれた整数の2倍を表示する main を書け（atoi を使う）。

正解：アエオクソチニヌ　または　アオエクソチニヌ

ほかの並べ方：アエクオソチニヌ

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

解説：scanf での数の入力と getl での文字列の入力をまぜると、改行が残って困る。全部 getl で読み、atoi で数に変える。

### 問題 54　文字列ライブラリを使う(C)　［易］

概要：読み込んだ2行をつなげて表示する

getl で2行読み込み、1行目のうしろに2行目をつなげて表示する main を書け。

正解：アイカキツトニヌ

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

### 問題 55　文字列ライブラリを使う(D)　［易］

概要：読み込んだ行の長さを表示する

getl で1行読み込み、その長さを表示する main を書け。

正解：アウカナニヌ

```c
int main(void) {
    char a[100];
    getl(a, 100);
    printf("%d\n", (int)strlen(a));
    return 0;
}
```

## 第15回　switch 文

まとめの節：第15回 完全編 switch 文

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int vowel(char c) {`
- イ　`int countvowel(char s[]) {`
- ウ　`int i, k = 0;`
- エ　`for(i = 0; s[i] != '\0'; ++i) {`
- オ　`switch(c) {`
- カ　`switch(s[i]) {`
- キ　`case 'a': case 'e': case 'i': case 'o': case 'u':`
- ク　`case a: case e: case i: case o: case u:`
- ケ　`return 1;`
- コ　`default:`
- サ　`return 0;`
- シ　`++k;`
- ス　`break;`
- セ　`return k;`
- ソ　`}`

### 問題 56　switch 文(A)　［中］

概要：文字が母音かどうかを switch で調べる

文字 c が英小文字の母音（a, e, i, o, u）なら 1、そうでなければ 0 を返す関数 vowel を switch を使って書け。

正解：アオキケコサソソ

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

解説：case には文字定数 'a' を書く。引用符のない a は変数名と見なされる。

### 問題 57　switch 文(B)　［難］

概要：文字列の母音の個数を switch で数える

文字列 s の中の英小文字の母音の個数を、switch を使って数えて返す関数 countvowel を書け。

正解：イウエカキシスソソセソ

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

## 第15回　2次元配列

まとめの節：第15回 完全編 多次元配列

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`int sum2d(int a[3][4]) {`
- イ　`void rowsum(int a[3][4], int r[3]) {`
- ウ　`int i, j, s = 0;`
- エ　`int i, j;`
- オ　`for(i = 0; i < 3; ++i) {`
- カ　`for(j = 0; j < 4; ++j) {`
- キ　`for(j = 0; j < 3; ++j) {`
- ク　`s = s + a[i][j];`
- ケ　`s = s + a[j][i];`
- コ　`r[i] = 0;`
- サ　`r[i] = r[i] + a[i][j];`
- シ　`return s;`
- ス　`}`

### 問題 58　2次元配列(A)　［中］

概要：2次元配列の全要素の合計を返す

3行4列の int の2次元配列 a を受け取り、全要素の合計を返す関数 sum2d を書け。

正解：アウオカクススシス

ほかの並べ方：アウカオクススシス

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

### 問題 59　2次元配列(B)　［難］

概要：2次元配列の行ごとの合計を求める

3行4列の2次元配列 a の各行の合計を、配列 r の r[0], r[1], r[2] に入れる関数 rowsum を書け。

正解：イエオコカサススス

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

解説：r[i] = 0; は内側のループに入る前（行ごとに1回）に置く。

