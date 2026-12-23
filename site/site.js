/* 授業ノート共通の部品。どのページにも同じものが入る。
   右下の「メニュー」（検索・このページの目次・この科目の一覧）、読み終えた印、続きから読むための記録。
   記録はこのブラウザの中（localStorage の note-visits / note-done）だけに残る。 */
(function(){
'use strict';
const slug=(location.pathname.split('/').pop()||'index.html').replace(/\.html$/,'')||'index';
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))||d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}}};
const el=(t,a,...c)=>{const e=document.createElement(t);for(const k in a||{})k==='class'?e.className=a[k]:e.setAttribute(k,a[k]);e.append(...c);return e};
const getJSON=(()=>{const m={};return u=>m[u]||(m[u]=fetch(u).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(e=>{delete m[u];throw e}))})();

/* 全角・半角、大文字・小文字、カタカナ・ひらがなの違いを無視して探す */
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));
async function search(q){
  const words=norm(q).split(/\s+/).filter(Boolean);if(!words.length)return[];
  const [pages,secs]=await Promise.all([getJSON('pages.json'),getJSON('search.json')]);
  const P={};pages.forEach(p=>P[p.f]=p);const out=[];
  for(const s of secs){
    const p=P[s.f];if(!p)continue;
    s.nh=s.nh||norm(s.h);s.nt=s.nt||norm(s.t);p.np=p.np||norm(p.s+' '+p.n+' '+p.t+' '+(p.d||''));
    let sc=0,ok=true;
    for(const w of words){const a=s.nh.includes(w),b=s.nt.includes(w),c=p.np.includes(w);
      if(!a&&!b&&!c){ok=false;break}sc+=(a?12+(s.nh.startsWith(w)?4:0):0)+(b?3:0)+(c?(s.id?1:14):0)}
    if(ok&&words.some(w=>s.nh.includes(w)||s.nt.includes(w)||!s.id))out.push({s,p,sc});
  }
  out.sort((a,b)=>b.sc-a.sc);
  const per={},seen={},r=[];for(const o of out){const k=o.s.f+'#'+o.s.id;if(seen[k])continue;seen[k]=1;per[o.s.f]=(per[o.s.f]||0)+1;if(per[o.s.f]<=3)r.push(o)}
  r.total=r.length;return r;
}
function mark(text,words){
  const f=document.createDocumentFragment();const n=norm(text);let best=-1,w='';
  if(n.length===text.length)for(const x of words){const i=n.indexOf(x);if(i>=0&&(best<0||i<best)){best=i;w=x}}
  if(best<0){f.append(text);return f}
  f.append(text.slice(0,best),el('mark',{},text.slice(best,best+w.length)),text.slice(best+w.length));return f;
}
function excerpt(o,words){const t=o.s.t,n=norm(t);let i=-1;for(const w of words){i=n.indexOf(w);if(i>=0)break}
  const a=Math.max(0,i-22);return(a?'…':'')+t.slice(a,a+90)+(t.length>a+90?'…':'')}
/* 検索欄 input と結果欄 box をつなぐ */
function bindSearch(input,box,after){
  let t=0,seq=0;const run=async()=>{
    const q=input.value.trim(),my=++seq;if(!q){box.replaceChildren();after&&after(false);return}
    after&&after(true);let r;
    if(!box.childElementCount)box.replaceChildren(el('p',{class:'ns-msg'},'探しています'));
    try{r=await search(q)}catch(e){if(my===seq)box.replaceChildren(el('p',{class:'ns-msg'},'検索のデータを読み込めませんでした。通信を確かめて、もう一度入力してください。'));return}
    if(my!==seq)return;const words=norm(q).split(/\s+/).filter(Boolean);
    if(!r.length){box.replaceChildren(el('p',{class:'ns-msg'},'「'+q+'」は見つかりませんでした。短い言葉や別の言い方で試してください。数式の中の文字は探せません。'));return}
    const ul=el('ul',{class:'ns-res'});
    r.slice(0,40).forEach(o=>{const a=el('a',{href:o.s.f+'.html'+(o.s.id?'#'+o.s.id:'')});
      const h=el('span',{class:'ns-h'});h.append(mark(o.s.id?o.s.h:o.p.t,words));
      const x=el('span',{class:'ns-x'});if(o.s.t)x.append(mark(excerpt(o,words),words));
      a.append(el('span',{class:'ns-p'},o.p.s+'　'+o.p.n+(o.s.id?'　'+o.p.t:'')),h,x);ul.append(el('li',{},a))});
    box.replaceChildren(el('p',{class:'ns-msg',role:'status'},r.length>40?r.length+'件のうち40件':r.length+'件'),ul);
  };
  input.addEventListener('input',()=>{clearTimeout(t);t=setTimeout(run,160)});
  input.addEventListener('focus',()=>{getJSON('pages.json').catch(()=>{});getJSON('search.json').catch(()=>{})},{once:true});
  if(input.value)run();
}
const done=()=>store.get('note-done',{});
window.Note={slug,store,getJSON,search,bindSearch,el,done};

/* 折りたたみの中へのリンクは、開いてから移動する */
function reveal(){let id='';try{id=decodeURIComponent(location.hash.slice(1))}catch(e){}
  const t=id&&document.getElementById(id);if(!t)return;let p=t,o=false;
  while(p){if(p.tagName==='DETAILS'&&!p.open){p.open=true;o=true}p=p.parentElement}
  if(o)t.scrollIntoView()}
addEventListener('hashchange',reveal);
if(slug==='index'){reveal();return}

/* 続きから読むための記録（最後に見ていた見出しも残す） */
const heads=()=>[...document.querySelectorAll('main h2[id],main h3[id],.wrap h2[id],.wrap h3[id]')].filter((h,i,a)=>a.indexOf(h)===i&&!h.closest('#nm,.pgn'));
function visit(){const v=store.get('note-visits',{});let at='',hd='';
  if(scrollY>400)for(const h of heads()){if(h.getClientRects().length&&h.getBoundingClientRect().top<140){at=h.id;hd=h.textContent.trim().replace(/\s+/g,' ').slice(0,40)}}
  v[slug]={t:Date.now(),at,h:hd};const k=Object.keys(v).sort((a,b)=>v[b].t-v[a].t).slice(0,30);const n={};k.forEach(x=>n[x]=v[x]);store.set('note-visits',n)}
let vt=0;const later=()=>{clearTimeout(vt);vt=setTimeout(visit,800)};
addEventListener('scroll',later,{passive:true});addEventListener('pagehide',visit);

function ready(){
  reveal();visit();
  /* 読み終えた印 */
  const b=document.getElementById('pg-done');
  if(b){const show=()=>{const on=!!done()[slug];b.setAttribute('aria-pressed',on);b.textContent=on?'読み終えました（押すと取り消し）':'このページを読み終えた'};
    b.hidden=false;show();b.addEventListener('click',()=>{const d=done();d[slug]?delete d[slug]:d[slug]=Date.now();store.set('note-done',d);show()})}
  /* メニュー */
  const open=el('button',{type:'button',id:'nm-open','aria-haspopup':'dialog'},'メニュー');
  const dlg=el('dialog',{id:'nm','aria-label':'メニュー'});
  const input=el('input',{type:'search',id:'nm-q',placeholder:'全ノートから探す','aria-label':'全ノートから探す',autocomplete:'off',enterkeyhint:'search'});
  const close=el('button',{type:'button',id:'nm-close',autofocus:''},'閉じる');
  const res=el('div',{id:'nm-res'}),rest=el('div',{id:'nm-rest'});
  dlg.append(el('div',{class:'nm-top'},input,close),res,rest);document.body.append(open,dlg);
  bindSearch(input,res,on=>rest.hidden=on);
  let built=false;
  open.addEventListener('click',()=>{
    if(!built){built=true;
      rest.append(el('p',{class:'nm-home'},el('a',{href:'index.html'},'ホームページへ')));
      const hs=heads();
      if(hs.length>1){const ul=el('ul',{class:'nm-l'});hs.forEach(h=>{const c=h.cloneNode(true);c.querySelectorAll('mjx-assistive-mml,script,button').forEach(x=>x.remove());
          const m=c.querySelector('mjx-container,svg');const a=el('a',{href:'#'+h.id});if(m){c.removeAttribute('id');a.append(...c.childNodes)}else a.textContent=c.textContent.trim();
          a.addEventListener('click',()=>{dlg.close();setTimeout(reveal,0)});ul.append(el('li',{class:h.tagName==='H3'?'s':''},a))});
        rest.append(el('h2',{},'このページの目次'),ul)}
      const sib=el('div');rest.append(sib);
      getJSON('pages.json').then(ps=>{const me=ps.find(p=>p.f===slug);if(!me)return;const d=done(),ul=el('ul',{class:'nm-l'});
        ps.filter(p=>p.s===me.s).forEach(p=>{const a=el('a',{href:p.f+'.html'},el('span',{class:'no'},p.n),p.t);if(p.f===slug)a.setAttribute('aria-current','page');
          const li=el('li',{},a);if(d[p.f])a.append(el('span',{class:'dn'},'読了'));ul.append(li)});
        sib.append(el('h2',{},me.s+'のノート'),ul)}).catch(()=>{});
    }
    dlg.showModal?dlg.showModal():dlg.setAttribute('open','');dlg.scrollTop=0});
  close.addEventListener('click',()=>dlg.close());
  dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
}
document.readyState==='loading'?addEventListener('DOMContentLoaded',ready):ready();
})();
