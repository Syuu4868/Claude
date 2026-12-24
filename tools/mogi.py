"""基礎プロ期末の模擬試験ページ site/kisopro-kimatsu-mogi.html を作る。
使い方: python3 tools/mogi.py tests.json
  1. tools/mogi_data.py で問題集ページ2つから問題データを取り出す（正解の1つ目が元データと同じかも調べる）
  2. 問題集ページの見た目（CSS）をそのまま使い、tools/mogi.js（試験の動き）を入れる
tests.json は notes/exam/src の ruby_q / c_q から作る（given・test・expect・ans0）。"""
import re, sys, json, os, subprocess
T = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(T, '..', 'site') + '/'
subprocess.run([sys.executable, os.path.join(T, 'mogi_data.py'), sys.argv[1], '/tmp/mogi-data.json'], check=True)
data = json.load(open('/tmp/mogi-data.json'))
src = open(SITE + 'kisopro-kimatsu-ruby-mondai.html').read()
head = src[:src.find('</style></head>') + 8]
head = re.sub(r'<title>.*?</title>', '<title>期末対策 模擬試験（本番形式）</title>', head)
styles = re.findall(r'</details></section>\s*(<style>.*?</style>)', src, re.S)[0]
runner = re.search(r'<script type="text/plain" id="runner-rb">(.*?)</script>', open(SITE + 'kisopro-01.html').read(), re.S).group(1)
runner = runner[:runner.find('FP_QUIT')] + '''def __mg_run
  prog = JS.global[:__mgProg].to_s
  begin
    eval(prog, TOPLEVEL_BINDING, "mogi.rb", 1)
    $fp_out.take
  rescue SystemExit
    $fp_out.take
  rescue StandardError, ScriptError, SystemStackError => e
    $fp_out.take + __fp_err(e) + "\\n"
  end
end
'''
css = '''<style>
.cnt{font-weight:700;color:var(--accent);margin:.2rem 0 1rem}
.panel{border:1px solid var(--rule);border-radius:6px;background:var(--paper);padding:.8rem 1rem;margin:1rem 0}
.panel h2{margin:.2rem 0 .6rem;font-size:1.15rem;border:0;padding:0}
.row{margin:.7rem 0}.row>b{display:block;font-size:.92rem;margin-bottom:.2rem}
.grp{display:flex;flex-wrap:wrap;gap:.2rem .9rem;margin:.2rem 0 .4rem}.grp>b{flex-basis:100%;font-size:.85rem;color:var(--muted)}
.ck{display:inline-flex;align-items:center;gap:.35rem;min-height:36px;cursor:pointer}.ck input{width:18px;height:18px;accent-color:var(--accent)}
select{min-height:40px;font:inherit;font-size:.95rem;padding:0 .5rem;border:1px solid var(--rule);border-radius:4px;background:var(--bg);color:var(--fg);max-width:100%}
.mgb{min-height:44px;padding:0 18px;border:1px solid var(--accent);border-radius:4px;background:var(--accent);color:var(--bg);font:inherit;font-weight:700;cursor:pointer}
.mgb:disabled{opacity:.45;cursor:default}.mgb.sub,.sm{background:var(--paper);color:var(--fg);border-color:var(--rule);font-weight:400}
.sm{min-height:36px;padding:0 12px;border:1px solid var(--rule);border-radius:4px;font:inherit;font-size:.88rem;cursor:pointer}
.qk{display:flex;flex-wrap:wrap;gap:6px;margin:.3rem 0}
.top{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--rule);padding:.4rem 0;display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1rem}
#mg-clock{font-weight:700;font-variant-numeric:tabular-nums}#mg-clock.low{color:#c62828}#mg-prog{color:var(--muted);font-size:.9rem}
.nav{display:flex;flex-wrap:wrap;gap:4px;margin:.6rem 0}.nav button{min-width:36px;min-height:36px;border:1px solid var(--rule);border-radius:4px;background:var(--paper);color:var(--fg);font:inherit;font-size:.85rem;cursor:pointer}
.nav button.ans{background:var(--thmbg);border-color:var(--thm)}.nav button[aria-current=true]{outline:2px solid var(--accent);outline-offset:1px;font-weight:700}
.mq{border:1px solid var(--rule);border-radius:6px;padding:.2rem .8rem .8rem;margin:.6rem 0}.mqh{display:flex;flex-wrap:wrap;align-items:center;gap:.2rem .7rem;padding:.6rem 0;border-bottom:1px solid var(--rule)}
.mq .qb{padding:.2rem 0}.mvs{display:flex;flex-wrap:wrap;gap:8px;margin:.8rem 0}
.total{font-size:1.6rem;font-weight:700;margin:.2rem 0}
.rv{margin:.5rem 0;border:1px solid var(--rule);border-radius:6px}.rv>summary{display:flex;flex-wrap:wrap;align-items:center;gap:.2rem .7rem;padding:.6rem .8rem;min-height:48px;cursor:pointer;line-height:1.5}
.rv .mk{font-size:1.5rem;line-height:1;color:#c62828;width:1.6rem;text-align:center}.rv[open]>summary{border-bottom:1px solid var(--rule)}.rvb{padding:.2rem .8rem .8rem}
.qtext{font-size:.95rem;color:var(--fg)}.qtext .opt{display:none}
pre.code{background:var(--exbg);border-radius:4px;padding:.6rem .8rem;overflow-x:auto;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.86rem;line-height:1.6;white-space:pre}
.dif .ln{display:block}.dif .g2{display:inline-block;width:1.6em;color:var(--accent);font-weight:700}.dif .ex{background:rgba(198,40,40,.13);text-decoration:line-through;text-decoration-color:rgba(198,40,40,.7)}.dif .mi{background:rgba(46,125,79,.16)}
.why{margin:.4rem 0 .8rem;padding-left:1.3rem;font-size:.93rem}.kai2{margin:.6rem 0}.kai2 .alt{font-size:.9rem;color:var(--muted)}
.runb{margin:.6rem 0}.runb>button{min-height:40px;padding:0 14px;border:1px solid var(--rule);border-radius:4px;background:var(--paper);color:var(--fg);font:inherit;font-size:.9rem;cursor:pointer}
.res.ng{color:#c62828}.legend2{font-size:.88rem;color:var(--muted)}.legend2 span{padding:0 .3rem;border-radius:3px}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .rv .mk,:root:not([data-theme=light]) #mg-clock.low,:root:not([data-theme=light]) .res.ng{color:#ff8a80}}
:root[data-theme=dark] .rv .mk,:root[data-theme=dark] #mg-clock.low,:root[data-theme=dark] .res.ng{color:#ff8a80}
[hidden]{display:none!important}
</style>'''
main = '''<body><main>
<a class="home" href="index.html">ホームページへ</a>
<header><div class="meta">基礎プログラミングおよび演習　期末試験対策（並べ替え問題）</div><h1>期末対策 模擬試験（本番形式）</h1>
</header>
<p class="cnt" id="mg-count"></p>
<p>Ruby と C の問題集（全160問）から範囲と問題数を選んで、本番と同じように通しで解きます。途中では答えを見せず、終わってからまとめて採点します。採点は本番と同じで、正解に一致すれば2点、1か所の挿入・削除・変更・隣どうしの入れ替えで正解になれば1点です。教科書の PDF は本番でも見てよいので、ここでも見ながら解いてかまいません。</p>
<p>終わったあとは、自分の並べ方と近い正解を1行ずつ見比べられます。正解に使わない行（ひっかけ）や足りない行に印が付き、Ruby の問題は自分の並べ方をページ上で動かして、正解の出力と比べられます。間違えた問題はこのブラウザに記録されるので、あとで「前に間違えた問題だけ」で解き直せます。</p>
<section class="panel" id="mg-setup"><h2>出題の設定</h2>
<div class="row"><b>範囲（かっこ内は問題数）</b><div class="qk"><button type="button" class="sm" id="mg-all">全部</button><button type="button" class="sm" id="mg-ruby">Ruby だけ</button><button type="button" class="sm" id="mg-c">C だけ</button></div><div id="mg-rnd"></div></div>
<div class="row"><b>難しさ</b><div class="grp" id="mg-lv"></div></div>
<div class="row"><b>出す問題</b><select id="mg-only"><option value="all">条件に合う問題全部から</option><option value="wrong">前に間違えた問題（△・×）だけ</option><option value="new">まだ解いていない問題だけ</option></select></div>
<div class="row"><b>問題数</b><select id="mg-num"><option value="10">10問</option><option value="20" selected>20問</option><option value="30">30問</option><option value="all">条件に合う全部</option></select></div>
<div class="row"><b>制限時間</b><select id="mg-time"><option value="per">1問あたり2分</option><option value="30">30分</option><option value="60">60分</option><option value="90">90分</option><option value="none">なし（経過時間だけ表示）</option></select></div>
<div class="row"><label class="ck"><input type="checkbox" id="mg-easy" checked>易しい問題から順に並べる（本番も易しい問題から解くのがすすめられています）</label></div>
<p id="mg-pool" class="hint"></p>
<button type="button" class="mgb" id="mg-start">始める</button>
<div id="mg-hist" hidden></div>
</section>
<section id="mg-exam" hidden>
<div class="top"><span id="mg-clock"></span><span id="mg-prog"></span></div>
<div class="nav" id="mg-nav" aria-label="問題の一覧"></div>
<div id="mg-qs"></div>
<p class="hint">選択肢の行をドラッグしてコード領域に置きます（スマホでは左端の記号をつまむか、行を押すだけでも入ります）。同じ行を何度でも使えます。解答欄に「アエタ」のように記号を打っても並びます。上の番号で好きな問題へ移れます。</p>
<div class="mvs"><button type="button" class="mgb sub" id="mg-prev">前の問題</button><button type="button" class="mgb sub" id="mg-next">次の問題</button><button type="button" class="mgb" id="mg-end">終了して採点する</button></div>
</section>
<section id="mg-result" hidden>
<h2>結果</h2>
<p class="total" id="mg-total"></p><p id="mg-sum"></p>
<p class="legend2">見比べの印：<span class="dif"><span class="ex">赤い取り消し線</span></span> は正解と違う行、<span class="dif"><span class="mi">緑</span></span> は足りない行です。</p>
<div id="mg-list"></div>
<div class="mvs"><button type="button" class="mgb" id="mg-again">設定に戻って、もう一度</button></div>
</section>
</main>'''
js = open(os.path.join(T, 'mogi.js')).read()
dj = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
page = head + '\n' + styles + '\n' + css + '\n</head>' + main + \
    '\n<script type="application/json" id="mg-data">' + dj + '</script>\n<script type="text/plain" id="mg-runner">' + runner + '</script>\n<script>\n' + js + '</script>\n</body></html>\n'
open(SITE + 'kisopro-kimatsu-mogi.html', 'w').write(page)
print('kisopro-kimatsu-mogi.html', len(page) // 1024, 'KB', len(data), '問')
