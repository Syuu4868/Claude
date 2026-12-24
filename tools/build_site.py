"""使い方: python3 tools/build_site.py
site/index.html の並びを正として、全ページに共通の部品を入れ、一覧と検索のデータを作り直す。何度実行しても同じ結果になる。
  - 各ページ: site.css / site.js の読み込み、ページの終わりの前後のノートへのリンク、id の無い見出しへの id
  - site/pages.json（科目・番号・題名の一覧）、site/search.json（見出しごとの本文）
  - site/index.html の科目数・ページ数
ノートを足したら index.html に1行足して、これを実行する。"""
import re,html,json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
rd=lambda f:open(os.path.join(R,f)).read()
def wr(f,s):
    p=os.path.join(R,f)
    if not os.path.exists(p) or open(p).read()!=s: open(p,'w').write(s); return 1
    return 0
def text(h):
    h=re.sub(r'<(script|style|svg|mjx-container|button|rt|rp)\b.*?</\1>',' ',h,flags=re.S)
    h=re.sub(r'</?(p|li|div|td|th|tr|h\d|br|pre|summary|dt|dd)\b[^>]*>',' ',h); h=html.unescape(re.sub(r'<[^>]+>','',h))
    def tex(m):
        t=re.sub(r'\\(alpha|beta|gamma|lambda|theta|pi|infty|sum|int|lim|log|sin|cos|tan|exp|sqrt|sup|max|min)\b',r' \1 ',m.group(1)); t=re.sub(r'\\[a-zA-Z]+|\\.|[{}$&]',' ',t); return t if len(t)<60 else ' '
    h=re.sub(r'\\\((.*?)\\\)',tex,h,flags=re.S); h=re.sub(r'\\\[.*?\\\]',' ',h,flags=re.S)
    return re.sub(r'\s+',' ',h).strip()
ix=rd('index.html'); pages=[]
for sec in re.findall(r'<details class="part.*?(?=<!-- |</main>)',ix,re.S):
    subj=text(re.search(r'<h2>(.*?)</h2>',sec).group(1))
    for m in re.finditer(r'<a class="tool[^"]*" href="([^"]+)\.html">(.*?)</a>|<li><div class="no">(.*?)</div><div class="body"><a class="tt" href="([^"]+)\.html">(.*?)</a>(.*?)</li>',sec,re.S):
        if m.group(1): t=m.group(2); d=re.search(r'<small>(.*?)</small>',t); pages.append(dict(f=m.group(1),s=subj,n='',t=text(re.sub(r'<small>.*?</small>','',t)),d=text(d.group(1)) if d else ''))
        else: pages.append(dict(f=m.group(4),s=subj,n=text(m.group(3)),t=text(m.group(5)),d=text(re.sub(r'<span class="pp">.*?</span>','',m.group(6)))))
names=[p['f'] for p in pages]; have={f[:-5] for f in os.listdir(R) if f.endswith('.html')}-{'index'}
if len(set(names))!=len(names) or set(names)!=have: sys.exit(f'一覧とファイルが合わない: {set(names)^have}')
search=[]; ch=0
for i,p in enumerate(pages):
    s=rd(p['f']+'.html')
    s=re.sub(r'\n?<!-- site -->.*?<!-- /site -->','',s,flags=re.S)
    s=re.sub(r'\n?<!-- pgn -->.*?<!-- /pgn -->','',s,flags=re.S)
    # 言語・文字コード・スマホ幅の指定が抜けていたら足す
    if 'lang="ja"' not in s[:4000]: s=re.sub(r'<html(?=[ >])','<html lang="ja"',s,count=1)
    if not re.search(r'<meta charset',s[:900],re.I) or not re.search(r'name="?viewport',s[:900]): sys.exit(f'{p["f"]}: charset か viewport が無い')
    # 見出しの id（script・style の中は触らない）
    n=0
    def hid(m):
        global n
        if m.group(1) is None: return m.group(0)
        if re.search(r'\bid=',m.group(2)): return m.group(0)
        n+=1; return f'<{m.group(1)} id="sx-{n}"{m.group(2)}>'
    ids=[int(x) for x in re.findall(r'id="sx-(\d+)"',s)]; n=max(ids,default=0)
    s=re.sub(r'<(?:script|style)\b.*?</(?:script|style)>|<(h[23])\b([^>]*)>',hid,s,flags=re.S)
    prev=pages[i-1] if i and pages[i-1]['s']==p['s'] else None
    nxt=pages[i+1] if i+1<len(pages) and pages[i+1]['s']==p['s'] else None
    e=lambda x:html.escape(x,quote=False); cell=lambda q,c,l:f'<a class="{c}" href="{q["f"]}.html"><small>{l}　{e(q["n"])}</small>{e(q["t"])}</a>' if q else ''
    pg='' if 'class="pager"' in s or not(prev or nxt) else '<div class="pg2">'+cell(prev,'pv','前')+cell(nxt,'nx','次')+'</div>'
    nav=f'\n<!-- pgn --><nav class="pgn" aria-label="前後のノート">{pg}</nav><!-- /pgn -->' if pg else ''
    k=s.rindex('</main>'); s=s[:k]+nav+s[k:]
    k=s.index('</body>') if '</body>' in s else len(s)
    k=s.rindex('</main>')+7
    s=s[:k]+'\n<!-- site --><link rel="stylesheet" href="site.css"><script src="site.js"></script><!-- /site -->'+s[k:]
    ch+=wr(p['f']+'.html',s)
    m0=re.search(r'<main\b',s).start(); body=re.sub(r'<!-- pgn -->.*?<!-- /pgn -->','',s[m0:s.rindex('</main>')],flags=re.S)
    body=re.sub(r'<(script|style|svg|mjx-container)\b.*?</\1>',' ',body,flags=re.S); body=re.sub(r'<nav\b.*?</nav>',' ',body,flags=re.S)
    parts=re.split(r'<(h[23])\b([^>]*)>(.*?)</\1>',body,flags=re.S)
    search.append(dict(f=p['f'],id='',h=p['t'],t=p['d']))
    for a,b,h,t in zip(parts[1::4],parts[2::4],parts[3::4],parts[4::4]):
        i_=re.search(r'\bid="?([^"\s>]+)',b).group(1); h=text(h); t=text(t)
        if not h: continue
        for q in range(0,max(1,len(t)),1500): search.append(dict(f=p['f'],id=i_,h=h,t=t[q:q+1500]))
line=lambda L:'[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in L)+'\n]\n'
wr('pages.json',line(pages)); wr('search.json',line(search))
ns=len(re.findall(r'<details class="part ',ix))
wr('index.html',re.sub(r'<!-- cnt -->.*?<!-- /cnt -->',f'<!-- cnt -->{ns}科目・{len(pages)}ページ<!-- /cnt -->',ix))
print('ページ',len(pages),'書き換え',ch,'検索',len(search),'件',os.path.getsize(os.path.join(R,'search.json'))//1024,'KB')
