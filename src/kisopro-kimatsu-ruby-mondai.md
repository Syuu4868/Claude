期末対策 模擬試験の問題集　Ruby（第1〜10回）
基礎プログラミングおよび演習　期末試験対策（並べ替え問題）

# 期末対策 模擬試験の問題集　Ruby（第1〜10回）

期末試験と同じ「並べ替え」形式の問題を、Ruby（第1〜10回）の範囲から集めたものです。問題ごとに選択肢（ア、イ、ウ…）があり、そこから行を選んで上から順に並べ、プログラムを完成させます。同じ行を何度使ってもよく、使わない行もあります。

正解は選んだ行の記号を上から順に並べたもので書いてあります。正解が複数ある問題は「または」でつないでいます。「ほかの並べ方」は、ページにするときに動かして確かめて足したもので、本番の正解の一覧に入っているかは分かりません。ここに載っていない並べ方でも、正しく動くことがあります。本番の採点では、正解に一致すれば2点、1か所の挿入・削除・変更・隣どうしの入れ替えで正解になる答えなら部分点1点です。［易］［中］［難］は難しさの目安です。

正解のコードはすべて実際に動かして確かめました（Ruby 3.3）。字下げは見やすさのために付けたもので、選択肢の行には字下げがありません。

注意

Ruby ではメソッドの最後に計算した値がそのまま返り値になるため、return を書かない形や、空の else を残した形でも同じ動きになる並べ方がありえます。ここでは教科書と同じく return で返す形を正解にしています。

## 第1回　実数の表示と割り算

まとめの節：第1回 整数と実数の違い、printf

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def show3(x)`
- イ　`def fdiv(a, b)`
- ウ　`def sum01`
- エ　`printf("%.3f\n", x)`
- オ　`printf("%3f\n", x)`
- カ　`printf("%.3d\n", x)`
- キ　`return a.to_f / b`
- ク　`return a / b`
- ケ　`return (a / b).to_f`
- コ　`s = 0.0`
- サ　`10.times do`
- シ　`s = s + 0.1`
- ス　`puts(s)`
- セ　`puts(s == 1.0)`
- ソ　`puts(s = 1.0)`
- タ　`end`

### 問題 1　実数の表示と割り算(A)　［易］

概要：実数を小数点以下3桁で表示する

実数 x を受け取り、小数点以下3桁で表示して改行するメソッド show3 を書け。

正解：アエタ

```ruby
def show3(x)
  printf("%.3f\n", x)
end
```

### 問題 2　実数の表示と割り算(B)　［易］

概要：整数どうしの割り算を実数で返す

整数 a, b（b は 0 でない）を受け取り、a ÷ b を実数で（切り捨てずに）返すメソッド fdiv を書け。

正解：イキタ

```ruby
def fdiv(a, b)
  return a.to_f / b
end
```

解説：a / b は整数どうしの割り算なので切り捨てになる。(a / b).to_f も切り捨てた後で実数にするだけなので 3.0 になる。

### 問題 3　実数の表示と割り算(C)　［中］

概要：0.1 を10回足した値が 1.0 と等しいか調べる

0.0 から始めて 0.1 を10回足した値 s を作り、s を表示したあと、s が 1.0 と等しいかどうか（true か false）を表示するメソッド sum01 を書け。

正解：ウコサシタスセタ

```ruby
def sum01
  s = 0.0
  10.times do
    s = s + 0.1
  end
  puts(s)
  puts(s == 1.0)
end
```

解説：0.1 は2進数で正確に表せないので、10回足しても 1.0 ちょうどにならない（丸め誤差）。比べるのは == で、= は代入。

## 第1回　2次方程式の解

まとめの節：第1回 実数の表現とさまざまな誤差（桁落ち）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def solve1(a, b, c)`
- イ　`def solve2(a, b, c)`
- ウ　`def solve3(a, b, c)`
- エ　`d = b**2 - 4*a*c`
- オ　`d = b**2 + 4*a*c`
- カ　`return (-b + Math.sqrt(d)) / (2*a)`
- キ　`return (-b - Math.sqrt(d)) / (2*a)`
- ク　`return (-b + Math.sqrt(d)) / 2*a`
- ケ　`x = (-b - Math.sqrt(d)) / (2*a)`
- コ　`return c / (a*x)`
- サ　`return c * a / x`
- シ　`end`

### 問題 4　2次方程式の解(A)　［易］

概要：2次方程式の大きい方の解を返す

2次方程式 \(ax^2+bx+c=0\)（\(a>0\)、実数解が2つある）の係数を受け取り、大きい方の解を返すメソッド solve1 を書け。

正解：アエカシ

```ruby
def solve1(a, b, c)
  d = b**2 - 4*a*c
  return (-b + Math.sqrt(d)) / (2*a)
end
```

解説：/ 2*a は (… / 2) * a と計算されるので、分母は (2*a) とかっこでくくる。

### 問題 5　2次方程式の解(B)　［易］

概要：2次方程式の小さい方の解を返す

(A) と同じ条件で、小さい方の解を返すメソッド solve2 を書け。

正解：イエキシ

```ruby
def solve2(a, b, c)
  d = b**2 - 4*a*c
  return (-b - Math.sqrt(d)) / (2*a)
end
```

解説：Ruby ではメソッドの最後の式の値が返り値にもなるが、ここでは教科書と同じく return で返す形を正解にしている。

### 問題 6　2次方程式の解(C)　［難］

概要：桁落ちを起こさずに小さい方の解を返す

\(b>0\) のとき、桁落ちを起こさずに絶対値の小さい方の解を返すメソッド solve3 を書け。まず桁落ちしない方の解 x を求め、解と係数の関係 \(x_1x_2=c/a\) を使うこと。

正解：ウエケコシ

```ruby
def solve3(a, b, c)
  d = b**2 - 4*a*c
  x = (-b - Math.sqrt(d)) / (2*a)
  return c / (a*x)
end
```

解説：b>0 のとき -b + √d は近い数どうしの引き算になり、有効数字が失われる（桁落ち）。-b - √d は同じ符号の足し算なので安全。

## 第1回　面積と体積

まとめの節：第1回 Ruby 言語による記述

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def triarea(w, h)`
- イ　`def heron(a, b, c)`
- ウ　`def cylvol(r, h)`
- エ　`return w * h / 2.0`
- オ　`return w * h / 2`
- カ　`s = (a + b + c) / 2.0`
- キ　`s = (a + b + c) / 2`
- ク　`return Math.sqrt(s * (s-a) * (s-b) * (s-c))`
- ケ　`return Math.sqrt(s * (s-a) * (s-b) * (s-c)) / 2`
- コ　`return 3.14159 * r**2 * h`
- サ　`return 3.14159 * r * 2 * h`
- シ　`end`

### 問題 7　面積と体積(A)　［易］

概要：底辺と高さから三角形の面積を返す

底辺 w と高さ h（整数のこともある）を受け取り、三角形の面積を実数で返すメソッド triarea を書け。

正解：アエシ

```ruby
def triarea(w, h)
  return w * h / 2.0
end
```

### 問題 8　面積と体積(B)　［中］

概要：ヘロンの公式で三角形の面積を返す

3辺の長さ a, b, c（整数のこともある）を受け取り、ヘロンの公式 \(s=\dfrac{a+b+c}{2}\)、\(S=\sqrt{s(s-a)(s-b)(s-c)}\) で三角形の面積を返すメソッド heron を書け。

正解：イカクシ

```ruby
def heron(a, b, c)
  s = (a + b + c) / 2.0
  return Math.sqrt(s * (s-a) * (s-b) * (s-c))
end
```

### 問題 9　面積と体積(C)　［易］

概要：半径と高さから円柱の体積を返す

半径 r と高さ h を受け取り、円周率を 3.14159 として円柱の体積を返すメソッド cylvol を書け。

正解：ウコシ

```ruby
def cylvol(r, h)
  return 3.14159 * r**2 * h
end
```

## 第2回　最大値と最小値

まとめの節：第2回 枝分かれと if 文

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def max2(x, y)`
- イ　`def max3(x, y, z)`
- ウ　`def min2(x, y)`
- エ　`if x > y`
- オ　`if x < y`
- カ　`if x > y && x > z`
- キ　`if x > y || x > z`
- ク　`elsif y > z`
- ケ　`return x`
- コ　`return y`
- サ　`return z`
- シ　`else`
- ス　`end`

### 問題 10　最大値と最小値(A)　［易］

概要：2つの数の大きい方を返す

2つの数 x, y を受け取り、大きい方を返すメソッド max2 を書け。

正解：アエケシコスス　または　アオコシケスス

ほかの並べ方：アエケスコス　または　アオコスケス

```ruby
def max2(x, y)
  if x > y
    return x
  else
    return y
  end
end
```

### 問題 11　最大値と最小値(B)　［中］

概要：3つの数の最大のものを返す

3つの数 x, y, z を受け取り、最も大きいものを返すメソッド max3 を書け。

正解：イカケクコシサスス

ほかの並べ方：イカケクコスサス

```ruby
def max3(x, y, z)
  if x > y && x > z
    return x
  elsif y > z
    return y
  else
    return z
  end
end
```

解説：x が最大なのは「x > y かつ x > z」のとき。|| にすると max3(2, 3, 1) で 2 を返してしまう。

### 問題 12　最大値と最小値(C)　［易］

概要：2つの数の小さい方を返す

2つの数 x, y を受け取り、小さい方を返すメソッド min2 を書け。

正解：ウオケシコスス　または　ウエコシケスス

ほかの並べ方：ウオケスコス　または　ウエコスケス

```ruby
def min2(x, y)
  if x < y
    return x
  else
    return y
  end
end
```

## 第2回　絶対値と符号

まとめの節：第2回 枝分かれと if 文

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def abs1(x)`
- イ　`def sign(x)`
- ウ　`if x < 0`
- エ　`if x > 0`
- オ　`elsif x < 0`
- カ　`elsif x > 0`
- キ　`return -x`
- ク　`return x`
- ケ　`return 1`
- コ　`return -1`
- サ　`return 0`
- シ　`x = -x`
- ス　`else`
- セ　`end`

### 問題 13　絶対値と符号(A)　［易］

概要：絶対値を返す

数 x を受け取り、その絶対値を返すメソッド abs1 を書け。

正解：アウキスクセセ　または　アエクスキセセ　または　アウシセクセ　または　アウキセクセ

ほかの並べ方：アエクセキセ

```ruby
def abs1(x)
  if x < 0
    return -x
  else
    return x
  end
end
```

### 問題 14　絶対値と符号(B)　［易］

概要：正・負・0 を 1・-1・0 で返す

数 x を受け取り、正なら 1、負なら -1、0 なら 0 を返すメソッド sign を書け。

正解：イエケオコスサセセ　または　イウコカケスサセセ

ほかの並べ方：イエケオコセサセ　または　イウコカケセサセ

```ruby
def sign(x)
  if x > 0
    return 1
  elsif x < 0
    return -1
  else
    return 0
  end
end
```

## 第2回　while による繰り返し

まとめの節：第2回 繰り返しと while 文

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def sum1(n)`
- イ　`def fact(n)`
- ウ　`def sumsq(n)`
- エ　`def sumodd(n)`
- オ　`s = 0`
- カ　`s = 1`
- キ　`i = 1`
- ク　`i = 0`
- ケ　`while i <= n do`
- コ　`while i < n do`
- サ　`s = s + i`
- シ　`s = s * i`
- ス　`s = s + i**2`
- セ　`i = i + 1`
- ソ　`i = i + 2`
- タ　`return s`
- チ　`end`

### 問題 15　while による繰り返し(A)　［易］

概要：1 から n までの和を while で求める

正の整数 n を受け取り、1 から n までの和を返すメソッド sum1 を while を使って書け。

正解：アオキケサセチタチ　または　アキオケサセチタチ

```ruby
def sum1(n)
  s = 0
  i = 1
  while i <= n do
    s = s + i
    i = i + 1
  end
  return s
end
```

### 問題 16　while による繰り返し(B)　［易］

概要：n の階乗を while で求める

0 以上の整数 n を受け取り、n の階乗 \(n!\) を返すメソッド fact を while を使って書け（\(0!=1\)）。

正解：イカキケシセチタチ　または　イキカケシセチタチ

```ruby
def fact(n)
  s = 1
  i = 1
  while i <= n do
    s = s * i
    i = i + 1
  end
  return s
end
```

### 問題 17　while による繰り返し(C)　［易］

概要：1 から n までの2乗の和を while で求める

正の整数 n を受け取り、\(1^2+2^2+\cdots+n^2\) を返すメソッド sumsq を while を使って書け。

正解：ウオキケスセチタチ　または　ウキオケスセチタチ

```ruby
def sumsq(n)
  s = 0
  i = 1
  while i <= n do
    s = s + i**2
    i = i + 1
  end
  return s
end
```

### 問題 18　while による繰り返し(D)　［中］

概要：n 以下の正の奇数の和を while で求める

正の整数 n を受け取り、n 以下の正の奇数の和 \(1+3+5+\cdots\) を返すメソッド sumodd を while を使って書け。

正解：エオキケサソチタチ　または　エキオケサソチタチ

```ruby
def sumodd(n)
  s = 0
  i = 1
  while i <= n do
    s = s + i
    i = i + 2
  end
  return s
end
```

## 第2回　計数ループと数値積分

まとめの節：第2回 計数ループ

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def sum2(n)`
- イ　`def sum3(n)`
- ウ　`def integ2(a, b, n)`
- エ　`s = 0`
- オ　`s = 0.0`
- カ　`n.times do |i|`
- キ　`1.step(n) do |i|`
- ク　`1.step(n-1) do |i|`
- ケ　`s = s + i`
- コ　`s = s + (i + 1)`
- サ　`dx = (b - a).to_f / n`
- シ　`dx = (b - a) / n`
- ス　`x = a + i * dx`
- セ　`s = s + x**2 * dx`
- ソ　`return s`
- タ　`end`

### 問題 19　計数ループと数値積分(A)　［易］

概要：1 から n までの和を times で求める

正の整数 n を受け取り、1 から n までの和を返すメソッド sum2 を times を使って書け（times のブロックの i は 0 から始まる）。

正解：アエカコタソタ

```ruby
def sum2(n)
  s = 0
  n.times do |i|
    s = s + (i + 1)
  end
  return s
end
```

### 問題 20　計数ループと数値積分(B)　［易］

概要：1 から n までの和を step で求める

(A) と同じ働きのメソッド sum3 を step を使って書け。

正解：イエキケタソタ

```ruby
def sum3(n)
  s = 0
  1.step(n) do |i|
    s = s + i
  end
  return s
end
```

### 問題 21　計数ループと数値積分(C)　［中］

概要：2乗の関数の積分を長方形近似で求める

区間 [a, b] を n 等分した長方形近似で \(\displaystyle\int_a^b x^2\,dx\) を求めるメソッド integ2 を書け。i 番目の長方形の左端を \(x=a+i\,dx\) とする。a, b, n は整数で渡される。

正解：ウサオカスセタソタ　または　ウオサカスセタソタ　または　ウサエカスセタソタ　または　ウエサカスセタソタ

```ruby
def integ2(a, b, n)
  dx = (b - a).to_f / n
  s = 0.0
  n.times do |i|
    x = a + i * dx
    s = s + x**2 * dx
  end
  return s
end
```

解説：(b - a) / n は整数どうしの割り算で 0 になってしまうので、to_f で実数にしてから割る。

## 第2回　fizzbuzz と倍数

まとめの節：第2回 繰り返しと if の組み合わせ（fizz1）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def fizz2(n)`
- イ　`def sum35(n)`
- ウ　`def count3(n)`
- エ　`1.step(n) do |i|`
- オ　`if i % 15 == 0`
- カ　`if i % 3 == 0`
- キ　`elsif i % 3 == 0`
- ク　`elsif i % 5 == 0`
- ケ　`if i % 3 == 0 || i % 5 == 0`
- コ　`if i % 3 == 0 && i % 5 == 0`
- サ　`puts('fizzbuzz')`
- シ　`puts('fizz')`
- ス　`puts('buzz')`
- セ　`puts(i)`
- ソ　`s = 0`
- タ　`s = s + i`
- チ　`s = s + 1`
- ツ　`return s`
- テ　`else`
- ト　`end`

### 問題 22　fizzbuzz と倍数(A)　［中］

概要：1 から n まで fizzbuzz を表示する

1 から n まで順に、3 と 5 の両方の倍数なら fizzbuzz、3 の倍数なら fizz、5 の倍数なら buzz、それ以外は数そのものを1行ずつ表示するメソッド fizz2 を書け。

正解：アエオサキシクステセトトト　または　アエオサクスキシテセトトト　または　アエコサキシクステセトトト　または　アエコサクスキシテセトトト

```ruby
def fizz2(n)
  1.step(n) do |i|
    if i % 15 == 0
      puts('fizzbuzz')
    elsif i % 3 == 0
      puts('fizz')
    elsif i % 5 == 0
      puts('buzz')
    else
      puts(i)
    end
  end
end
```

解説：15 の倍数の判定を最初に置く。fizz の判定を先にすると 15 でも fizz と表示されて終わってしまう。

### 問題 23　fizzbuzz と倍数(B)　［易］

概要：3 または 5 の倍数の和を返す

n 以下の正の整数のうち、3 の倍数または 5 の倍数であるものの和を返すメソッド sum35 を書け。

正解：イソエケタトトツト

```ruby
def sum35(n)
  s = 0
  1.step(n) do |i|
    if i % 3 == 0 || i % 5 == 0
      s = s + i
    end
  end
  return s
end
```

### 問題 24　fizzbuzz と倍数(C)　［易］

概要：3 の倍数の個数を返す

n 以下の正の整数のうち、3 の倍数の個数を返すメソッド count3 を書け。

正解：ウソエカチトトツト

```ruby
def count3(n)
  s = 0
  1.step(n) do |i|
    if i % 3 == 0
      s = s + 1
    end
  end
  return s
end
```

## 第3回　入れ子のループ

まとめの節：第3回 制御構造の組み合わせ（2重ループ）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def triangle(n)`
- イ　`def rect(m, n)`
- ウ　`def kuku`
- エ　`n.times do |i|`
- オ　`m.times do |i|`
- カ　`n.times do |j|`
- キ　`(i + 1).times do |j|`
- ク　`i.times do |j|`
- ケ　`1.step(9) do |i|`
- コ　`1.step(9) do |j|`
- サ　`print('*')`
- シ　`printf('%3d', i * j)`
- ス　`puts`
- セ　`end`

### 問題 25　入れ子のループ(A)　［中］

概要：* を1個、2個、…と並べて三角形を表示する

正の整数 n を受け取り、1行目に * を1個、2行目に2個、…、n 行目に n 個表示するメソッド triangle を書け。

正解：アエキサセスセセ

```ruby
def triangle(n)
  n.times do |i|
    (i + 1).times do |j|
      print('*')
    end
    puts
  end
end
```

解説：i は 0 から始まるので、i 行目（0 から数えて）に並べる個数は i + 1 個。

### 問題 26　入れ子のループ(B)　［易］

概要：* を m 行 n 列に並べて長方形を表示する

m 行 n 列に * を並べた長方形を表示するメソッド rect を書け。

正解：イオカサセスセセ

```ruby
def rect(m, n)
  m.times do |i|
    n.times do |j|
      print('*')
    end
    puts
  end
end
```

### 問題 27　入れ子のループ(C)　［中］

概要：九九の表を3文字幅で表示する

九九の表（9行、各行に i×1 から i×9 までを3文字幅で）を表示するメソッド kuku を書け。

正解：ウケコシセスセセ　または　ウコケシセスセセ

```ruby
def kuku
  1.step(9) do |i|
    1.step(9) do |j|
      printf('%3d', i * j)
    end
    puts
  end
end
```

## 第3回　配列を参照するプログラム

まとめの節：第3回 配列の参照（合計・最大値の定石）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def examine(a)`
- イ　`end`
- ウ　`a.each_index do |i|`
- エ　`if a[i] < m`
- オ　`if a[i] > m`
- カ　`if m == a[0]`
- キ　`if m != a[0]`
- ク　`m = a[0]`
- ケ　`m = a[i]`
- コ　`m = 0.0`
- サ　`m = m + a[i]`
- シ　`m = m + a[i]**2`
- ス　`m = m + (1.0/a[i])`
- セ　`m = m / a.length`
- ソ　`return m`

### 問題 28　配列を参照するプログラム(A)　［易］

概要：配列の値の合計を返す

0でない実数値のみから成る配列を受け取り、値の合計を返すメソッドexamineを書け。配列は空ではないとしてよい。

正解：アコウサイソイ

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + a[i]
  end
  return m
end
```

### 問題 29　配列を参照するプログラム(B)　［易］

概要：配列の値の平均を返す

0でない実数値のみから成る配列を受け取り、値の平均を返すメソッドexamineを書け。配列は空ではないとしてよい。

正解：アコウサイセソイ

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + a[i]
  end
  m = m / a.length
  return m
end
```

### 問題 30　配列を参照するプログラム(C)　［中］

概要：配列の最大値を返す

0でない実数値のみから成る配列を受け取り、最大値を返すメソッドexamineを書け。配列は空ではないとしてよい。

正解：アクウオケイイソイ

```ruby
def examine(a)
  m = a[0]
  a.each_index do |i|
    if a[i] > m
      m = a[i]
    end
  end
  return m
end
```

解説：m の初期値を 0.0 にすると、全部が負の配列で 0.0 を返してしまう。最初の要素 a[0] から始める。

### 問題 31　配列を参照するプログラム(D)　［中］

概要：配列の最小値を返す

0でない実数値のみから成る配列を受け取り、最小値を返すメソッドexamineを書け。配列は空ではないとしてよい。

正解：アクウエケイイソイ

```ruby
def examine(a)
  m = a[0]
  a.each_index do |i|
    if a[i] < m
      m = a[i]
    end
  end
  return m
end
```

### 問題 32　配列を参照するプログラム(E)　［易］

概要：配列の値の2乗の合計を返す

0でない実数値のみから成る配列を受け取り、値の2乗の合計を返すメソッドexamineを書け。配列は空ではないとしてよい。

正解：アコウシイソイ

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + a[i]**2
  end
  return m
end
```

### 問題 33　配列を参照するプログラム(F)　［易］

概要：配列の値の逆数の合計を返す

0でない実数値のみから成る配列を受け取り、値の逆数の合計を返すメソッドexamineを書け。配列は空ではないとしてよい。

正解：アコウスイソイ

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + (1.0/a[i])
  end
  return m
end
```

## 第3回　最大値の位置と探索

まとめの節：第3回 配列の参照（最大値の位置、探索）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def maxpos(a)`
- イ　`def lastmaxpos(a)`
- ウ　`def search(a, x)`
- エ　`def count(a, x)`
- オ　`k = 0`
- カ　`c = 0`
- キ　`a.each_index do |i|`
- ク　`if a[i] > a[k]`
- ケ　`if a[i] >= a[k]`
- コ　`if a[i] == x`
- サ　`k = i`
- シ　`c = c + 1`
- ス　`return i`
- セ　`return k`
- ソ　`return c`
- タ　`return -1`
- チ　`end`

### 問題 34　最大値の位置と探索(A)　［中］

概要：最大値が最初に現れる位置を返す

空でない数の配列を受け取り、最大値が入っている位置（添字）を返すメソッド maxpos を書け。最大値が複数あるときは最初の位置を返す。

正解：アオキクサチチセチ

```ruby
def maxpos(a)
  k = 0
  a.each_index do |i|
    if a[i] > a[k]
      k = i
    end
  end
  return k
end
```

### 問題 35　最大値の位置と探索(B)　［中］

概要：最大値が最後に現れる位置を返す

(A) と同じだが、最大値が複数あるときは最後の位置を返すメソッド lastmaxpos を書け。

正解：イオキケサチチセチ

```ruby
def lastmaxpos(a)
  k = 0
  a.each_index do |i|
    if a[i] >= a[k]
      k = i
    end
  end
  return k
end
```

解説：等しいときも位置を更新する（>=）と、後ろの位置が残る。

### 問題 36　最大値の位置と探索(C)　［中］

概要：値 x が最初に現れる位置を返す（なければ -1）

配列 a と値 x を受け取り、x が最初に現れる位置を返し、x がなければ -1 を返すメソッド search を書け。

正解：ウキコスチチタチ

```ruby
def search(a, x)
  a.each_index do |i|
    if a[i] == x
      return i
    end
  end
  return -1
end
```

解説：return -1 をループの中に書くと、最初の要素が違っただけで -1 を返してしまう。全部調べ終わってから返す。

### 問題 37　最大値の位置と探索(D)　［易］

概要：値 x が配列にいくつあるかを返す

配列 a と値 x を受け取り、a の中に x がいくつあるかを返すメソッド count を書け。

正解：エカキコシチチソチ

```ruby
def count(a, x)
  c = 0
  a.each_index do |i|
    if a[i] == x
      c = c + 1
    end
  end
  return c
end
```

## 第3回　素数と約数

まとめの節：第3回 制御構造の組み合わせ（素数判定）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def isprime(n)`
- イ　`def divcount(n)`
- ウ　`def divsum(n)`
- エ　`def primecount(n)`
- オ　`if n < 2`
- カ　`2.step(n-1) do |i|`
- キ　`1.step(n) do |i|`
- ク　`if n % i == 0`
- ケ　`if i % n == 0`
- コ　`if isprime(i)`
- サ　`c = 0`
- シ　`c = c + 1`
- ス　`c = c + i`
- セ　`return false`
- ソ　`return true`
- タ　`return c`
- チ　`end`

### 問題 38　素数と約数(A)　［中］

概要：素数かどうかを true / false で返す

正の整数 n を受け取り、素数なら true、そうでなければ false を返すメソッド isprime を書け（1 は素数ではない）。

正解：アオセチカクセチチソチ

```ruby
def isprime(n)
  if n < 2
    return false
  end
  2.step(n-1) do |i|
    if n % i == 0
      return false
    end
  end
  return true
end
```

### 問題 39　素数と約数(B)　［易］

概要：約数の個数を返す

正の整数 n を受け取り、n の約数の個数を返すメソッド divcount を書け。

正解：イサキクシチチタチ

```ruby
def divcount(n)
  c = 0
  1.step(n) do |i|
    if n % i == 0
      c = c + 1
    end
  end
  return c
end
```

### 問題 40　素数と約数(C)　［易］

概要：約数の和を返す

正の整数 n を受け取り、n の約数の和を返すメソッド divsum を書け。

正解：ウサキクスチチタチ

```ruby
def divsum(n)
  c = 0
  1.step(n) do |i|
    if n % i == 0
      c = c + i
    end
  end
  return c
end
```

### 問題 41　素数と約数(D)　［中］

概要：n 以下の素数の個数を返す

(A) の isprime はできているものとする。正の整数 n を受け取り、n 以下の素数の個数を返すメソッド primecount を書け。

正解：エサキコシチチタチ

```ruby
def primecount(n)
  c = 0
  1.step(n) do |i|
    if isprime(i)
      c = c + 1
    end
  end
  return c
end
```

## 第3回　配列を作る

まとめの節：第3回 配列の生成

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def ones(n)`
- イ　`def squares(n)`
- ウ　`def alt01(n)`
- エ　`def alt10(n)`
- オ　`a = Array.new(n, 1)`
- カ　`a = Array.new(n, 0)`
- キ　`a = Array.new(n) do |i| i**2 end`
- ク　`a = Array.new(n) do |i| i*2 end`
- ケ　`1.step(n-1, 2) do |i|`
- コ　`0.step(n-1, 2) do |i|`
- サ　`a[i] = 1`
- シ　`return a`
- ス　`end`

### 問題 42　配列を作る(A)　［易］

概要：1 が n 個並んだ配列を作る

正の整数 n を受け取り、1 が n 個並んだ配列を返すメソッド ones を書け。

正解：アオシス

```ruby
def ones(n)
  a = Array.new(n, 1)
  return a
end
```

### 問題 43　配列を作る(B)　［易］

概要：i 番目が i の2乗の配列を作る

正の整数 n を受け取り、[0, 1, 4, 9, …]（i 番目が i の2乗）の n 要素の配列を返すメソッド squares を書け。

正解：イキシス

```ruby
def squares(n)
  a = Array.new(n) do |i| i**2 end
  return a
end
```

### 問題 44　配列を作る(C)　［中］

概要：0, 1, 0, 1, … と交互に並ぶ配列を作る

正の整数 n を受け取り、0, 1, 0, 1, … と交互に並んだ n 要素の配列を返すメソッド alt01 を書け。

正解：ウカケサスシス

```ruby
def alt01(n)
  a = Array.new(n, 0)
  1.step(n-1, 2) do |i|
    a[i] = 1
  end
  return a
end
```

### 問題 45　配列を作る(D)　［中］

概要：1, 0, 1, 0, … と交互に並ぶ配列を作る

正の整数 n を受け取り、1, 0, 1, 0, … と交互に並んだ n 要素の配列を返すメソッド alt10 を書け。

正解：エカコサスシス

```ruby
def alt10(n)
  a = Array.new(n, 0)
  0.step(n-1, 2) do |i|
    a[i] = 1
  end
  return a
end
```

## 第4回　配列を書き換えるメソッド

まとめの節：第4回 手続き/関数と副作用

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def double(a)`
- イ　`def absarray(a)`
- ウ　`def reverse(a)`
- エ　`def squares2(a)`
- オ　`a.each_index do |i|`
- カ　`n = a.length`
- キ　`(n / 2).times do |i|`
- ク　`n.times do |i|`
- ケ　`a[i] = a[i] * 2`
- コ　`b = a[i] * 2`
- サ　`if a[i] < 0`
- シ　`a[i] = -a[i]`
- ス　`x = a[i]`
- セ　`a[i] = a[n-1-i]`
- ソ　`a[n-1-i] = x`
- タ　`b = Array.new(a.length)`
- チ　`b[i] = a[i]**2`
- ツ　`return b`
- テ　`end`

### 問題 46　配列を書き換えるメソッド(A)　［易］

概要：配列の全要素を2倍に書き換える

数の配列を受け取り、全要素を2倍に書き換えるメソッド double を書け（返り値は使わない）。

正解：アオケテテ

```ruby
def double(a)
  a.each_index do |i|
    a[i] = a[i] * 2
  end
end
```

### 問題 47　配列を書き換えるメソッド(B)　［易］

概要：配列の負の要素を正に書き換える

数の配列を受け取り、負の要素をすべて符号を変えて正にする（配列を書き換える）メソッド absarray を書け。

正解：イオサシテテテ

```ruby
def absarray(a)
  a.each_index do |i|
    if a[i] < 0
      a[i] = -a[i]
    end
  end
end
```

### 問題 48　配列を書き換えるメソッド(C)　［難］

概要：配列の並びを逆順に書き換える

配列を受け取り、要素の並びを逆順に書き換えるメソッド reverse を書け。

正解：ウカキスセソテテ

```ruby
def reverse(a)
  n = a.length
  (n / 2).times do |i|
    x = a[i]
    a[i] = a[n-1-i]
    a[n-1-i] = x
  end
end
```

解説：入れ替えは半分（n / 2 回）だけ行う。n 回行うと2回入れ替わって元に戻る。

### 問題 49　配列を書き換えるメソッド(D)　［中］

概要：元の配列を変えずに2乗の配列を返す

数の配列 a を受け取り、a は書き換えずに、各要素を2乗した新しい配列を返すメソッド squares2 を書け。

正解：エタオチテツテ

```ruby
def squares2(a)
  b = Array.new(a.length)
  a.each_index do |i|
    b[i] = a[i]**2
  end
  return b
end
```

## 第4回　再帰呼び出し

まとめの節：第4回 再帰呼び出し

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def fact(n)`
- イ　`def fib(n)`
- ウ　`def sum_r(n)`
- エ　`def power(x, n)`
- オ　`def gcd(x, y)`
- カ　`if n == 0`
- キ　`if n <= 1`
- ク　`if y == 0`
- ケ　`return 1`
- コ　`return 0`
- サ　`return x`
- シ　`else`
- ス　`return n * fact(n-1)`
- セ　`return n * fact(n)`
- ソ　`return fib(n-1) + fib(n-2)`
- タ　`return n + sum_r(n-1)`
- チ　`return x * power(x, n-1)`
- ツ　`return gcd(y, x % y)`
- テ　`return gcd(x % y, y)`
- ト　`end`

### 問題 50　再帰呼び出し(A)　［易］

概要：n の階乗を再帰で返す

0 以上の整数 n を受け取り、n の階乗を再帰で計算して返すメソッド fact を書け（\(0!=1\)）。

正解：アカケシストト　または　アキケシストト

ほかの並べ方：アカケトスト　または　アキケトスト

```ruby
def fact(n)
  if n == 0
    return 1
  else
    return n * fact(n-1)
  end
end
```

### 問題 51　再帰呼び出し(B)　［易］

概要：フィボナッチ数を再帰で返す

教科書と同じく fib(0) = fib(1) = 1、fib(n) = fib(n-1) + fib(n-2) で定めるフィボナッチ数を再帰で返すメソッド fib を書け。

正解：イキケシソトト

ほかの並べ方：イキケトソト

```ruby
def fib(n)
  if n <= 1
    return 1
  else
    return fib(n-1) + fib(n-2)
  end
end
```

### 問題 52　再帰呼び出し(C)　［易］

概要：0 から n までの和を再帰で返す

0 以上の整数 n を受け取り、0 から n までの和を再帰で返すメソッド sum_r を書け。

正解：ウカコシタトト

ほかの並べ方：ウカコトタト

```ruby
def sum_r(n)
  if n == 0
    return 0
  else
    return n + sum_r(n-1)
  end
end
```

### 問題 53　再帰呼び出し(D)　［易］

概要：x の n 乗を再帰で返す

数 x と 0 以上の整数 n を受け取り、\(x^n\) を再帰で返すメソッド power を書け。

正解：エカケシチトト

ほかの並べ方：エカケトチト

```ruby
def power(x, n)
  if n == 0
    return 1
  else
    return x * power(x, n-1)
  end
end
```

### 問題 54　再帰呼び出し(E)　［中］

概要：最大公約数を互除法の再帰で返す

正の整数 x, y を受け取り、ユークリッドの互除法（y が 0 なら x、そうでなければ gcd(y, x を y で割った余り)）で最大公約数を返すメソッド gcd を書け。

正解：オクサシツトト

ほかの並べ方：オクサトツト

```ruby
def gcd(x, y)
  if y == 0
    return x
  else
    return gcd(y, x % y)
  end
end
```

## 第4回　広域変数と副作用

まとめの節：第4回 手続き/関数と副作用（広域変数）

与えられるコード（問題の前提として最初から書かれている）

```ruby
$x = 0
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def sum(v)`
- イ　`def dec(v)`
- ウ　`def reset`
- エ　`$x = $x + v`
- オ　`$x = $x - v`
- カ　`x = x + v`
- キ　`$x = 0`
- ク　`return $x`
- ケ　`end`

### 問題 55　広域変数と副作用(A)　［易］

概要：広域変数 $x に v を加えて返す

広域変数 $x に値 v を加え、加えた後の $x を返すメソッド sum を書け（$x は最初に 0 にしてある）。

正解：アエクケ

```ruby
def sum(v)
  $x = $x + v
  return $x
end
```

解説：$ が付かない x はメソッドの中だけの局所変数になり、呼び出しの間で値が残らない。

### 問題 56　広域変数と副作用(B)　［易］

概要：広域変数 $x から v を引いて返す

広域変数 $x から値 v を引き、引いた後の $x を返すメソッド dec を書け。

正解：イオクケ

```ruby
def dec(v)
  $x = $x - v
  return $x
end
```

### 問題 57　広域変数と副作用(C)　［易］

概要：広域変数 $x を 0 に戻す

広域変数 $x を 0 に戻すメソッド reset を書け。

正解：ウキケ

```ruby
def reset
  $x = 0
end
```

## 第5・6回　2次元配列

まとめの節：第5回 2次元配列の生成

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def zeros2(m, n)`
- イ　`def kuku2`
- ウ　`def sum2d(a)`
- エ　`a = Array.new(m) do Array.new(n, 0) end`
- オ　`a = Array.new(m, Array.new(n, 0))`
- カ　`a = Array.new(9) do Array.new(9, 0) end`
- キ　`9.times do |i|`
- ク　`9.times do |j|`
- ケ　`a[i][j] = (i + 1) * (j + 1)`
- コ　`a[i][j] = i * j`
- サ　`s = 0`
- シ　`a.each_index do |i|`
- ス　`a[i].each_index do |j|`
- セ　`s = s + a[i][j]`
- ソ　`return a`
- タ　`return s`
- チ　`end`

### 問題 58　2次元配列(A)　［中］

概要：全要素が 0 の2次元配列を作る

m 行 n 列で全要素が 0 の2次元配列を返すメソッド zeros2 を書け。どこか1つの要素を書き換えても、ほかの行は変わらないようにすること。

正解：アエソチ

```ruby
def zeros2(m, n)
  a = Array.new(m) do Array.new(n, 0) end
  return a
end
```

解説：Array.new(m, Array.new(n, 0)) は同じ1本の行を m 回使い回すので、1か所書き換えると全部の行が変わる。

### 問題 59　2次元配列(B)　［中］

概要：九九の表が入った2次元配列を作る

9 行 9 列の2次元配列で、a[i][j] に (i+1)×(j+1) が入ったもの（九九の表）を返すメソッド kuku2 を書け。

正解：イカキクケチチソチ

ほかの並べ方：イカクキケチチソチ

```ruby
def kuku2
  a = Array.new(9) do Array.new(9, 0) end
  9.times do |i|
    9.times do |j|
      a[i][j] = (i + 1) * (j + 1)
    end
  end
  return a
end
```

### 問題 60　2次元配列(C)　［中］

概要：2次元配列の全要素の合計を返す

数の2次元配列を受け取り、全要素の合計を返すメソッド sum2d を書け（行ごとに長さが違ってもよい）。

正解：ウサシスセチチタチ

```ruby
def sum2d(a)
  s = 0
  a.each_index do |i|
    a[i].each_index do |j|
      s = s + a[i][j]
    end
  end
  return s
end
```

## 第5・6回　レコード型

まとめの節：第5回 レコード型の利用

与えられるコード（問題の前提として最初から書かれている）

```ruby
Pixel = Struct.new(:r, :g, :b)
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def bright(p)`
- イ　`def gray(p)`
- ウ　`def white`
- エ　`return (p.r + p.g + p.b) / 3.0`
- オ　`return (p.r + p.g + p.b) / 3`
- カ　`v = (p.r + p.g + p.b) / 3`
- キ　`p.r = v`
- ク　`p.g = v`
- ケ　`p.b = v`
- コ　`return Pixel.new(255, 255, 255)`
- サ　`return Pixel(255, 255, 255)`
- シ　`end`

### 問題 61　レコード型(A)　［易］

概要：Pixel の明るさ（3色の平均）を返す

Pixel を受け取り、r, g, b の平均を実数で返すメソッド bright を書け。

正解：アエシ

```ruby
def bright(p)
  return (p.r + p.g + p.b) / 3.0
end
```

### 問題 62　レコード型(B)　［中］

概要：Pixel を灰色に書き換える

Pixel を受け取り、r, g, b をすべてその平均（整数に切り捨て）に書き換えるメソッド gray を書け。

正解：イカキクケシ　または　イカキケクシ　または　イカクキケシ　または　イカクケキシ　または　イカケキクシ　または　イカケクキシ

```ruby
def gray(p)
  v = (p.r + p.g + p.b) / 3
  p.r = v
  p.g = v
  p.b = v
end
```

解説：p.r = v の3行はどの順でもよい。平均を先に v にしまっておかないと、p.r を書き換えた後の値で平均を計算してしまう。

### 問題 63　レコード型(C)　［易］

概要：白い Pixel を作って返す

白（r, g, b がすべて 255）の Pixel を作って返すメソッド white を書け。

正解：ウコシ

```ruby
def white
  return Pixel.new(255, 255, 255)
end
```

## 第5・6回　図形の内側の条件

まとめの節：第5回 計算により図形を塗りつぶす

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def incircle(x, y, x0, y0, rad)`
- イ　`def inrect(x, y, x0, y0, w, h)`
- ウ　`def indonut(x, y, x0, y0, r1, r2)`
- エ　`return (x-x0)**2 + (y-y0)**2 <= rad**2`
- オ　`return (x-x0)**2 + (y-y0)**2 <= rad`
- カ　`return x0 <= x && x <= x0 + w && y0 <= y && y <= y0 + h`
- キ　`return x0 <= x || x <= x0 + w || y0 <= y || y <= y0 + h`
- ク　`d = (x-x0)**2 + (y-y0)**2`
- ケ　`return r1**2 <= d && d <= r2**2`
- コ　`return r1 <= d && d <= r2`
- サ　`end`

### 問題 64　図形の内側の条件(A)　［易］

概要：点が円の内側にあるか調べる

点 (x, y) が中心 (x0, y0)、半径 rad の円の内側（周上を含む）にあれば true を返すメソッド incircle を書け。

正解：アエサ

```ruby
def incircle(x, y, x0, y0, rad)
  return (x-x0)**2 + (y-y0)**2 <= rad**2
end
```

### 問題 65　図形の内側の条件(B)　［易］

概要：点が長方形の内側にあるか調べる

点 (x, y) が左上 (x0, y0)、幅 w、高さ h の長方形の内側（辺上を含む）にあれば true を返すメソッド inrect を書け。

正解：イカサ

```ruby
def inrect(x, y, x0, y0, w, h)
  return x0 <= x && x <= x0 + w && y0 <= y && y <= y0 + h
end
```

解説：Ruby では 0 < x < 10 のようには書けないので、&& で条件をつなぐ。

### 問題 66　図形の内側の条件(C)　［中］

概要：点がドーナツ形の上にあるか調べる

点 (x, y) が中心 (x0, y0)、内側の半径 r1、外側の半径 r2 のドーナツ形（境界を含む）の上にあれば true を返すメソッド indonut を書け。

正解：ウクケサ

```ruby
def indonut(x, y, x0, y0, r1, r2)
  d = (x-x0)**2 + (y-y0)**2
  return r1**2 <= d && d <= r2**2
end
```

## 第5・6回　図形を塗るメソッド

まとめの節：第5回 計算により図形を塗りつぶす（2重ループ）

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def fillcircle(x0, y0, rad, r, g, b)`
- イ　`def fillrect(x0, y0, w, h, r, g, b)`
- ウ　`200.times do |y|`
- エ　`300.times do |x|`
- オ　`if (x-x0)**2 + (y-y0)**2 <= rad**2`
- カ　`if x0 <= x && x <= x0 + w && y0 <= y && y <= y0 + h`
- キ　`pset(x, y, r, g, b)`
- ク　`pset(y, x, r, g, b)`
- ケ　`end`

### 問題 67　図形を塗るメソッド(A)　［中］

概要：画像に円を塗る

幅 300、高さ 200 の画像の全画素を調べ、中心 (x0, y0)、半径 rad の円の内側の点を pset(x, y, r, g, b) で塗るメソッド fillcircle を書け。

正解：アウエオキケケケケ　または　アエウオキケケケケ

```ruby
def fillcircle(x0, y0, rad, r, g, b)
  200.times do |y|
    300.times do |x|
      if (x-x0)**2 + (y-y0)**2 <= rad**2
        pset(x, y, r, g, b)
      end
    end
  end
end
```

解説：y のループと x のループはどちらを外側にしてもよい。

### 問題 68　図形を塗るメソッド(B)　［中］

概要：画像に長方形を塗る

同じ画像で、左上 (x0, y0)、幅 w、高さ h の長方形（辺上を含む）を塗るメソッド fillrect を書け。

正解：イウエカキケケケケ　または　イエウカキケケケケ

```ruby
def fillrect(x0, y0, w, h, r, g, b)
  200.times do |y|
    300.times do |x|
      if x0 <= x && x <= x0 + w && y0 <= y && y <= y0 + h
        pset(x, y, r, g, b)
      end
    end
  end
end
```

## 第5・6回　凸多角形の内側の判定

まとめの節：第6回 三角形や凸多角形を塗る

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def oprod(a, b, c, d)`
- イ　`def isinside(x, y, ax, ay)`
- ウ　`return a*d - b*c`
- エ　`return a*c - b*d`
- オ　`(ax.length-1).times do |i|`
- カ　`ax.length.times do |i|`
- キ　`if oprod(ax[i+1]-ax[i], ay[i+1]-ay[i], x-ax[i], y-ay[i]) < 0`
- ク　`if oprod(ax[i+1]-ax[i], ay[i+1]-ay[i], x-ax[i], y-ay[i]) > 0`
- ケ　`return false`
- コ　`return true`
- サ　`end`

### 問題 69　凸多角形の内側の判定(A)　［易］

概要：2つのベクトルの外積を返す

2つのベクトル (a, b) と (c, d) の外積 \(ad-bc\) を返すメソッド oprod を書け。

正解：アウサ

```ruby
def oprod(a, b, c, d)
  return a*d - b*c
end
```

### 問題 70　凸多角形の内側の判定(B)　［難］

概要：点が凸多角形の内側にあるか調べる

oprod はできているものとする。凸多角形の頂点の X 座標の配列 ax、Y 座標の配列 ay（左回りで、最後に最初の点をもう一度入れてある）を受け取り、点 (x, y) がどれかの辺の右側（外積が負）にあれば false、そうでなければ true を返すメソッド isinside を書け。

正解：イオキケササコサ

```ruby
def isinside(x, y, ax, ay)
  (ax.length-1).times do |i|
    if oprod(ax[i+1]-ax[i], ay[i+1]-ay[i], x-ax[i], y-ay[i]) < 0
      return false
    end
  end
  return true
end
```

解説：辺は ax.length-1 本（最後に最初の点を重ねて入れてあるため）。ax.length 回まわすと ax[i+1] が配列の外になる。

## 第7回　交換とバブルソート

まとめの節：第7回 基本的な整列アルゴリズム: バブルソート

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def swap(a, i, j)`
- イ　`def bubblesort(a)`
- ウ　`def bubblesort2(a)`
- エ　`x = a[i]`
- オ　`a[i] = a[j]`
- カ　`a[j] = x`
- キ　`a[j] = a[i]`
- ク　`done = false`
- ケ　`done = true`
- コ　`while !done do`
- サ　`while done do`
- シ　`0.step(a.length-2) do |i|`
- ス　`0.step(a.length-1) do |i|`
- セ　`if a[i] > a[i+1]`
- ソ　`if a[i] < a[i+1]`
- タ　`swap(a, i, i+1)`
- チ　`end`

### 問題 71　交換とバブルソート(A)　［易］

概要：配列の i 番目と j 番目を入れ替える

配列 a の i 番目と j 番目の要素を入れ替えるメソッド swap を書け。

正解：アエオカチ

```ruby
def swap(a, i, j)
  x = a[i]
  a[i] = a[j]
  a[j] = x
end
```

解説：a[i] = a[j] の直後に a[j] = a[i] とすると、a[i] の元の値はもう消えている。いったん x にしまう。

### 問題 72　交換とバブルソート(B)　［難］

概要：バブルソートで小さい順に並べる

swap はできているものとする。配列 a をバブルソートで小さい順に並べるメソッド bubblesort を書け（交換が1回も起きなくなったら終わる）。

正解：イクコケシセタクチチチチ　または　イクコケシセクタチチチチ

```ruby
def bubblesort(a)
  done = false
  while !done do
    done = true
    0.step(a.length-2) do |i|
      if a[i] > a[i+1]
        swap(a, i, i+1)
        done = false
      end
    end
  end
end
```

解説：隣どうし a[i] と a[i+1] を比べるので、i は a.length-2 まで。a.length-1 までにすると a[i+1] が配列の外（nil）になる。

### 問題 73　交換とバブルソート(C)　［難］

概要：バブルソートで大きい順に並べる

(B) と同じだが、大きい順に並べるメソッド bubblesort2 を書け。

正解：ウクコケシソタクチチチチ　または　ウクコケシソクタチチチチ

```ruby
def bubblesort2(a)
  done = false
  while !done do
    done = true
    0.step(a.length-2) do |i|
      if a[i] < a[i+1]
        swap(a, i, i+1)
        done = false
      end
    end
  end
end
```

## 第7回　選択ソートと挿入ソート

まとめの節：第7回 選択ソート／完全編 挿入ソート

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def arrayminrange(a, i, j)`
- イ　`def selectionsort(a)`
- ウ　`def shiftlarger(a, i, x)`
- エ　`def insertionsort(a)`
- オ　`p = i`
- カ　`min = a[p]`
- キ　`i.step(j) do |k|`
- ク　`if min > a[k]`
- ケ　`if min < a[k]`
- コ　`p = k`
- サ　`min = a[k]`
- シ　`return p`
- ス　`0.step(a.length-2) do |i|`
- セ　`1.step(a.length-1) do |i|`
- ソ　`k = arrayminrange(a, i, a.length-1)`
- タ　`swap(a, i, k)`
- チ　`while i > 0 && a[i-1] > x do`
- ツ　`while i > 0 && a[i-1] < x do`
- テ　`a[i] = a[i-1]`
- ト　`i = i - 1`
- ナ　`return i`
- ニ　`x = a[i]`
- ヌ　`k = shiftlarger(a, i, x)`
- ネ　`a[k] = x`
- ノ　`end`

### 問題 74　選択ソートと挿入ソート(A)　［中］

概要：i 番目から j 番目までの最小値の位置を返す

配列 a の i 番目から j 番目までの範囲で、最小値がある位置を返すメソッド arrayminrange を書け。

正解：アオカキクコサノノシノ　または　アオカキクサコノノシノ　または　アオカキクコカノノシノ

ほかの並べ方：アオキカクコノノシノ

```ruby
def arrayminrange(a, i, j)
  p = i
  min = a[p]
  i.step(j) do |k|
    if min > a[k]
      p = k
      min = a[k]
    end
  end
  return p
end
```

### 問題 75　選択ソートと挿入ソート(B)　［中］

概要：選択ソートで小さい順に並べる

swap と arrayminrange はできているものとする。配列 a を選択ソートで小さい順に並べるメソッド selectionsort を書け。

正解：イスソタノノ

```ruby
def selectionsort(a)
  0.step(a.length-2) do |i|
    k = arrayminrange(a, i, a.length-1)
    swap(a, i, k)
  end
end
```

### 問題 76　選択ソートと挿入ソート(C)　［難］

概要：x より大きい要素を後ろへずらす（挿入ソートの部品）

配列 a の位置 i が空いているものとして、位置 i より前にある x より大きい要素を1つずつ後ろへずらし、最後に空いた位置を返すメソッド shiftlarger を書け（完全編 演習4a）。

正解：ウチテトノナノ

```ruby
def shiftlarger(a, i, x)
  while i > 0 && a[i-1] > x do
    a[i] = a[i-1]
    i = i - 1
  end
  return i
end
```

### 問題 77　選択ソートと挿入ソート(D)　［中］

概要：挿入ソートで小さい順に並べる

shiftlarger はできているものとする。配列 a を挿入ソートで小さい順に並べるメソッド insertionsort を書け（完全編 演習4b）。

正解：エセニヌネノノ

```ruby
def insertionsort(a)
  1.step(a.length-1) do |i|
    x = a[i]
    k = shiftlarger(a, i, x)
    a[k] = x
  end
end
```

解説：x = a[i] を先に取っておく。shiftlarger で a[i] は上書きされるため。

## 第7回　マージソート

まとめの節：第7回 より高速な整列アルゴリズム: マージソート

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def merge(a1, i1, j1, a2, i2, j2)`
- イ　`def mergesort(a, i = 0, j = a.length-1)`
- ウ　`b = []`
- エ　`while i1 <= j1 || i2 <= j2 do`
- オ　`while i1 <= j1 && i2 <= j2 do`
- カ　`if i1 > j1`
- キ　`elsif i2 > j2`
- ク　`elsif a1[i1] > a2[i2]`
- ケ　`b.push(a2[i2])`
- コ　`b.push(a1[i1])`
- サ　`i1 = i1 + 1`
- シ　`i2 = i2 + 1`
- ス　`else`
- セ　`return b`
- ソ　`if i < j`
- タ　`k = (i + j) / 2`
- チ　`mergesort(a, i, k)`
- ツ　`mergesort(a, k+1, j)`
- テ　`mergesort(a, k, j)`
- ト　`b = merge(a, i, k, a, k+1, j)`
- ナ　`b.length.times do |m|`
- ニ　`a[i+m] = b[m]`
- ヌ　`a[m] = b[m]`
- ネ　`end`

### 問題 78　マージソート(A)　［難］

概要：整列済みの2つの範囲を1つに合わせる

整列済みの範囲 a1[i1..j1] と a2[i2..j2] を受け取り、2つを合わせて小さい順に並べた新しい配列を返すメソッド merge を書け。

正解：アウエカケシキコサクケシスコサネネセネ

```ruby
def merge(a1, i1, j1, a2, i2, j2)
  b = []
  while i1 <= j1 || i2 <= j2 do
    if i1 > j1
      b.push(a2[i2])
      i2 = i2 + 1
    elsif i2 > j2
      b.push(a1[i1])
      i1 = i1 + 1
    elsif a1[i1] > a2[i2]
      b.push(a2[i2])
      i2 = i2 + 1
    else
      b.push(a1[i1])
      i1 = i1 + 1
    end
  end
  return b
end
```

解説：どちらかの列が残っている間（||）繰り返す。&& にすると、片方がなくなった時点で残りを取りこぼす。

### 問題 79　マージソート(B)　［難］

概要：マージソートで配列を整列する

merge はできているものとする。配列 a の i 番目から j 番目までをマージソートで整列するメソッド mergesort を書け。

正解：イソタチツトナニネネネ　または　イソタツチトナニネネネ

ほかの並べ方：イタソチツトナニネネネ　または　イタソツチトナニネネネ

```ruby
def mergesort(a, i = 0, j = a.length-1)
  if i < j
    k = (i + j) / 2
    mergesort(a, i, k)
    mergesort(a, k+1, j)
    b = merge(a, i, k, a, k+1, j)
    b.length.times do |m|
      a[i+m] = b[m]
    end
  end
end
```

解説：結果 b は a の i 番目から書き戻す（a[i+m]）。mergesort(a, k, j) にすると範囲が縮まらない場合があり、終わらなくなる。

## 第8回　乱数とモンテカルロ法

まとめの節：第8回 擬似乱数、モンテカルロ法、乱数によるシミュレーション

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def pirandom(n)`
- イ　`def dice`
- ウ　`def toss10`
- エ　`def count1(n)`
- オ　`count = 0`
- カ　`sum = 0`
- キ　`n.times do`
- ク　`10.times do`
- ケ　`x = rand`
- コ　`y = rand`
- サ　`if x**2 + y**2 < 1.0`
- シ　`if x + y < 1.0`
- ス　`count = count + 1`
- セ　`sum = sum + rand(2)`
- ソ　`sum = sum + rand(1)`
- タ　`return 4 * count.to_f / n`
- チ　`return 4 * count / n`
- ツ　`return rand(6) + 1`
- テ　`return rand(6)`
- ト　`return rand(7)`
- ナ　`if dice == 1`
- ニ　`return count`
- ヌ　`return sum`
- ネ　`end`

### 問題 80　乱数とモンテカルロ法(A)　［中］

概要：乱数で円周率の近似値を求める

[0, 1) の実数乱数で点 (x, y) を n 個作り、\(x^2+y^2<1\) となった割合を4倍して円周率の近似値（実数）を返すメソッド pirandom を書け。

正解：アオキケコサスネネタネ　または　アオキコケサスネネタネ

```ruby
def pirandom(n)
  count = 0
  n.times do
    x = rand
    y = rand
    if x**2 + y**2 < 1.0
      count = count + 1
    end
  end
  return 4 * count.to_f / n
end
```

解説：4 * count / n は整数どうしの割り算で切り捨てになる（3 などになる）。count.to_f で実数にしてから割る。

### 問題 81　乱数とモンテカルロ法(B)　［易］

概要：サイコロの目を乱数で返す

1 から 6 までの整数を等しい確率で返すメソッド dice を書け。

正解：イツネ

```ruby
def dice
  return rand(6) + 1
end
```

解説：rand(6) は 0〜5 を返す。

### 問題 82　乱数とモンテカルロ法(C)　［易］

概要：コインを10回投げて表の回数を返す

コインを10回投げて表（rand(2) が 1）が出た回数を返すメソッド toss10 を書け。

正解：ウカクセネヌネ

```ruby
def toss10
  sum = 0
  10.times do
    sum = sum + rand(2)
  end
  return sum
end
```

### 問題 83　乱数とモンテカルロ法(D)　［易］

概要：サイコロを n 回振って 1 の目の回数を返す

dice はできているものとする。サイコロを n 回振って 1 の目が出た回数を返すメソッド count1 を書け。

正解：エオキナスネネニネ

```ruby
def count1(n)
  count = 0
  n.times do
    if dice == 1
      count = count + 1
    end
  end
  return count
end
```

## 第8回　繰り返しの回数を数える

まとめの節：第8回 時間計算量

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def count2(n)`
- イ　`def count3(n)`
- ウ　`def countpair(n)`
- エ　`c = 0`
- オ　`n.times do |i|`
- カ　`n.times do |j|`
- キ　`n.times do |k|`
- ク　`(i+1).step(n-1) do |j|`
- ケ　`c = c + 1`
- コ　`return c`
- サ　`end`

### 問題 84　繰り返しの回数を数える(A)　［易］

概要：2重ループで数えて n の2乗を返す

2重ループで c を1ずつ増やし、\(n^2\) を返すメソッド count2 を書け。

正解：アエオカケササコサ

ほかの並べ方：アエカオケササコサ

```ruby
def count2(n)
  c = 0
  n.times do |i|
    n.times do |j|
      c = c + 1
    end
  end
  return c
end
```

### 問題 85　繰り返しの回数を数える(B)　［易］

概要：3重ループで数えて n の3乗を返す

3重ループで c を1ずつ増やし、\(n^3\) を返すメソッド count3 を書け。

正解：イエオカキケサササコサ

ほかの並べ方：イエオキカケサササコサ　または　イエカオキケサササコサ　または　イエカキオケサササコサ　または　イエキオカケサササコサ　または　イエキカオケサササコサ

```ruby
def count3(n)
  c = 0
  n.times do |i|
    n.times do |j|
      n.times do |k|
        c = c + 1
      end
    end
  end
  return c
end
```

### 問題 86　繰り返しの回数を数える(C)　［中］

概要：i < j となる組の個数を2重ループで数える

0 ≦ i < j ≦ n-1 となる組 (i, j) の個数 \(\dfrac{n(n-1)}{2}\) を、2重ループで数えて返すメソッド countpair を書け（バブルソートや選択ソートの比較回数と同じ形）。

正解：ウエオクケササコサ

```ruby
def countpair(n)
  c = 0
  n.times do |i|
    (i+1).step(n-1) do |j|
      c = c + 1
    end
  end
  return c
end
```

## 第8回　シャッフル

まとめの節：第8回 ランダムアルゴリズム（完全編 shuffle）

与えられるコード（問題の前提として最初から書かれている）

```ruby
def swap(a, i, j)
  x = a[i]
  a[i] = a[j]
  a[j] = x
end
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def shuffle(a)`
- イ　`(a.length-1).step(1, -1) do |i|`
- ウ　`(a.length-1).step(1) do |i|`
- エ　`swap(a, i, rand(i+1))`
- オ　`swap(a, i, rand(i))`
- カ　`end`

### 問題 87　シャッフル(A)　［難］

概要：配列を乱数でシャッフルする

swap はできているものとする。配列 a を後ろから順に、i 番目と「0〜i 番目のどれか（乱数で選ぶ）」を入れ替えてシャッフルするメソッド shuffle を書け。

正解：アイエカカ

```ruby
def shuffle(a)
  (a.length-1).step(1, -1) do |i|
    swap(a, i, rand(i+1))
  end
end
```

解説：step(1, -1) で後ろから1ずつ減らす。rand(i) にすると自分自身と入れ替わる場合がなくなり、並びが偏る。

## 第9回　クラスの定義

まとめの節：第9回 Ruby による簡単なクラスの定義

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`class Dog`
- イ　`class Counter`
- ウ　`def initialize(name)`
- エ　`def initialize`
- オ　`@name = name`
- カ　`name = @name`
- キ　`@count = 0`
- ク　`count = 0`
- ケ　`def talk`
- コ　`puts('my name is ' + @name)`
- サ　`puts('my name is ' + name)`
- シ　`def up`
- ス　`@count = @count + 1`
- セ　`def get`
- ソ　`return @count`
- タ　`end`

### 問題 88　クラスの定義(A)　［中］

概要：名前を覚えて表示するクラスを作る

名前を受け取って覚え、talk で「my name is 名前」と表示するクラス Dog を書け。

正解：アウオタケコタタ　または　アケコタウオタタ

```ruby
class Dog
  def initialize(name)
    @name = name
  end
  def talk
    puts('my name is ' + @name)
  end
end
```

解説：インスタンス変数 @name に入れておくと、ほかのメソッド（talk）からも使える。@ のない name は initialize の中だけの変数。

### 問題 89　クラスの定義(B)　［中］

概要：数を1ずつ増やすカウンタのクラスを作る

0 から始まる数を持ち、up で1増やし、get でその値を返すクラス Counter を書け。

正解：イエキタシスタセソタタ　または　イエキタセソタシスタタ　または　イシスタエキタセソタタ　または　イシスタセソタエキタタ　または　イセソタエキタシスタタ　または　イセソタシスタエキタタ

```ruby
class Counter
  def initialize
    @count = 0
  end
  def up
    @count = @count + 1
  end
  def get
    return @count
  end
end
```

解説：メソッドを定義する順番は自由。

## 第9回　有理数クラスの演算

まとめの節：第9回 例題: 有理数クラス

与えられるコード（問題の前提として最初から書かれている）

```ruby
class Ratio
  def initialize(a, b = 1)
    @a = a
    @b = b
    if b == 0
      @a = 1
      return
    end
    if a == 0
      @b = 1
      return
    end
    if b < 0
      @a = -a
      @b = -b
    end
    g = gcd(a.abs, b.abs)
    @a = @a / g
    @b = @b / g
  end
  def getDivisor
    return @b
  end
  def getDividend
    return @a
  end
  def to_s
    return "#{@a}/#{@b}"
  end
  def gcd(x, y)
    while true do
      if x > y
        x = x % y
        if x == 0
          return y
        end
      else
        y = y % x
        if y == 0
          return x
        end
      end
    end
  end
end
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`class Ratio`
- イ　`def +(r)`
- ウ　`def *(r)`
- エ　`def -(r)`
- オ　`c = r.getDividend`
- カ　`d = r.getDivisor`
- キ　`c = @a`
- ク　`return Ratio.new(@a*d + @b*c, @b*d)`
- ケ　`return Ratio.new(@a*d - @b*c, @b*d)`
- コ　`return Ratio.new(@a*c, @b*d)`
- サ　`return Ratio.new(@a + c, @b + d)`
- シ　`end`

### 問題 90　有理数クラスの演算(A)　［中］

概要：有理数クラスに足し算を追加する

与えられた Ratio クラス（@a が分子、@b が分母、作るときに約分される）に、足し算のメソッド + を追加せよ（class Ratio … end で追加する）。

正解：アイオカクシシ　または　アイカオクシシ

```ruby
class Ratio
  def +(r)
    c = r.getDividend
    d = r.getDivisor
    return Ratio.new(@a*d + @b*c, @b*d)
  end
end
```

解説：\(\dfrac{a}{b}+\dfrac{c}{d}=\dfrac{ad+bc}{bd}\)。

### 問題 91　有理数クラスの演算(B)　［中］

概要：有理数クラスにかけ算を追加する

同じ Ratio クラスに、かけ算のメソッド * を追加せよ。

正解：アウオカコシシ　または　アウカオコシシ

```ruby
class Ratio
  def *(r)
    c = r.getDividend
    d = r.getDivisor
    return Ratio.new(@a*c, @b*d)
  end
end
```

### 問題 92　有理数クラスの演算(C)　［中］

概要：有理数クラスに引き算を追加する

同じ Ratio クラスに、引き算のメソッド - を追加せよ。

正解：アエオカケシシ　または　アエカオケシシ

```ruby
class Ratio
  def -(r)
    c = r.getDividend
    d = r.getDivisor
    return Ratio.new(@a*d - @b*c, @b*d)
  end
end
```

## 第10回　リストをたどる

まとめの節：第10回 単連結リストのループと再帰による操作

与えられるコード（問題の前提として最初から書かれている）

```ruby
Cell = Struct.new(:data, :next)
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def listlen(p)`
- イ　`def listsum(p)`
- ウ　`def listlen_r(p)`
- エ　`def listsum_r(p)`
- オ　`def listoddsum(p)`
- カ　`len = 0`
- キ　`s = 0`
- ク　`while p != nil do`
- ケ　`while p.next != nil do`
- コ　`len = len + 1`
- サ　`s = s + p.data`
- シ　`p = p.next`
- ス　`p = p.data`
- セ　`if p != nil`
- ソ　`return len`
- タ　`return s`
- チ　`if p == nil`
- ツ　`return 0`
- テ　`else`
- ト　`return listlen_r(p.next) + 1`
- ナ　`return listsum_r(p.next) + p.data`
- ニ　`return listlen_r(p) + 1`
- ヌ　`end`

### 問題 93　リストをたどる(A)　［易］

概要：リストのセルの個数を while で数える

単連結リストの先頭 p を受け取り、セルの個数を while で数えて返すメソッド listlen を書け。

正解：アカクコシヌソヌ　または　アカクシコヌソヌ

```ruby
def listlen(p)
  len = 0
  while p != nil do
    len = len + 1
    p = p.next
  end
  return len
end
```

解説：while p.next != nil にすると最後のセルを数えず、空のリスト（nil）ではエラーになる。

### 問題 94　リストをたどる(B)　［易］

概要：リストの data の合計を while で求める

data に数が入った単連結リストを受け取り、data の合計を while で求めて返すメソッド listsum を書け。

正解：イキクサシヌタヌ

```ruby
def listsum(p)
  s = 0
  while p != nil do
    s = s + p.data
    p = p.next
  end
  return s
end
```

### 問題 95　リストをたどる(C)　［中］

概要：リストのセルの個数を再帰で数える

(A) と同じ働きのメソッド listlen_r を再帰で書け。

正解：ウチツテトヌヌ

ほかの並べ方：ウチツヌトヌ

```ruby
def listlen_r(p)
  if p == nil
    return 0
  else
    return listlen_r(p.next) + 1
  end
end
```

### 問題 96　リストをたどる(D)　［中］

概要：リストの data の合計を再帰で求める

(B) と同じ働きのメソッド listsum_r を再帰で書け。

正解：エチツテナヌヌ

ほかの並べ方：エチツヌナヌ

```ruby
def listsum_r(p)
  if p == nil
    return 0
  else
    return listsum_r(p.next) + p.data
  end
end
```

### 問題 97　リストをたどる(E)　［難］

概要：リストの奇数番目だけを合計する

data に数が入った単連結リストを受け取り、1番目、3番目、5番目、…（奇数番目）のセルの data だけを合計して返すメソッド listoddsum を書け。

正解：オキクサシセシヌヌタヌ

```ruby
def listoddsum(p)
  s = 0
  while p != nil do
    s = s + p.data
    p = p.next
    if p != nil
      p = p.next
    end
  end
  return s
end
```

解説：「次の次」へ進むとき、次が nil なら p.next はエラーになるので、if p != nil で確かめてからもう1つ進む。

## 第10回　リストを作る・使う

まとめの節：第10回 単連結リストの構築と加工

与えられるコード（問題の前提として最初から書かれている）

```ruby
Cell = Struct.new(:data, :next)
```

選択肢（同じ選択肢で下の問題をすべて解く）

- ア　`def nlist1(n)`
- イ　`def nlist1_r(n)`
- ウ　`def ltoa(p)`
- エ　`def revprint_r(p)`
- オ　`p = nil`
- カ　`a = []`
- キ　`n.times do |i|`
- ク　`p = Cell.new(i, p)`
- ケ　`p = Cell.new(p, i)`
- コ　`if n <= 0`
- サ　`return nil`
- シ　`else`
- ス　`return Cell.new(n, nlist1_r(n-1))`
- セ　`return Cell.new(nlist1_r(n-1), n)`
- ソ　`while p != nil do`
- タ　`a.push(p.data)`
- チ　`p = p.next`
- ツ　`if p != nil`
- テ　`revprint_r(p.next)`
- ト　`puts(p.data)`
- ナ　`return p`
- ニ　`return a`
- ヌ　`end`

### 問題 98　リストを作る・使う(A)　［中］

概要：n-1 から 0 まで並ぶリストをループで作る

整数 n を受け取り、data が n-1, n-2, …, 0 の順に並ぶリストをループで作って返すメソッド nlist1 を書け。

正解：アオキクヌナヌ

```ruby
def nlist1(n)
  p = nil
  n.times do |i|
    p = Cell.new(i, p)
  end
  return p
end
```

解説：Cell.new(i, p) は「data が i、次が今までのリスト p」のセル。リストは先頭に向かって伸びるので逆順になる。

### 問題 99　リストを作る・使う(B)　［中］

概要：n から 1 まで並ぶリストを再帰で作る

整数 n を受け取り、data が n, n-1, …, 1 の順に並ぶリストを再帰で作って返すメソッド nlist1_r を書け。

正解：イコサシスヌヌ

ほかの並べ方：イコサヌスヌ

```ruby
def nlist1_r(n)
  if n <= 0
    return nil
  else
    return Cell.new(n, nlist1_r(n-1))
  end
end
```

### 問題 100　リストを作る・使う(C)　［易］

概要：リストの data を配列にして返す

単連結リストを受け取り、各セルの data を順に並べた配列を返すメソッド ltoa を書け。

正解：ウカソタチヌニヌ

```ruby
def ltoa(p)
  a = []
  while p != nil do
    a.push(p.data)
    p = p.next
  end
  return a
end
```

### 問題 101　リストを作る・使う(D)　［中］

概要：リストを最後から逆順に再帰で表示する

単連結リストを受け取り、data を最後のセルから逆順に1行ずつ表示するメソッド revprint_r を再帰で書け。

正解：エツテトヌヌ

```ruby
def revprint_r(p)
  if p != nil
    revprint_r(p.next)
    puts(p.data)
  end
end
```

解説：残りを先に表示してもらってから自分の data を表示すると逆順になる。2行を逆にすると先頭から順の表示になる。

