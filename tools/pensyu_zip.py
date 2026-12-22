"""P演習ページに zip（コード例をメモなしでまとめたもの）を足す。
使い方: python3 tools/pensyu_zip.py site/pensyu-01.html ...
ページごとに site/pensyuNN-code.json を作り、</header> の直後にダウンロード欄を入れる（入っていれば作り直す）。"""
import re,sys,json,html,os
def strip_comment(l):
    q=None; st=[]; i=0
    while i<len(l):
        ch=l[i]
        if q:
            if ch=='\\': i+=2; continue
            if q=='"' and ch=='#' and l[i+1:i+2]=='{': st.append('"'); q=None; i+=2; continue
            if ch==q: q=None
            i+=1; continue
        if ch in '"\'': q=ch
        elif ch=='{': st.append('{')
        elif ch=='}':
            if st and st.pop()=='"': q='"'
        elif ch=='#': return l[:i].rstrip(),True
        i+=1
    return l.rstrip(),False
def clean(code):
    out=[]
    for l in code.split('\n'):
        s,c=strip_comment(l)
        if c and not s.strip(): continue
        out.append(s)
    return '\n'.join(out).strip('\n')+'\n'
def text(pre): return html.unescape(re.sub(r'<[^>]+>','',pre))
if __name__=='__main__':
  for path in sys.argv[1:]:
          s=open(path,encoding='utf-8').read()
          s=re.sub(r'\n?<!-- zipdl -->.*?<!-- /zipdl -->\n?','\n',s,flags=re.S)
          nn=re.search(r'pensyu-(\d+)',path).group(1); folder=f'pensyu{nn}'
          files=[]
          parts=re.split(r'<details class="exr" id="ex-([a-z]\d+)">',s)
          ex=list(zip(parts[1::2],parts[2::2]))
          if ex:
              for eid,body in ex:
                  pres=re.findall(r'class="lbl">([^<]*)</[a-z0-9]+>\s*(?:<div[^>]*>\s*)?<pre>(.*?)</pre>',body,re.S)
                  b=0
                  for lab,pre in pres:
                      if lab=='コード例': files.append((f'{folder}/{eid}.rb',clean(text(pre))))
                      elif lab.startswith('別解'):
                          b+=1; files.append((f'{folder}/{eid}-betsu{"" if b==1 else b}.rb',clean(text(pre))))
          else:
              for m in re.finditer(r'<h3[^>]*>\s*(E\d+)(.*?)(?=<h3|<h2|$)',s,re.S):
                  pre=re.search(r'<h4[^>]*>コード例</h4>\s*(?:<div[^>]*>\s*)?<pre[^>]*>(.*?)</pre>',m.group(2),re.S)
                  if pre: files.append((f'{folder}/{m.group(1).lower()}.rb',clean(text(pre.group(1)))))
          assert files, path
          js=f'pensyu{nn}-code.json'
          json.dump(files,open(os.path.join(os.path.dirname(path),js),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
          names='、'.join(os.path.basename(f) for f,_ in files)
          box=f'''<!-- zipdl -->
      <div class="zipdl" id="zipdl" data-zip="{folder}.zip" data-src="{js}" style="border:1px solid var(--line);background:var(--surface,var(--bg));padding:12px 14px;margin:16px 0 18px;font-size:14px">
      <p style="margin:0 0 6px"><b>この回のコード例をまとめた zip（{folder}.zip、{len(files)}ファイル）</b></p>
      <p style="margin:0 0 8px;color:var(--muted)">下の各課題のコード例を、課題ごとに1ファイルにしたものです。# から行末までのメモは外してあります。irb で load "ファイル名" してから呼んで確かめられます。中身: {names}</p>
      <button type="button" id="zipdl-btn" hidden style="font:inherit;font-size:14px;padding:6px 14px;border:1px solid var(--line);background:var(--bg);color:var(--ink,inherit);border-radius:3px;cursor:pointer">{folder}.zip をダウンロード</button> <span id="zipdl-msg" style="color:var(--muted);font-size:13px"></span>
      </div>
      <script src="zipdl.js"></script>
      <!-- /zipdl -->'''
          k=s.find('</header>')+len('</header>')
          s=s[:k]+'\n'+box+s[k:]
          open(path,'w',encoding='utf-8').write(s)
          print(path,len(files),names)
