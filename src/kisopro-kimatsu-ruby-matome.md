期末対策まとめ　Ruby（第1〜10回）
基礎プログラミングおよび演習　期末試験対策（教科書 基本編・完全編 #1〜#10 の ex の節）

# 期末対策まとめ　Ruby（第1〜10回）

期末試験は、全問が「選択肢の行を並べ替えてプログラムを作る」形式です。正解のどれかに一致すれば2点、そこから1か所の挿入・削除・変更・隣どうしの入れ替えで作れる答えなら部分点1点です。難しさには幅があり、易しい問題から先に解くことが勧められています。試験中はテキストの PDF を見られ、問題の順番は人ごとにランダムです（出典：FP26 Students' GUIDE「期末試験について」）。

このページは、教科書で ex（試験範囲の必須内容）が付いた節を回ごとにまとめたものです。各回の「例」は模擬試験の問題の完成コードと、それを実際に動かしたときの表示です。

## 試験直前に見る一覧

### 構文の早見表

- メソッドの定義：`def 名前(パラメタ, …)` … `end`、値を返すのは `return 式`
- 枝分かれ：`if 条件` … `elsif 条件` … `else` … `end`
- 条件つきの繰り返し：`while 条件 do` … `end`
- n 回の繰り返し：`n.times do |i|` … `end`（i は 0 から n-1 まで）
- 範囲の繰り返し：`1.step(n) do |i|` … `end`（1 から n まで）、`i.step(j, d)` は d ずつ、`step(1, -1)` は1ずつ減らす
- 配列の添字の繰り返し：`a.each_index do |i|` … `end`（0 から a.length-1 まで）
- 配列を作る：`[1, 2, 3]`、`Array.new(n, 0)`、`Array.new(n) do |i| 式 end`、2次元は `Array.new(m) do Array.new(n, 0) end`
- レコード：`Pixel = Struct.new(:r, :g, :b)`、`Pixel.new(255, 0, 0)`、`p.r`、`p.r = 値`
- クラス：`class 名前` … `end`、`def initialize(…)` は `名前.new(…)` で呼ばれる、`@変数` はインスタンス変数
- 単連結リスト：`Cell = Struct.new(:data, :next)`、終わりは `nil`、次へ進むのは `p = p.next`

### よく使う演算子とメソッド

- 算術：`+` `-` `*` `/`（整数どうしは切り捨て）、`%`（余り）、`**`（べき乗）
- 比較と論理：`==` `!=` `<` `<=` `>` `>=`、`&&`（かつ）、`||`（または）、`!`（でない）
- 数：`x.to_f`（実数に）、`x.to_i`（整数に）、`x.abs`、`Math.sqrt(x)`、`rand`（0 以上 1 未満の実数）、`rand(n)`（0〜n-1 の整数）
- 表示：`puts(x)`（改行つき）、`print(x)`（改行なし）、`p x`（中身が分かる形）、`printf("%.3f\n", x)`（書式つき）
- 配列：`a.length`、`a[i]`、`a.push(x)`（末尾に追加）

### 並べ替え問題で間違えやすい所

注意

- `/` は整数どうしだと切り捨てになる。実数にしたいときは `2.0` で割るか `to_f` を使う。`(a / b).to_f` は切り捨てた後なので手遅れ。
- `=` は代入、`==` は比較。
- `0 < x < 10` とは書けない。`0 < x && x < 10` と書く。`&&` と `||` の取り違えに注意。
- `def`・`if`・`while`・`do`・`class` には、それぞれ対応する `end` が1つずつ要る。
- 配列の添字は 0 から `a.length-1` まで。隣どうし `a[i]` と `a[i+1]` を比べるループは `a.length-2` まで。
- 最大値・最小値の初期値は `a[0]`。0 にすると、全部が負の配列などで間違える。
- 合計の初期値は 0、積（階乗など）の初期値は 1。
- 「なければ -1 を返す」の `return -1` は、ループが全部終わった後に置く。
- 再帰には「自分を呼ばずに終わる場合」を必ず書き、呼ぶたびに問題が小さくなるようにする。
- インスタンス変数は `@`、広域変数は `$` を付ける。付けないとそのメソッドの中だけの変数になる。

## 第1章　第1〜6回

第1〜6回は、メソッド・枝分かれ・繰り返し・配列・再帰・レコードといった、プログラムの部品を一通り学ぶ回です。第5・6回はそれを使って画像を作ります。

### 第1回　整数と実数・さまざまな誤差（#1）

Ruby ではメソッドを `def 名前(パラメタ)` … `end` で定義し、`return` で値を返します。値には整数（Integer）と実数（Float）の区別があり、整数どうしの演算の結果は整数になります。特に割り算 `/` は商だけが求まり（切り捨て）、余りは `%` で求めます。

実数はコンピュータの中で有限の桁の2進数として表されるため、誤差が出ます。10進数の 0.1 のように2進数で割り切れない数は途中で丸められます（丸め誤差）。大きさがかけ離れた数を足すと小さい方の下の桁が捨てられます（情報落ち）。近い値どうしを引き算すると上の桁が打ち消し合い、残った有効数字が少なくなります（桁落ち）。2次方程式の解の公式で \(b^2\) が \(4ac\) より非常に大きいときに桁落ちが起きる、というのが教科書の例です。

注意

- `w * h / 2` は w, h が整数だと切り捨てになる。`/ 2.0` で割る。
- `/ 2*a` は `(… / 2) * a` と計算される。分母は `(2*a)` とかっこでくくる。
- 実数どうしを `==` で比べると、誤差のせいで等しくならないことがある。

例　実数の表示と割り算（模擬試験の問題の完成コード）

(A)　実数 x を受け取り、小数点以下3桁で表示して改行するメソッド show3 を書け。

```ruby
def show3(x)
  printf("%.3f\n", x)
end
```

動かすコード

```ruby
show3(3.14159)
show3(2.0)
```

表示

```
3.142
2.000
```

(B)　整数 a, b（b は 0 でない）を受け取り、a ÷ b を実数で（切り捨てずに）返すメソッド fdiv を書け。

```ruby
def fdiv(a, b)
  return a.to_f / b
end
```

動かすコード

```ruby
p fdiv(7, 2)
p fdiv(1, 4)
```

表示

```
3.5
0.25
```

(C)　0.0 から始めて 0.1 を10回足した値 s を作り、s を表示したあと、s が 1.0 と等しいかどうか（true か false）を表示するメソッド sum01 を書け。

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

動かすコード

```ruby
sum01
```

表示

```
0.9999999999999999
false
```


例　2次方程式の解（模擬試験の問題の完成コード）

(A)　2次方程式 \(ax^2+bx+c=0\)（\(a>0\)、実数解が2つある）の係数を受け取り、大きい方の解を返すメソッド solve1 を書け。

```ruby
def solve1(a, b, c)
  d = b**2 - 4*a*c
  return (-b + Math.sqrt(d)) / (2*a)
end
```

動かすコード

```ruby
p solve1(2, -6, 4)
p solve1(1, -3, 2)
```

表示

```
2.0
2.0
```

(B)　(A) と同じ条件で、小さい方の解を返すメソッド solve2 を書け。

```ruby
def solve2(a, b, c)
  d = b**2 - 4*a*c
  return (-b - Math.sqrt(d)) / (2*a)
end
```

動かすコード

```ruby
p solve2(2, -6, 4)
p solve2(1, -3, 2)
```

表示

```
1.0
1.0
```

(C)　\(b>0\) のとき、桁落ちを起こさずに絶対値の小さい方の解を返すメソッド solve3 を書け。まず桁落ちしない方の解 x を求め、解と係数の関係 \(x_1x_2=c/a\) を使うこと。

```ruby
def solve3(a, b, c)
  d = b**2 - 4*a*c
  x = (-b - Math.sqrt(d)) / (2*a)
  return c / (a*x)
end
```

動かすコード

```ruby
p solve3(1.0, 1.0e8, 1.0)
p solve3(2.0, 10.0, 12.0)
p solve3(1.0, 5.0, 6.0)
```

表示

```
-1.0e-08
-2.0
-2.0
```


例　面積と体積（模擬試験の問題の完成コード）

(A)　底辺 w と高さ h（整数のこともある）を受け取り、三角形の面積を実数で返すメソッド triarea を書け。

```ruby
def triarea(w, h)
  return w * h / 2.0
end
```

動かすコード

```ruby
p triarea(3, 5)
```

表示

```
7.5
```

(B)　3辺の長さ a, b, c（整数のこともある）を受け取り、ヘロンの公式 \(s=\dfrac{a+b+c}{2}\)、\(S=\sqrt{s(s-a)(s-b)(s-c)}\) で三角形の面積を返すメソッド heron を書け。

```ruby
def heron(a, b, c)
  s = (a + b + c) / 2.0
  return Math.sqrt(s * (s-a) * (s-b) * (s-c))
end
```

動かすコード

```ruby
p heron(3, 4, 5)
p heron(1, 1, 1)
```

表示

```
6.0
0.4330127018922193
```

(C)　半径 r と高さ h を受け取り、円周率を 3.14159 として円柱の体積を返すメソッド cylvol を書け。

```ruby
def cylvol(r, h)
  return 3.14159 * r**2 * h
end
```

動かすコード

```ruby
printf("%.5f\n", cylvol(3, 3))
```

表示

```
84.82293
```


### 第2回　枝分かれと繰り返し（#2）

プログラムの基本的な制御構造は、順に実行する「順次」、条件で分かれる「枝分かれ」、くり返す「繰り返し」の3つです。枝分かれは `if` … `elsif` … `else` … `end`、条件が成り立つ間のくり返しは `while 条件 do` … `end`、回数が決まったくり返し（計数ループ）は `times` や `step` で書きます。

繰り返しの定石は「入れ物を初期化してから、くり返しの中で少しずつ更新する」形です。合計なら `s = 0` から `s = s + i`、階乗なら `s = 1` から `s = s * i` です。while で数えるときは、カウンタを増やす `i = i + 1` を忘れると終わらなくなります。

注意

- `n.times do |i|` の i は 0 から始まる。1 から n までにしたいなら `i + 1` を使うか `1.step(n)` にする。
- 3つの中の最大は「x > y かつ x > z」。`||` にすると間違える。
- fizzbuzz では 15 の倍数の判定を最初に置く。

例　最大値と最小値（模擬試験の問題の完成コード）

(A)　2つの数 x, y を受け取り、大きい方を返すメソッド max2 を書け。

```ruby
def max2(x, y)
  if x > y
    return x
  else
    return y
  end
end
```

動かすコード

```ruby
p max2(3, 8)
p max2(9, 2)
p max2(4, 4)
```

表示

```
8
9
4
```

(B)　3つの数 x, y, z を受け取り、最も大きいものを返すメソッド max3 を書け。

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

動かすコード

```ruby
p max3(1, 2, 3)
p max3(3, 2, 1)
p max3(2, 3, 1)
p max3(5, 5, 1)
p max3(3, 2, 5)
```

表示

```
3
3
3
5
5
```

(C)　2つの数 x, y を受け取り、小さい方を返すメソッド min2 を書け。

```ruby
def min2(x, y)
  if x < y
    return x
  else
    return y
  end
end
```

動かすコード

```ruby
p min2(3, 8)
p min2(9, 2)
```

表示

```
3
2
```


例　絶対値と符号（模擬試験の問題の完成コード）

(A)　数 x を受け取り、その絶対値を返すメソッド abs1 を書け。

```ruby
def abs1(x)
  if x < 0
    return -x
  else
    return x
  end
end
```

動かすコード

```ruby
p abs1(-3)
p abs1(5)
p abs1(0)
```

表示

```
3
5
0
```

(B)　数 x を受け取り、正なら 1、負なら -1、0 なら 0 を返すメソッド sign を書け。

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

動かすコード

```ruby
p sign(5)
p sign(-2)
p sign(0)
```

表示

```
1
-1
0
```


例　while による繰り返し（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、1 から n までの和を返すメソッド sum1 を while を使って書け。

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

動かすコード

```ruby
p sum1(10)
p sum1(1)
```

表示

```
55
1
```

(B)　0 以上の整数 n を受け取り、n の階乗 \(n!\) を返すメソッド fact を while を使って書け（\(0!=1\)）。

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

動かすコード

```ruby
p fact(5)
p fact(0)
```

表示

```
120
1
```

(C)　正の整数 n を受け取り、\(1^2+2^2+\cdots+n^2\) を返すメソッド sumsq を while を使って書け。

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

動かすコード

```ruby
p sumsq(3)
p sumsq(10)
```

表示

```
14
385
```

(D)　正の整数 n を受け取り、n 以下の正の奇数の和 \(1+3+5+\cdots\) を返すメソッド sumodd を while を使って書け。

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

動かすコード

```ruby
p sumodd(9)
p sumodd(10)
```

表示

```
25
25
```


例　計数ループと数値積分（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、1 から n までの和を返すメソッド sum2 を times を使って書け（times のブロックの i は 0 から始まる）。

```ruby
def sum2(n)
  s = 0
  n.times do |i|
    s = s + (i + 1)
  end
  return s
end
```

動かすコード

```ruby
p sum2(10)
```

表示

```
55
```

(B)　(A) と同じ働きのメソッド sum3 を step を使って書け。

```ruby
def sum3(n)
  s = 0
  1.step(n) do |i|
    s = s + i
  end
  return s
end
```

動かすコード

```ruby
p sum3(10)
```

表示

```
55
```

(C)　区間 [a, b] を n 等分した長方形近似で \(\displaystyle\int_a^b x^2\,dx\) を求めるメソッド integ2 を書け。i 番目の長方形の左端を \(x=a+i\,dx\) とする。a, b, n は整数で渡される。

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

動かすコード

```ruby
printf("%.4f\n", integ2(0, 1, 1000))
printf("%.4f\n", integ2(1, 2, 1000))
```

表示

```
0.3328
2.3318
```


例　fizzbuzz と倍数（模擬試験の問題の完成コード）

(A)　1 から n まで順に、3 と 5 の両方の倍数なら fizzbuzz、3 の倍数なら fizz、5 の倍数なら buzz、それ以外は数そのものを1行ずつ表示するメソッド fizz2 を書け。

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

動かすコード

```ruby
fizz2(15)
```

表示

```
1
2
fizz
4
buzz
fizz
7
8
fizz
buzz
11
fizz
13
14
fizzbuzz
```

(B)　n 以下の正の整数のうち、3 の倍数または 5 の倍数であるものの和を返すメソッド sum35 を書け。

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

動かすコード

```ruby
p sum35(10)
```

表示

```
33
```

(C)　n 以下の正の整数のうち、3 の倍数の個数を返すメソッド count3 を書け。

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

動かすコード

```ruby
p count3(10)
p count3(2)
```

表示

```
3
0
```


### 第3回　制御構造の組み合わせと配列（#3）

ループの中に if やループを入れると、より複雑な処理が書けます（2重ループ、素数判定など）。

配列は値を番号（添字）で並べたデータ構造です。`[値, …]` や `Array.new(要素数, 初期値)` で作り、`a.length` で要素数、`a[i]` で i 番目を参照・代入します。先頭は 0 番なので、使える添字は 0 から `a.length-1` までです。配列の全要素を調べるには `a.each_index do |i|` … `end` を使い、繰り返しの中で添字 i を1つずつ変えるのが定石です。

注意

- 合計・平均は `m = 0.0` から、最大値・最小値は `m = a[0]` から始める。
- 最大値の位置を返すとき、`>` なら最初の位置、`>=` なら最後の位置が残る。
- 探索で見つからないときの `return -1` は、ループの外（後）に置く。

例　入れ子のループ（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、1行目に * を1個、2行目に2個、…、n 行目に n 個表示するメソッド triangle を書け。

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

動かすコード

```ruby
triangle(3)
```

表示

```
*
**
***
```

(B)　m 行 n 列に * を並べた長方形を表示するメソッド rect を書け。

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

動かすコード

```ruby
rect(2, 3)
```

表示

```
***
***
```

(C)　九九の表（9行、各行に i×1 から i×9 までを3文字幅で）を表示するメソッド kuku を書け。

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

動かすコード

```ruby
kuku
```

表示

```
  1  2  3  4  5  6  7  8  9
  2  4  6  8 10 12 14 16 18
  3  6  9 12 15 18 21 24 27
  4  8 12 16 20 24 28 32 36
  5 10 15 20 25 30 35 40 45
  6 12 18 24 30 36 42 48 54
  7 14 21 28 35 42 49 56 63
  8 16 24 32 40 48 56 64 72
  9 18 27 36 45 54 63 72 81
```


例　配列を参照するプログラム（模擬試験の問題の完成コード）

(A)　0でない実数値のみから成る配列を受け取り、値の合計を返すメソッドexamineを書け。配列は空ではないとしてよい。

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + a[i]
  end
  return m
end
```

動かすコード

```ruby
p examine([2.0, -1.0, 4.0, 0.5])
```

表示

```
5.5
```

(B)　0でない実数値のみから成る配列を受け取り、値の平均を返すメソッドexamineを書け。配列は空ではないとしてよい。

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

動かすコード

```ruby
p examine([2.0, -1.0, 4.0, 0.5])
```

表示

```
1.375
```

(C)　0でない実数値のみから成る配列を受け取り、最大値を返すメソッドexamineを書け。配列は空ではないとしてよい。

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

動かすコード

```ruby
p examine([2.0, -1.0, 4.0, 0.5])
p examine([-3.0, -2.0])
```

表示

```
4.0
-2.0
```

(D)　0でない実数値のみから成る配列を受け取り、最小値を返すメソッドexamineを書け。配列は空ではないとしてよい。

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

動かすコード

```ruby
p examine([2.0, -1.0, 4.0, 0.5])
p examine([3.0, 2.0])
p examine([1.0, 5.0, -2.0])
```

表示

```
-1.0
2.0
-2.0
```

(E)　0でない実数値のみから成る配列を受け取り、値の2乗の合計を返すメソッドexamineを書け。配列は空ではないとしてよい。

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + a[i]**2
  end
  return m
end
```

動かすコード

```ruby
p examine([2.0, -1.0, 4.0, 0.5])
```

表示

```
21.25
```

(F)　0でない実数値のみから成る配列を受け取り、値の逆数の合計を返すメソッドexamineを書け。配列は空ではないとしてよい。

```ruby
def examine(a)
  m = 0.0
  a.each_index do |i|
    m = m + (1.0/a[i])
  end
  return m
end
```

動かすコード

```ruby
p examine([2.0, -1.0, 4.0, 0.5])
```

表示

```
1.75
```


例　最大値の位置と探索（模擬試験の問題の完成コード）

(A)　空でない数の配列を受け取り、最大値が入っている位置（添字）を返すメソッド maxpos を書け。最大値が複数あるときは最初の位置を返す。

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

動かすコード

```ruby
p maxpos([3, 7, 2, 7])
p maxpos([9, 1])
p maxpos([1, 3, 9])
```

表示

```
1
0
2
```

(B)　(A) と同じだが、最大値が複数あるときは最後の位置を返すメソッド lastmaxpos を書け。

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

動かすコード

```ruby
p lastmaxpos([3, 7, 2, 7])
p lastmaxpos([9, 1])
```

表示

```
3
0
```

(C)　配列 a と値 x を受け取り、x が最初に現れる位置を返し、x がなければ -1 を返すメソッド search を書け。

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

動かすコード

```ruby
p search([5, 3, 8, 3], 3)
p search([5, 3, 8, 3], 4)
```

表示

```
1
-1
```

(D)　配列 a と値 x を受け取り、a の中に x がいくつあるかを返すメソッド count を書け。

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

動かすコード

```ruby
p count([5, 3, 8, 3], 3)
p count([5, 3, 8, 3], 4)
```

表示

```
2
0
```


例　素数と約数（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、素数なら true、そうでなければ false を返すメソッド isprime を書け（1 は素数ではない）。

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

動かすコード

```ruby
p isprime(1)
p isprime(2)
p isprime(9)
p isprime(13)
```

表示

```
false
true
false
true
```

(B)　正の整数 n を受け取り、n の約数の個数を返すメソッド divcount を書け。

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

動かすコード

```ruby
p divcount(12)
p divcount(1)
```

表示

```
6
1
```

(C)　正の整数 n を受け取り、n の約数の和を返すメソッド divsum を書け。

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

動かすコード

```ruby
p divsum(12)
```

表示

```
28
```

(D)　(A) の isprime はできているものとする。正の整数 n を受け取り、n 以下の素数の個数を返すメソッド primecount を書け。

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

動かすコード

```ruby
p primecount(20)
p primecount(19)
```

表示

```
8
8
```


例　配列を作る（模擬試験の問題の完成コード）

(A)　正の整数 n を受け取り、1 が n 個並んだ配列を返すメソッド ones を書け。

```ruby
def ones(n)
  a = Array.new(n, 1)
  return a
end
```

動かすコード

```ruby
p ones(3)
```

表示

```
[1, 1, 1]
```

(B)　正の整数 n を受け取り、[0, 1, 4, 9, …]（i 番目が i の2乗）の n 要素の配列を返すメソッド squares を書け。

```ruby
def squares(n)
  a = Array.new(n) do |i| i**2 end
  return a
end
```

動かすコード

```ruby
p squares(4)
```

表示

```
[0, 1, 4, 9]
```

(C)　正の整数 n を受け取り、0, 1, 0, 1, … と交互に並んだ n 要素の配列を返すメソッド alt01 を書け。

```ruby
def alt01(n)
  a = Array.new(n, 0)
  1.step(n-1, 2) do |i|
    a[i] = 1
  end
  return a
end
```

動かすコード

```ruby
p alt01(5)
p alt01(4)
```

表示

```
[0, 1, 0, 1, 0]
[0, 1, 0, 1]
```

(D)　正の整数 n を受け取り、1, 0, 1, 0, … と交互に並んだ n 要素の配列を返すメソッド alt10 を書け。

```ruby
def alt10(n)
  a = Array.new(n, 0)
  0.step(n-1, 2) do |i|
    a[i] = 1
  end
  return a
end
```

動かすコード

```ruby
p alt10(5)
```

表示

```
[1, 0, 1, 0, 1]
```


### 第4回　手続きと再帰（#4）

処理をメソッドにまとめると、中身を気にせず名前で使えるようになります（抽象化）。メソッドが値を返す以外に、呼び出した側から見える変化を起こすことを副作用と言います。広域変数（`$x` のように `$` を付けた変数）を書き換えることや、パラメタで受け取った配列を書き換えることが副作用です。配列を渡すと同じ配列そのものが渡るので、メソッドの中での書き換えは呼び出し側にも見えます。

再帰呼び出しは、メソッドが自分自身を呼ぶことです。「簡単な場合（n が 0 など）はそのまま答えを返す」「そうでなければ、1回り小さい問題を自分で解いてもらい、それを使って答えを作る」という形で書きます。

注意

- 再帰では `n * fact(n)` のように問題が小さくならない呼び方をすると終わらない。`fact(n-1)` のように小さくする。
- 配列を逆順にするとき、入れ替えは半分（n / 2 回）だけ。
- 元の配列を変えずに結果を返したいときは、新しい配列 `b` を作ってそちらに入れる。

例　配列を書き換えるメソッド（模擬試験の問題の完成コード）

(A)　数の配列を受け取り、全要素を2倍に書き換えるメソッド double を書け（返り値は使わない）。

```ruby
def double(a)
  a.each_index do |i|
    a[i] = a[i] * 2
  end
end
```

動かすコード

```ruby
a = [1, 2, 3]
double(a)
p a
```

表示

```
[2, 4, 6]
```

(B)　数の配列を受け取り、負の要素をすべて符号を変えて正にする（配列を書き換える）メソッド absarray を書け。

```ruby
def absarray(a)
  a.each_index do |i|
    if a[i] < 0
      a[i] = -a[i]
    end
  end
end
```

動かすコード

```ruby
a = [-1, 2, -3]
absarray(a)
p a
```

表示

```
[1, 2, 3]
```

(C)　配列を受け取り、要素の並びを逆順に書き換えるメソッド reverse を書け。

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

動かすコード

```ruby
a = [1, 2, 3, 4, 5]
reverse(a)
p a
b = [1, 2, 3, 4]
reverse(b)
p b
```

表示

```
[5, 4, 3, 2, 1]
[4, 3, 2, 1]
```

(D)　数の配列 a を受け取り、a は書き換えずに、各要素を2乗した新しい配列を返すメソッド squares2 を書け。

```ruby
def squares2(a)
  b = Array.new(a.length)
  a.each_index do |i|
    b[i] = a[i]**2
  end
  return b
end
```

動かすコード

```ruby
a = [1, 2, 3]
p squares2(a)
p a
```

表示

```
[1, 4, 9]
[1, 2, 3]
```


例　再帰呼び出し（模擬試験の問題の完成コード）

(A)　0 以上の整数 n を受け取り、n の階乗を再帰で計算して返すメソッド fact を書け（\(0!=1\)）。

```ruby
def fact(n)
  if n == 0
    return 1
  else
    return n * fact(n-1)
  end
end
```

動かすコード

```ruby
p fact(5)
p fact(0)
```

表示

```
120
1
```

(B)　教科書と同じく fib(0) = fib(1) = 1、fib(n) = fib(n-1) + fib(n-2) で定めるフィボナッチ数を再帰で返すメソッド fib を書け。

```ruby
def fib(n)
  if n <= 1
    return 1
  else
    return fib(n-1) + fib(n-2)
  end
end
```

動かすコード

```ruby
p fib(5)
p fib(10)
```

表示

```
8
89
```

(C)　0 以上の整数 n を受け取り、0 から n までの和を再帰で返すメソッド sum_r を書け。

```ruby
def sum_r(n)
  if n == 0
    return 0
  else
    return n + sum_r(n-1)
  end
end
```

動かすコード

```ruby
p sum_r(10)
p sum_r(0)
```

表示

```
55
0
```

(D)　数 x と 0 以上の整数 n を受け取り、\(x^n\) を再帰で返すメソッド power を書け。

```ruby
def power(x, n)
  if n == 0
    return 1
  else
    return x * power(x, n-1)
  end
end
```

動かすコード

```ruby
p power(2, 10)
p power(3, 0)
```

表示

```
1024
1
```

(E)　正の整数 x, y を受け取り、ユークリッドの互除法（y が 0 なら x、そうでなければ gcd(y, x を y で割った余り)）で最大公約数を返すメソッド gcd を書け。

```ruby
def gcd(x, y)
  if y == 0
    return x
  else
    return gcd(y, x % y)
  end
end
```

動かすコード

```ruby
p gcd(48, 18)
p gcd(7, 5)
```

表示

```
6
1
```


例　広域変数と副作用（模擬試験の問題の完成コード）

前提のコード

```ruby
$x = 0
```

(A)　広域変数 $x に値 v を加え、加えた後の $x を返すメソッド sum を書け（$x は最初に 0 にしてある）。

```ruby
def sum(v)
  $x = $x + v
  return $x
end
```

動かすコード

```ruby
p sum(3)
p sum(4)
```

表示

```
3
7
```

(B)　広域変数 $x から値 v を引き、引いた後の $x を返すメソッド dec を書け。

```ruby
def dec(v)
  $x = $x - v
  return $x
end
```

動かすコード

```ruby
$x = 10
p dec(3)
```

表示

```
7
```

(C)　広域変数 $x を 0 に戻すメソッド reset を書け。

```ruby
def reset
  $x = 0
end
```

動かすコード

```ruby
$x = 5
reset
p $x
```

表示

```
0
```


### 第5・6回　2次元配列・レコード・画像（#5、#6）

2次元配列は「配列の配列」で、`a[i][j]` で i 行 j 列目を表します。作るときは `Array.new(m) do Array.new(n, 0) end` のようにブロックを使い、行ごとに別の配列を作ります。

レコードは、名前の付いた欄をいくつか持つデータです。`Pixel = Struct.new(:r, :g, :b)` でレコードの型を作り、`Pixel.new(255, 255, 255)` で1つ作り、`p.r` で欄を読み、`p.r = 値` で書き換えます。画像は Pixel の2次元配列で表し、pset で点の色を設定して、ppm 形式のファイルに書き出します。

図形を塗るには、画像の全画素を2重ループで調べ、図形の内側にある点だけを pset で塗ります。円なら「中心からの距離の2乗が半径の2乗以下」、長方形なら「x と y がそれぞれ範囲内」が条件です。凸多角形は、頂点を左回りに並べ、どの辺に対しても点が右側（外積が負）にないことで内側と判定します（#6）。

注意

- `Array.new(m, Array.new(n, 0))` は同じ行を使い回すので、1か所書き換えると全部の行が変わる。
- 円の条件は `<= rad**2`（2乗どうしで比べる）。
- 凸多角形の辺は ax.length-1 本（最後に最初の点を重ねて入れてあるため）。

例　2次元配列（模擬試験の問題の完成コード）

(A)　m 行 n 列で全要素が 0 の2次元配列を返すメソッド zeros2 を書け。どこか1つの要素を書き換えても、ほかの行は変わらないようにすること。

```ruby
def zeros2(m, n)
  a = Array.new(m) do Array.new(n, 0) end
  return a
end
```

動かすコード

```ruby
a = zeros2(2, 3)
a[0][1] = 5
p a
```

表示

```
[[0, 5, 0], [0, 0, 0]]
```

(B)　9 行 9 列の2次元配列で、a[i][j] に (i+1)×(j+1) が入ったもの（九九の表）を返すメソッド kuku2 を書け。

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

動かすコード

```ruby
p kuku2[2][3]
p kuku2[8][8]
```

表示

```
12
81
```

(C)　数の2次元配列を受け取り、全要素の合計を返すメソッド sum2d を書け（行ごとに長さが違ってもよい）。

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

動かすコード

```ruby
p sum2d([[1, 2], [3, 4], [5, 6]])
p sum2d([[1], [2, 3, 4]])
```

表示

```
21
10
```


例　レコード型（模擬試験の問題の完成コード）

前提のコード

```ruby
Pixel = Struct.new(:r, :g, :b)
```

(A)　Pixel を受け取り、r, g, b の平均を実数で返すメソッド bright を書け。

```ruby
def bright(p)
  return (p.r + p.g + p.b) / 3.0
end
```

動かすコード

```ruby
printf("%.2f\n", bright(Pixel.new(10, 20, 40)))
```

表示

```
23.33
```

(B)　Pixel を受け取り、r, g, b をすべてその平均（整数に切り捨て）に書き換えるメソッド gray を書け。

```ruby
def gray(p)
  v = (p.r + p.g + p.b) / 3
  p.r = v
  p.g = v
  p.b = v
end
```

動かすコード

```ruby
q = Pixel.new(10, 20, 40)
gray(q)
p q.to_a
```

表示

```
[23, 23, 23]
```

(C)　白（r, g, b がすべて 255）の Pixel を作って返すメソッド white を書け。

```ruby
def white
  return Pixel.new(255, 255, 255)
end
```

動かすコード

```ruby
p white.to_a
```

表示

```
[255, 255, 255]
```


例　図形の内側の条件（模擬試験の問題の完成コード）

(A)　点 (x, y) が中心 (x0, y0)、半径 rad の円の内側（周上を含む）にあれば true を返すメソッド incircle を書け。

```ruby
def incircle(x, y, x0, y0, rad)
  return (x-x0)**2 + (y-y0)**2 <= rad**2
end
```

動かすコード

```ruby
p incircle(3, 4, 0, 0, 5)
p incircle(4, 4, 0, 0, 5)
```

表示

```
true
false
```

(B)　点 (x, y) が左上 (x0, y0)、幅 w、高さ h の長方形の内側（辺上を含む）にあれば true を返すメソッド inrect を書け。

```ruby
def inrect(x, y, x0, y0, w, h)
  return x0 <= x && x <= x0 + w && y0 <= y && y <= y0 + h
end
```

動かすコード

```ruby
p inrect(5, 5, 0, 0, 10, 10)
p inrect(11, 5, 0, 0, 10, 10)
p inrect(5, -1, 0, 0, 10, 10)
```

表示

```
true
false
false
```

(C)　点 (x, y) が中心 (x0, y0)、内側の半径 r1、外側の半径 r2 のドーナツ形（境界を含む）の上にあれば true を返すメソッド indonut を書け。

```ruby
def indonut(x, y, x0, y0, r1, r2)
  d = (x-x0)**2 + (y-y0)**2
  return r1**2 <= d && d <= r2**2
end
```

動かすコード

```ruby
p indonut(3, 0, 0, 0, 2, 4)
p indonut(1, 0, 0, 0, 2, 4)
p indonut(5, 0, 0, 0, 2, 4)
```

表示

```
true
false
false
```


例　図形を塗るメソッド（模擬試験の問題の完成コード）

(A)　幅 300、高さ 200 の画像の全画素を調べ、中心 (x0, y0)、半径 rad の円の内側の点を pset(x, y, r, g, b) で塗るメソッド fillcircle を書け。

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

動かすコード

```ruby
# pset を「塗った点の数」と「x 座標の合計」を数えるだけのものに置き換えて確かめた
fillcircle(150, 50, 10, 255, 0, 0)
```

表示

```
塗った点の数 317、x 座標の合計 47550（＝150 × 317、中心の x が 150 なので）
```

(B)　同じ画像で、左上 (x0, y0)、幅 w、高さ h の長方形（辺上を含む）を塗るメソッド fillrect を書け。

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

動かすコード

```ruby
# 同じく pset を数えるだけのものに置き換えた
fillrect(10, 20, 3, 2, 0, 0, 255)
```

表示

```
塗った点の数 12（x が 10〜13 の4通り × y が 20〜22 の3通り）
```


例　凸多角形の内側の判定（模擬試験の問題の完成コード）

(A)　2つのベクトル (a, b) と (c, d) の外積 \(ad-bc\) を返すメソッド oprod を書け。

```ruby
def oprod(a, b, c, d)
  return a*d - b*c
end
```

動かすコード

```ruby
p oprod(10, 0, 5, 5)
p oprod(0, 10, 5, 5)
p oprod(1, 2, 3, 4)
```

表示

```
50
-50
-2
```

(B)　oprod はできているものとする。凸多角形の頂点の X 座標の配列 ax、Y 座標の配列 ay（左回りで、最後に最初の点をもう一度入れてある）を受け取り、点 (x, y) がどれかの辺の右側（外積が負）にあれば false、そうでなければ true を返すメソッド isinside を書け。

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

動かすコード

```ruby
ax = [0, 10, 10, 0, 0]
ay = [0, 0, 10, 10, 0]
p isinside(15, 5, ax, ay)
p isinside(5, 5, ax, ay)
p isinside(5, -1, ax, ay)
p isinside(10, 10, ax, ay)
```

表示

```
false
true
false
true
```


## 第2章　第7〜10回

第7〜10回は、整列・計算量・乱数・オブジェクト指向・単連結リストと、アルゴリズムとデータ構造の考え方を学ぶ回です。

### 第7回　整列アルゴリズム（#7）

バブルソートは、隣どうしを比べて順番が逆なら入れ替えることを、入れ替えが1回も起きなくなるまでくり返します。選択ソートは、まだ並べていない範囲から最小値を選び、その範囲の先頭と入れ替えることをくり返します。どちらも比較の回数はおよそ \(N^2\) に比例します。

マージソートは、配列を半分に分けてそれぞれを（再帰で）整列し、整列済みの2つの列を先頭から小さい順に取り出して1つにまとめます（マージ）。比較の回数はおよそ \(N\log N\) に比例し、N が大きいときはずっと速くなります。

注意

- 入れ替え（swap）はいったん別の変数にしまってから行う。
- バブルソートの比較のループは `0.step(a.length-2)`。
- マージは「どちらかの列が残っている間」（`||`）くり返す。結果は `a[i+m]` に書き戻す。

例　交換とバブルソート（模擬試験の問題の完成コード）

(A)　配列 a の i 番目と j 番目の要素を入れ替えるメソッド swap を書け。

```ruby
def swap(a, i, j)
  x = a[i]
  a[i] = a[j]
  a[j] = x
end
```

動かすコード

```ruby
a = [1, 2, 3]
swap(a, 0, 2)
p a
```

表示

```
[3, 2, 1]
```

(B)　swap はできているものとする。配列 a をバブルソートで小さい順に並べるメソッド bubblesort を書け（交換が1回も起きなくなったら終わる）。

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

動かすコード

```ruby
a = [5, 1, 4, 2, 3]
bubblesort(a)
p a
b = [3, 2, 1, 4]
bubblesort(b)
p b
```

表示

```
[1, 2, 3, 4, 5]
[1, 2, 3, 4]
```

(C)　(B) と同じだが、大きい順に並べるメソッド bubblesort2 を書け。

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

動かすコード

```ruby
a = [5, 1, 4, 2, 3]
bubblesort2(a)
p a
b = [2, 3, 4, 1]
bubblesort2(b)
p b
```

表示

```
[5, 4, 3, 2, 1]
[4, 3, 2, 1]
```


例　選択ソートと挿入ソート（模擬試験の問題の完成コード）

(A)　配列 a の i 番目から j 番目までの範囲で、最小値がある位置を返すメソッド arrayminrange を書け。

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

動かすコード

```ruby
p arrayminrange([5, 3, 8, 1, 4], 0, 4)
p arrayminrange([5, 3, 8, 1, 4], 0, 2)
p arrayminrange([1, 5, 3], 0, 2)
```

表示

```
3
1
0
```

(B)　swap と arrayminrange はできているものとする。配列 a を選択ソートで小さい順に並べるメソッド selectionsort を書け。

```ruby
def selectionsort(a)
  0.step(a.length-2) do |i|
    k = arrayminrange(a, i, a.length-1)
    swap(a, i, k)
  end
end
```

動かすコード

```ruby
a = [5, 3, 8, 1, 4]
selectionsort(a)
p a
```

表示

```
[1, 3, 4, 5, 8]
```

(C)　配列 a の位置 i が空いているものとして、位置 i より前にある x より大きい要素を1つずつ後ろへずらし、最後に空いた位置を返すメソッド shiftlarger を書け（完全編 演習4a）。

```ruby
def shiftlarger(a, i, x)
  while i > 0 && a[i-1] > x do
    a[i] = a[i-1]
    i = i - 1
  end
  return i
end
```

動かすコード

```ruby
a = [2, 5, 7, 3]
k = shiftlarger(a, 3, 3)
p k
p a
```

表示

```
1
[2, 5, 5, 7]
```

(D)　shiftlarger はできているものとする。配列 a を挿入ソートで小さい順に並べるメソッド insertionsort を書け（完全編 演習4b）。

```ruby
def insertionsort(a)
  1.step(a.length-1) do |i|
    x = a[i]
    k = shiftlarger(a, i, x)
    a[k] = x
  end
end
```

動かすコード

```ruby
a = [18, 13, 20, 12, 15, 14]
insertionsort(a)
p a
```

表示

```
[12, 13, 14, 15, 18, 20]
```


例　マージソート（模擬試験の問題の完成コード）

(A)　整列済みの範囲 a1[i1..j1] と a2[i2..j2] を受け取り、2つを合わせて小さい順に並べた新しい配列を返すメソッド merge を書け。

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

動かすコード

```ruby
p merge([1, 4, 9], 0, 2, [2, 3, 10], 0, 2)
p merge([5, 6], 0, 1, [1], 0, 0)
p merge([1], 0, 0, [2, 3], 0, 1)
```

表示

```
[1, 2, 3, 4, 9, 10]
[1, 5, 6]
[1, 2, 3]
```

(B)　merge はできているものとする。配列 a の i 番目から j 番目までをマージソートで整列するメソッド mergesort を書け。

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

動かすコード

```ruby
a = [3, 20, 4, 9, 12, 7, 1]
mergesort(a)
p a
```

表示

```
[1, 3, 4, 7, 9, 12, 20]
```


### 第8回　時間計算量と乱数（#8）

時間計算量は、データの大きさ N が増えたとき実行時間がどう増えるかを表したものです。ループが1重なら N に比例、2重なら \(N^2\) に比例、3重なら \(N^3\) に比例します。N が10倍になると、\(N^2\) のアルゴリズムは約100倍、\(N^3\) なら約1000倍の時間がかかります。

コンピュータの乱数は、決まった計算で作られる「乱数のように見える数の列」で、擬似乱数と呼びます。`rand` は 0 以上 1 未満の実数、`rand(n)` は 0 から n-1 までの整数を返します。乱数を使って面積や確率を近似的に求める方法をモンテカルロ法と言い、正方形の中にばらまいた点が四分円に入る割合から円周率を求めるのが代表例です。

注意

- 割合を求めるときは `count.to_f / n` のように実数にしてから割る。
- サイコロは `rand(6) + 1`。`rand(6)` は 0〜5。

例　繰り返しの回数を数える（模擬試験の問題の完成コード）

(A)　2重ループで c を1ずつ増やし、\(n^2\) を返すメソッド count2 を書け。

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

動かすコード

```ruby
p count2(10)
```

表示

```
100
```

(B)　3重ループで c を1ずつ増やし、\(n^3\) を返すメソッド count3 を書け。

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

動かすコード

```ruby
p count3(10)
```

表示

```
1000
```

(C)　0 ≦ i < j ≦ n-1 となる組 (i, j) の個数 \(\dfrac{n(n-1)}{2}\) を、2重ループで数えて返すメソッド countpair を書け（バブルソートや選択ソートの比較回数と同じ形）。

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

動かすコード

```ruby
p countpair(10)
```

表示

```
45
```


例　乱数とモンテカルロ法（模擬試験の問題の完成コード）

(A)　[0, 1) の実数乱数で点 (x, y) を n 個作り、\(x^2+y^2<1\) となった割合を4倍して円周率の近似値（実数）を返すメソッド pirandom を書け。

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

動かすコード

```ruby
p pirandom(100000)
```

表示

```
3.14… の近くの実数（乱数なので毎回少し違う。確かめたときは 3.1 と 3.2 の間に入った）
```

(B)　1 から 6 までの整数を等しい確率で返すメソッド dice を書け。

```ruby
def dice
  return rand(6) + 1
end
```

動かすコード

```ruby
p dice
```

表示

```
1〜6 のどれか（6000 回振って最小 1、最大 6 を確かめた）
```

(C)　コインを10回投げて表（rand(2) が 1）が出た回数を返すメソッド toss10 を書け。

```ruby
def toss10
  sum = 0
  10.times do
    sum = sum + rand(2)
  end
  return sum
end
```

動かすコード

```ruby
p toss10
```

表示

```
0〜10 のどれか（2000 回の平均がほぼ 5 になることを確かめた）
```

(D)　dice はできているものとする。サイコロを n 回振って 1 の目が出た回数を返すメソッド count1 を書け。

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

動かすコード

```ruby
p count1(60000)
```

表示

```
10000 前後（60000 回の 1/6）
```


### 第9回　オブジェクト指向（#9）

オブジェクト指向では、データとそれを扱う手続き（メソッド）をひとまとめにしたものをオブジェクトとして扱います。オブジェクトの種類をクラス、クラスから作った1つ1つをインスタンスと呼びます。

Ruby では `class 名前` … `end` の中にメソッドを定義します。`クラス名.new(…)` でインスタンスを作ると、まず `initialize` が呼ばれ、new に渡した値がそのまま渡されます。`@` で始まるインスタンス変数は、そのインスタンスの中のどのメソッドからも使えます。

注意

- インスタンス変数は `@name`。`name` だと initialize の中だけの変数になり、ほかのメソッドから見えない。
- 有理数の足し算は \(\dfrac{a}{b}+\dfrac{c}{d}=\dfrac{ad+bc}{bd}\)。

例　クラスの定義（模擬試験の問題の完成コード）

(A)　名前を受け取って覚え、talk で「my name is 名前」と表示するクラス Dog を書け。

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

動かすコード

```ruby
d = Dog.new('pochi')
puts('--')
d.talk
```

表示

```
--
my name is pochi
```

(B)　0 から始まる数を持ち、up で1増やし、get でその値を返すクラス Counter を書け。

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

動かすコード

```ruby
c = Counter.new
c.up
c.up
p c.get
d = Counter.new
p d.get
```

表示

```
2
0
```


例　有理数クラスの演算（模擬試験の問題の完成コード）

前提のコード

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

(A)　与えられた Ratio クラス（@a が分子、@b が分母、作るときに約分される）に、足し算のメソッド + を追加せよ（class Ratio … end で追加する）。

```ruby
class Ratio
  def +(r)
    c = r.getDividend
    d = r.getDivisor
    return Ratio.new(@a*d + @b*c, @b*d)
  end
end
```

動かすコード

```ruby
puts((Ratio.new(1, 2) + Ratio.new(1, 3)).to_s)
puts((Ratio.new(1, 6) + Ratio.new(1, 3)).to_s)
puts((Ratio.new(1, 2) + Ratio.new(2, 3)).to_s)
```

表示

```
5/6
1/2
7/6
```

(B)　同じ Ratio クラスに、かけ算のメソッド * を追加せよ。

```ruby
class Ratio
  def *(r)
    c = r.getDividend
    d = r.getDivisor
    return Ratio.new(@a*c, @b*d)
  end
end
```

動かすコード

```ruby
puts((Ratio.new(1, 2) * Ratio.new(2, 3)).to_s)
puts((Ratio.new(3, 4) * Ratio.new(2, 5)).to_s)
```

表示

```
1/3
3/10
```

(C)　同じ Ratio クラスに、引き算のメソッド - を追加せよ。

```ruby
class Ratio
  def -(r)
    c = r.getDividend
    d = r.getDivisor
    return Ratio.new(@a*d - @b*c, @b*d)
  end
end
```

動かすコード

```ruby
puts((Ratio.new(1, 2) - Ratio.new(1, 3)).to_s)
puts((Ratio.new(1, 3) - Ratio.new(1, 2)).to_s)
puts((Ratio.new(1, 2) - Ratio.new(2, 3)).to_s)
```

表示

```
1/6
-1/6
-1/6
```


### 第10回　単連結リスト（#10）

単連結リストは、データ（data）と次のセルへの参照（next）を持つセルをつないだもので、最後のセルの next は nil です。`Cell = Struct.new(:data, :next)` で表します。配列と違って、途中に要素を入れたり削ったりしやすく、必要な分だけセルを作れるのが特徴です（動的データ構造）。

リストをたどるループは「`while p != nil do` … `p = p.next` … `end`」の形が基本です。再帰で書くときは「p が nil なら空の場合の答え、そうでなければ残り `p.next` についての答えを使う」形になります。リストを作るときは `p = Cell.new(値, p)` で先頭にセルを足していくので、作った順と逆の並びになります。

注意

- `while p.next != nil` にすると最後のセルを処理せず、空のリストではエラーになる。
- 逆順の表示は、残りを先に表示（再帰）してから自分の data を表示する。

例　リストをたどる（模擬試験の問題の完成コード）

前提のコード

```ruby
Cell = Struct.new(:data, :next)
```

(A)　単連結リストの先頭 p を受け取り、セルの個数を while で数えて返すメソッド listlen を書け。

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

動かすコード

```ruby
p listlen(Cell.new(1, Cell.new(2, Cell.new(3, nil))))
p listlen(nil)
```

表示

```
3
0
```

(B)　data に数が入った単連結リストを受け取り、data の合計を while で求めて返すメソッド listsum を書け。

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

動かすコード

```ruby
p listsum(Cell.new(1, Cell.new(2, Cell.new(3, nil))))
```

表示

```
6
```

(C)　(A) と同じ働きのメソッド listlen_r を再帰で書け。

```ruby
def listlen_r(p)
  if p == nil
    return 0
  else
    return listlen_r(p.next) + 1
  end
end
```

動かすコード

```ruby
p listlen_r(Cell.new(1, Cell.new(2, Cell.new(3, nil))))
p listlen_r(nil)
```

表示

```
3
0
```

(D)　(B) と同じ働きのメソッド listsum_r を再帰で書け。

```ruby
def listsum_r(p)
  if p == nil
    return 0
  else
    return listsum_r(p.next) + p.data
  end
end
```

動かすコード

```ruby
p listsum_r(Cell.new(1, Cell.new(2, Cell.new(3, nil))))
```

表示

```
6
```

(E)　data に数が入った単連結リストを受け取り、1番目、3番目、5番目、…（奇数番目）のセルの data だけを合計して返すメソッド listoddsum を書け。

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

動かすコード

```ruby
q = Cell.new(1, Cell.new(2, Cell.new(3, Cell.new(4, Cell.new(5, nil)))))
p listoddsum(q)
p listoddsum(Cell.new(1, Cell.new(2, nil)))
```

表示

```
9
1
```


例　リストを作る・使う（模擬試験の問題の完成コード）

前提のコード

```ruby
Cell = Struct.new(:data, :next)
```

(A)　整数 n を受け取り、data が n-1, n-2, …, 0 の順に並ぶリストをループで作って返すメソッド nlist1 を書け。

```ruby
def nlist1(n)
  p = nil
  n.times do |i|
    p = Cell.new(i, p)
  end
  return p
end
```

動かすコード

```ruby
q = nlist1(3)
while q != nil do
  print(q.data)
  q = q.next
end
puts
```

表示

```
210
```

(B)　整数 n を受け取り、data が n, n-1, …, 1 の順に並ぶリストを再帰で作って返すメソッド nlist1_r を書け。

```ruby
def nlist1_r(n)
  if n <= 0
    return nil
  else
    return Cell.new(n, nlist1_r(n-1))
  end
end
```

動かすコード

```ruby
q = nlist1_r(3)
while q != nil do
  print(q.data)
  q = q.next
end
puts
```

表示

```
321
```

(C)　単連結リストを受け取り、各セルの data を順に並べた配列を返すメソッド ltoa を書け。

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

動かすコード

```ruby
p ltoa(Cell.new(1, Cell.new(2, Cell.new(3, nil))))
p ltoa(nil)
```

表示

```
[1, 2, 3]
[]
```

(D)　単連結リストを受け取り、data を最後のセルから逆順に1行ずつ表示するメソッド revprint_r を再帰で書け。

```ruby
def revprint_r(p)
  if p != nil
    revprint_r(p.next)
    puts(p.data)
  end
end
```

動かすコード

```ruby
revprint_r(Cell.new('A', Cell.new('B', Cell.new('C', nil))))
```

表示

```
C
B
A
```


### 発展（完全編）

完全編にも試験範囲があります（Students' GUIDE）。完全編で ex が付いている節のうち Ruby の分は、#1 の「printf による表示の制御」「桁落ちに関する検討」と、#7 の「基本的な整列アルゴリズム：挿入ソート」です。挿入ソートの問題は第7回の「選択ソートと挿入ソート」の (C)(D) に入れました。ここでは、完全編の例題から作ったシャッフルの問題を載せます。

挿入ソートは、先頭から順に要素を取り出し、それより前の整列済みの部分の正しい位置に入れていく方法です。入れる位置より後ろの要素は1つずつ後ろにずらします。シャッフルは、配列の後ろから順に「i 番目」と「0〜i 番目からランダムに選んだもの」を入れ替える方法です。

例　シャッフル（模擬試験の問題の完成コード）

前提のコード

```ruby
def swap(a, i, j)
  x = a[i]
  a[i] = a[j]
  a[j] = x
end
```

(A)　swap はできているものとする。配列 a を後ろから順に、i 番目と「0〜i 番目のどれか（乱数で選ぶ）」を入れ替えてシャッフルするメソッド shuffle を書け。

```ruby
def shuffle(a)
  (a.length-1).step(1, -1) do |i|
    swap(a, i, rand(i+1))
  end
end
```

動かすコード

```ruby
a = [1, 2, 3, 4, 5]
shuffle(a)
p a
```

表示

```
[1, 2, 3, 4, 5] を並べ替えたもの（毎回違う。10000 回試して、5 が最後に残る割合がほぼ 1/5 になることを確かめた）
```


## ページにするときのメモ

- 「例」の囲みは折りたたみ（最初は閉じた状態）にする。
- 例のコードと表示は、Ruby 3.3 で実際に動かして確かめたもの。乱数を使う例は、表示が毎回変わるため結果の範囲だけを書いた。

