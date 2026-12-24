"""基礎プロ期末の模擬試験ページ用に、問題集ページ（kisopro-kimatsu-*-mondai.html）から問題データを取り出す。
使い方: python3 tools/mogi_data.py tests.json out.json
tests.json は notes/exam/src の ruby_q / c_q から作った given・test・expect・ans0 の並び（問題番号順）。"""
import re, sys, json, html
SITE = __file__.rsplit('/tools/', 1)[0] + '/site/'
tests = json.load(open(sys.argv[1]))
out = []
for lang, fn in [('ruby', 'kisopro-kimatsu-ruby-mondai.html'), ('c', 'kisopro-kimatsu-c-mondai.html')]:
    s = open(SITE + fn).read()
    body = s[s.find('<h2 id="r1">'):]
    rnd = topic = ref = ''
    pos = 0
    toks = re.finditer(r'<h2 id="r\d+">(.*?)</h2>|<h3 id="sx-\d+">(.*?)</h3>|<p class="ref">(.*?)</p>|<details class="q" id="q(\d+)"', body)
    qs = []
    for m in toks:
        if m.group(1): rnd = m.group(1)
        elif m.group(2): topic = m.group(2)
        elif m.group(3): ref = m.group(3)
        else: qs.append((m.start(), int(m.group(4)), rnd, topic, ref))
    for i, (st, n, rnd, topic, ref) in enumerate(qs):
        en = body.find('</details></div></details>', st) + len('</details></div></details>')
        q = body[st:en]
        head = re.match(r'<details class="q" id="q\d+" data-lv="(.)" data-ans="([^"]*)">', q)
        gy = re.search(r'<b class="gy">(.*?)</b>', q).group(1)
        qn = re.search(r'<span class="qn">(.*?)</span>', q).group(1)
        qb = q[q.find('<div class="qb">') + 16:q.find('<div class="wk"></div>')].strip()
        opts = [(k, html.unescape(c)) for k, c in re.findall(r'<li data-k="(.)"><b>.</b><code>(.*?)</code></li>', q)]
        kai = q[q.find('<details class="kai"><summary>答えを見る</summary>') + len('<details class="kai"><summary>答えを見る</summary>'):q.rfind('</details></div></details>')]
        t = tests[lang][n - 1]
        ans = head.group(2).split(' ')
        T = dict(opts)
        a0 = [T[k] for k in ans[0]]
        assert a0 == t['ans0'], (lang, n, a0, t['ans0'])
        refurl = re.search(r'href="([^"]+)"', ref)
        out.append(dict(id=('r' if lang == 'ruby' else 'c') + str(n), lang=lang, n=n, rnd=rnd, topic=topic, lv=head.group(1), ans=ans,
                        title=gy, qn=qn, qb=qb, opts=opts, kai=kai, src=fn + '#q' + str(n),
                        given=t['given'] if lang == 'ruby' else '', test=t['test'] if lang == 'ruby' else '', expect=t['expect'] if lang == 'ruby' else ''))
print(len(out))
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
