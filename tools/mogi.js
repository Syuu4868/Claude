(function(){
/* ---------- 共通 ---------- */
var D=JSON.parse(document.getElementById('mg-data').textContent);
var EXAM=new Date(2027,1,11);
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
function btn(x,f,c){var b=el('button',c,x);b.type='button';b.addEventListener('click',f);return b}
function $(id){return document.getElementById(id)}
var store={get:function(k,d){try{var v=localStorage.getItem('kpmogi-'+k);return v?JSON.parse(v):d}catch(e){return d}},
 set:function(k,v){try{localStorage.setItem('kpmogi-'+k,JSON.stringify(v))}catch(e){}}};
/* a を1か所だけ（挿入・削除・変更・隣どうしの入れ替え）直すと b になるか */
function near(a,b){var i=0,n=a.length,m=b.length;if(Math.abs(n-m)>1)return false;while(i<n&&i<m&&a[i]===b[i])i++;
 if(n===m)return a.slice(i+1)===b.slice(i+1)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2));
 return n>m?a.slice(i+1)===b.slice(i):a.slice(i)===b.slice(i+1)}
function score(q,a){if(q.ans.indexOf(a)>=0)return 2;return q.ans.some(function(b){return near(a,b)})?1:0}
function indent(L){var d=0;return L.map(function(l){var c=/[;{}]|^#|^case|^default/.test(l)&&!/^(def|class|end|if .*[^{]$|elsif|else$)/.test(l),down,up;
  if(c){down=/^\}/.test(l);up=/\{$/.test(l)}else{down=/^(end|else|elsif)\b/.test(l);up=/^(def|class|if|while|else|elsif)\b/.test(l)||/\bdo( \|\w+\|)?$/.test(l)}
  if(down)d=Math.max(0,d-1);var r=d;if(up)d++;return r})}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=a[i];a[i]=a[j];a[j]=x}return a}
function mmss(s){s=Math.max(0,Math.round(s));var m=Math.floor(s/60);return m+'分'+('0'+s%60).slice(-2)+'秒'}

/* ---------- 試験までの日数 ---------- */
(function(){var t=new Date();t.setHours(0,0,0,0);var n=Math.round((EXAM-t)/864e5),c=$('mg-count');
 c.textContent=n>0?'期末試験（2月11日・木）まであと '+n+' 日':n===0?'今日が期末試験です':'期末試験は終わりました'})();

/* ---------- 出題の設定 ---------- */
var RN=[];D.forEach(function(q){if(RN.indexOf(q.rnd)<0)RN.push(q.rnd)});
function rnum(r){return parseInt(r.replace(/[^0-9・]/g,''),10)}
RN.sort(function(a,b){return rnum(a)-rnum(b)});
var box=$('mg-rnd');
function chk(name,val,label,on,parent){var l=el('label','ck'),i=el('input');i.type='checkbox';i.name=name;i.value=val;i.checked=on;l.appendChild(i);l.appendChild(document.createTextNode(label));parent.appendChild(l);i.addEventListener('change',count);return i}
var gR=el('div','grp'),gC=el('div','grp');gR.appendChild(el('b','','Ruby'));gC.appendChild(el('b','','C言語'));
RN.forEach(function(r){var n=D.filter(function(q){return q.rnd===r}).length;chk('rnd',r,r+'（'+n+'）',true,D.some(function(q){return q.rnd===r&&q.lang==='c'})?gC:gR)});
box.appendChild(gR);box.appendChild(gC);
['易','中','難'].forEach(function(v){chk('lv',v,v,true,$('mg-lv'))});
function quick(lang){[].forEach.call(document.querySelectorAll('input[name=rnd]'),function(i){var c=D.some(function(q){return q.rnd===i.value&&q.lang==='c'});i.checked=lang==='all'||(lang==='c')===c});count()}
$('mg-all').addEventListener('click',function(){quick('all')});$('mg-ruby').addEventListener('click',function(){quick('ruby')});$('mg-c').addEventListener('click',function(){quick('c')});
function vals(n){return [].filter.call(document.querySelectorAll('input[name='+n+']'),function(i){return i.checked}).map(function(i){return i.value})}
function pool(){var R=vals('rnd'),L=vals('lv'),only=$('mg-only').value,W=store.get('wrong',{});
 return D.filter(function(q){return R.indexOf(q.rnd)>=0&&L.indexOf(q.lv)>=0&&(only==='all'||(only==='wrong'?W[q.id]:!store.get('done',{})[q.id]))})}
function count(){var p=pool(),W=store.get('wrong',{}),nw=Object.keys(W).length;
 $('mg-pool').textContent='この条件で出せる問題は '+p.length+' 問です。'+(nw?'（前に間違えた問題は全部で '+nw+' 問）':'');
 $('mg-start').disabled=!p.length}
['mg-only','mg-num','mg-time'].forEach(function(i){$(i).addEventListener('change',count)});
count();

/* ---------- 試験 ---------- */
var S=null,tick=null;
$('mg-start').addEventListener('click',function(){
 var p=shuffle(pool()),n=$('mg-num').value;if(n!=='all')p=p.slice(0,+n);
 /* 易しい問題から並べる（本番も易しい問題からが推奨） */
 if($('mg-easy').checked){var o={'易':0,'中':1,'難':2};p.sort(function(a,b){return o[a.lv]-o[b.lv]})}
 var t=$('mg-time').value,lim=t==='none'?0:t==='per'?p.length*120:+t*60;
 S={qs:p,w:[],cur:0,lim:lim,t0:Date.now(),done:false};
 $('mg-setup').hidden=true;$('mg-result').hidden=true;$('mg-exam').hidden=false;
 var area=$('mg-qs');area.textContent='';
 p.forEach(function(q,i){var d=el('div','mq');d.hidden=i>0;
  var h=el('div','mqh');h.appendChild(el('span','lv lv'+['易','中','難'].indexOf(q.lv),q.lv));h.appendChild(el('span','qn','第'+(i+1)+'問　'+q.rnd+'・'+(q.lang==='c'?'C':'Ruby')));h.appendChild(el('b','gy',q.title));d.appendChild(h);
  var b=el('div','qb');b.innerHTML=q.qb;d.appendChild(b);var w=el('div','wk');d.appendChild(w);area.appendChild(d);S.w.push(build(q,w))});
 navDraw();show(0);
 if(tick)clearInterval(tick);tick=setInterval(clock,500);clock();scrollTo(0,$('mg-exam').offsetTop-8)});
function clock(){if(!S||S.done)return;var e=(Date.now()-S.t0)/1000,c=$('mg-clock');
 if(S.lim){var r=S.lim-e;c.textContent='残り '+mmss(r);c.classList.toggle('low',r<=300);if(r<=0){finish(true)}}else c.textContent='経過 '+mmss(e)}
function navDraw(){var n=$('mg-nav');n.textContent='';S.qs.forEach(function(q,i){var b=btn(String(i+1),function(){show(i)});b.setAttribute('aria-current',i===S.cur?'true':'false');
  if(S.w[i].get().length)b.classList.add('ans');b.setAttribute('aria-label','第'+(i+1)+'問'+(S.w[i].get().length?'（解答あり）':''));n.appendChild(b)});
 var a=S.w.filter(function(w){return w.get().length}).length;$('mg-prog').textContent=a+' / '+S.qs.length+' 問に解答'}
function show(i){S.cur=i;[].forEach.call($('mg-qs').children,function(d,j){d.hidden=j!==i});$('mg-prev').disabled=i===0;$('mg-next').disabled=i===S.qs.length-1;navDraw();
 var top=$('mg-exam').getBoundingClientRect().top;if(top<0)scrollTo(0,scrollY+top-8)}
$('mg-prev').addEventListener('click',function(){show(S.cur-1)});$('mg-next').addEventListener('click',function(){show(S.cur+1)});
/* 終了は2回押す（確認の窓は出さない） */
var armed=0;$('mg-end').addEventListener('click',function(){var b=this;
 if(Date.now()-armed<4000){finish(false);return}
 armed=Date.now();var left=S.w.filter(function(w){return !w.get().length}).length;
 b.textContent=(left?'まだ '+left+' 問が空欄です。':'')+'もう一度押すと終了して採点します';
 setTimeout(function(){b.textContent='終了して採点する'},4000)});

/* ---------- 1問の解答欄（問題集ページと同じ操作） ---------- */
var moved=false,lt=0;
function tap(n,f){var x=0,y=0;n.addEventListener('pointerdown',function(e){x=e.clientX;y=e.clientY});
 n.addEventListener('pointerup',function(e){if(e.pointerType==='mouse'||Math.abs(e.clientX-x)+Math.abs(e.clientY-y)>=6)return;lt=Date.now();f()});
 n.addEventListener('click',function(){if(!moved&&Date.now()-lt>700)f()})}
function build(q,w){
 var T={},seq=[],sel=-1;q.opts.forEach(function(o){T[o[0]]=o[1]});
 var ar=el('label','ansr','解答:'),inp=el('input'),list=el('ol','seq'),pick=el('div','pick'),tl=el('div','tl'),res=el('p','res');
 inp.type='text';inp.autocomplete='off';inp.spellcheck=false;ar.appendChild(inp);res.setAttribute('role','status');
 function say(x){res.textContent=x}
 function fill(n,k,d){var g=el('span','g',k);n.appendChild(g);var c=el('code','',T[k]);if(d)c.style.paddingLeft=d*1.2+'em';n.appendChild(c)}
 function draw(keep){list.textContent='';if(!keep)inp.value=seq.join('');
  if(!seq.length)list.appendChild(el('li','emp','選択肢の行を、ここへドラッグするか押して入れます。'));
  var D2=indent(seq.map(function(k){return T[k]}));
  seq.forEach(function(k,i){var li=el('li');li.tabIndex=0;li.setAttribute('role','button');li.setAttribute('aria-pressed',i===sel);fill(li,k,D2[i]);
   var f=function(){sel=sel===i?-1:i;draw();if(list.children[i])list.children[i].focus({preventScroll:true})};tap(li,f);
   li.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();f()}else if(e.key==='Delete'||e.key==='Backspace'){e.preventDefault();seq.splice(i,1);sel=-1;change()}});
   grab(li,k,i);list.appendChild(li)});
  up.disabled=sel<1;dn.disabled=sel<0||sel>=seq.length-1;rm.disabled=cl.disabled=!seq.length}
 function change(){say('');draw();if(S)navDraw()}
 function inside(n,x,y){var r=n.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom}
 function place(y){var L=[].slice.call(list.querySelectorAll('li:not(.emp)'));for(var i=0;i<L.length;i++){var r=L[i].getBoundingClientRect();if(y<r.top+r.height/2)return i}return L.length}
 function grab(n,k,from){n.addEventListener('pointerdown',function(e){
  if(e.button||!e.isPrimary||(e.pointerType!=='mouse'&&!e.target.closest('.g')))return;
  var x0=e.clientX,y0=e.clientY,gh=null,at=-1,id=e.pointerId;
  function clear(){[].forEach.call(list.children,function(c){c.classList.remove('ins','insb')});list.classList.remove('over');pick.classList.remove('del')}
  function mv(v){if(v.pointerId!==id)return;var x=v.clientX,y=v.clientY;if(!gh){if(Math.abs(x-x0)+Math.abs(y-y0)<6)return;gh=el('div','ghost');fill(gh,k,0);document.body.appendChild(gh);if(from>=0)n.classList.add('drag')}
   v.preventDefault();gh.style.left=x+8+'px';gh.style.top=y-20+'px';clear();at=-1;
   if(inside(list,x,y)){var r=list.getBoundingClientRect();if(y<r.top+24)list.scrollTop-=8;else if(y>r.bottom-24)list.scrollTop+=8;
    at=place(y);list.classList.add('over');if(seq.length){if(at<seq.length)list.children[at].classList.add('ins');else list.children[at-1].classList.add('insb')}}
   else if(from>=0&&inside(pick,x,y))pick.classList.add('del')}
  function end(v){if(v.pointerId!==id)return;removeEventListener('pointermove',mv);removeEventListener('pointerup',end);removeEventListener('pointercancel',end);if(!gh)return;
   var del=pick.classList.contains('del');gh.remove();clear();n.classList.remove('drag');moved=true;setTimeout(function(){moved=false},0);
   if(v.type==='pointercancel')return;
   if(at>=0){if(from>=0){seq.splice(from,1);if(at>from)at--}seq.splice(at,0,k);sel=-1;change()}else if(del){seq.splice(from,1);sel=-1;change()}}
  addEventListener('pointermove',mv,{passive:false});addEventListener('pointerup',end);addEventListener('pointercancel',end)});
  n.addEventListener('dragstart',function(e){e.preventDefault()})}
 function mvs(d){var x=seq[sel];seq[sel]=seq[sel+d];seq[sel+d]=x;sel+=d;change()}
 var up=btn('上へ',function(){mvs(-1)}),dn=btn('下へ',function(){mvs(1)}),
  rm=btn('消す',function(){seq.splice(sel<0?seq.length-1:sel,1);sel=-1;change()}),
  cl=btn('全部消す',function(){seq=[];sel=-1;change()});
 [up,dn,rm,cl].forEach(function(b){tl.appendChild(b)});
 function typed(){var v=inp.value.normalize('NFKC').replace(/[ぁ-ん]/g,function(c){return String.fromCharCode(c.charCodeAt(0)+96)}).replace(/[\s、,・]/g,'').split(''),bad=v.filter(function(c){return !T[c]});
  seq=v.filter(function(c){return T[c]});sel=-1;say(bad.length?'「'+bad.join('')+'」は選択肢にありません。':'');draw(true);if(S)navDraw();if(!bad.length&&inp.value!==seq.join(''))inp.value=seq.join('')}
 inp.addEventListener('input',function(e){if(!e.isComposing)typed()});inp.addEventListener('compositionend',typed);
 inp.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.isComposing){e.preventDefault();typed()}});inp.addEventListener('blur',function(){inp.value=seq.join('')});
 Object.keys(T).forEach(function(k){var b=el('button');b.type='button';tap(b,function(){if(sel<0)seq.push(k);else{seq.splice(sel+1,0,k);sel++}change();if(sel<0)list.scrollTop=list.scrollHeight});fill(b,k,0);grab(b,k,-1);pick.appendChild(b)});
 var two=el('div','two'),lf=el('div','lft'),rt=el('div');lf.appendChild(el('h5','','コード領域'));lf.appendChild(list);lf.appendChild(tl);lf.appendChild(res);rt.appendChild(el('h5','','選択肢'));rt.appendChild(pick);two.appendChild(lf);two.appendChild(rt);
 w.appendChild(ar);w.appendChild(two);draw();
 return {get:function(){return seq.slice()}};
}

/* ---------- 採点と見直し ---------- */
/* 2つの記号列の対応（最長共通部分列）。行ごとに「合っている・正解に無い・足りない」を付ける */
function align(a,b){var n=a.length,m=b.length,L=[],i,j;for(i=0;i<=n;i++){L.push(new Array(m+1).fill(0))}
 for(i=n-1;i>=0;i--)for(j=m-1;j>=0;j--)L[i][j]=a[i]===b[j]?L[i+1][j+1]+1:Math.max(L[i+1][j],L[i][j+1]);
 var r=[];i=0;j=0;while(i<n&&j<m){if(a[i]===b[j]){r.push(['=',a[i]]);i++;j++}else if(L[i+1][j]>=L[i][j+1]){r.push(['-',a[i]]);i++}else{r.push(['+',b[j]]);j++}}
 while(i<n)r.push(['-',a[i++]]);while(j<m)r.push(['+',b[j++]]);return {ops:r,lcs:L[0][0]}}
function best(q,a){var b=q.ans[0],k=-1;q.ans.forEach(function(x){var s=align(a,x).lcs*2-x.length;if(s>k){k=s;b=x}});return b}
function finish(timeout){if(!S||S.done)return;S.done=true;clearInterval(tick);
 var used=Math.round((Date.now()-S.t0)/1000),tot=0,W=store.get('wrong',{}),Dn=store.get('done',{}),list=$('mg-list');list.textContent='';
 var cnt=[0,0,0];
 S.qs.forEach(function(q,i){var a=S.w[i].get().join(''),p=score(q,a);tot+=p;cnt[p]++;Dn[q.id]=1;if(p===2)delete W[q.id];else W[q.id]=1;
  list.appendChild(review(q,i,a,p))});
 store.set('wrong',W);store.set('done',Dn);
 var H=store.get('hist',[]);H.unshift({d:(function(t){return t.getFullYear()+'-'+('0'+(t.getMonth()+1)).slice(-2)+'-'+('0'+t.getDate()).slice(-2)})(new Date()),p:tot,m:S.qs.length*2,n:S.qs.length,s:used});store.set('hist',H.slice(0,20));
 $('mg-exam').hidden=true;$('mg-result').hidden=false;
 $('mg-total').textContent=tot+' 点 / '+(S.qs.length*2)+' 点（'+Math.round(tot*100/(S.qs.length*2))+'%）';
 $('mg-sum').textContent=(timeout?'時間切れで終了しました。':'')+'〇 '+cnt[2]+' 問、△ '+cnt[1]+' 問、× '+cnt[0]+' 問。かかった時間は '+mmss(used)+' です。△と×の問題は「前に間違えた問題だけ」で解き直せます（〇になると外れます）。';
 hist();count();scrollTo(0,$('mg-result').offsetTop-8)}
function codeBox(q,ops){var pre=el('pre','code dif'),T={};q.opts.forEach(function(o){T[o[0]]=o[1]});
 var shown=ops.filter(function(o){return o[0]!=='+'}).map(function(o){return T[o[1]]}),dd=indent(shown),k=0;
 ops.forEach(function(o){var line=el('span','ln '+(o[0]==='='?'eq':o[0]==='-'?'ex':'mi'));
  var d=o[0]==='+'?0:dd[k++];line.appendChild(el('span','g2',o[1]));line.appendChild(el('span','tx',(o[0]==='+'?'（足りない）':'')+'  '.repeat(d)+T[o[1]]));pre.appendChild(line)});
 return pre}
function review(q,i,a,p){var d=el('details','rv p'+p),s=el('summary');
 s.appendChild(el('span','mk',['×','△','〇'][p]));s.appendChild(el('span','qn','第'+(i+1)+'問　'+p+'点'));s.appendChild(el('b','gy',q.title));d.appendChild(s);
 var b=el('div','rvb');d.appendChild(b);
 var qb=el('div','qtext');qb.innerHTML=q.qb;b.appendChild(qb);
 var tgt=best(q,a);
 b.appendChild(el('p','ol','あなたの答え：'+(a||'（空欄）')+'　→　近い正解：'+tgt));
 if(a){var al=align(a.split(''),tgt.split(''));b.appendChild(codeBox(q,al.ops));
  var T={};q.opts.forEach(function(o){T[o[0]]=o[1]});var inAns={};q.ans.forEach(function(x){x.split('').forEach(function(k){inAns[k]=1})});
  var notes=[],rmv={},add={},ord=[];al.ops.forEach(function(o){if(o[0]==='=')return;var M=o[0]==='-'?rmv:add;if(!M[o[1]]){M[o[1]]=1;ord.push(o[1])}});
  ord.filter(function(k,i){return ord.indexOf(k)===i}).forEach(function(k){
   if(rmv[k]&&add[k])notes.push('「'+T[k]+'」は使う行ですが、置く位置が違います。');
   else if(add[k])notes.push('「'+T[k]+'」が足りません。');
   else if(!inAns[k])notes.push('「'+T[k]+'」はどの正解にも使わない行（ひっかけ）です。');
   else notes.push('「'+T[k]+'」は正解にも使う行ですが、ここでは余分です。')});
  if(p===1)notes.unshift('1か所直すと正解になるので部分点の1点です。');
  if(notes.length&&p<2){var ul=el('ul','why');notes.slice(0,6).forEach(function(t){ul.appendChild(el('li','',t))});b.appendChild(ul)}}
 var k=el('div','kai2');k.innerHTML='<p class="ol">正解と解説</p>'+q.kai;b.appendChild(k);
 if(q.lang==='ruby'&&a&&p<2)b.appendChild(runBox(q,a));
 var lk=el('p','ref');var A=el('a','','問題集でこの問題を開く');A.href=q.src;lk.appendChild(A);b.appendChild(lk);
 return d}
function hist(){var H=store.get('hist',[]),h=$('mg-hist');h.textContent='';if(!H.length){h.hidden=true;return}h.hidden=false;
 h.appendChild(el('p','ol','これまでの結果（このブラウザに保存、新しい順）'));var ul=el('ul');H.slice(0,10).forEach(function(x){ul.appendChild(el('li','',x.d+'　'+x.n+'問　'+x.p+'/'+x.m+'点　'+mmss(x.s)))});h.appendChild(ul);
 h.appendChild(btn('記録と間違えた問題の一覧を消す',function(){store.set('hist',[]);store.set('wrong',{});store.set('done',{});hist();count()},'sm'))}
hist();
$('mg-again').addEventListener('click',function(){$('mg-result').hidden=true;$('mg-setup').hidden=false;S=null;count();scrollTo(0,$('mg-setup').offsetTop-8)});

/* ---------- Ruby の答えをページ上で動かす ---------- */
var RUNNER=document.getElementById('mg-runner').textContent;
var LIB='https://cdn.jsdelivr.net/npm/@ruby/wasm-wasi@2.10.1/dist/browser.umd.js',TIMEOUT=8000,wasmModule=null,engine=null,bootP=null;
function loadModule(st){if(wasmModule)return Promise.resolve(wasmModule);st('Ruby を読み込んでいます（初回のみ、約5MB）…');
 return fetch('ruby33-gz.wasm').then(function(r){if(!r.ok)throw new Error('ruby33-gz.wasm '+r.status);return r.arrayBuffer()}).then(function(ab){var u=new Uint8Array(ab);
  if(u[0]===0x1f&&u[1]===0x8b)return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();return ab})
 .then(function(ab){return WebAssembly.compile(ab)}).then(function(m){wasmModule=m;return m})}
var WORKER_SRC='importScripts('+JSON.stringify(LIB)+');var mod,runner,vmP;'+
 'function fresh(){var p=self["ruby-wasm-wasi"].DefaultRubyVM(mod,{consolePrint:false}).then(function(r){r.vm.eval(runner);return r.vm;});p.catch(function(){});return p;}'+
 'function msg(err){return String(err&&err.message||err);}'+
 'self.onmessage=function(e){var d=e.data;'+
 'if(d.type==="init"){mod=d.module;runner=d.runner;vmP=fresh();vmP.then(function(){postMessage({type:"ready"});},function(err){postMessage({type:"fail",message:msg(err)});});}'+
 'else if(d.type==="run"){var p=vmP;vmP=null;p.then(function(vm){self.__mgProg=d.prog;var t;try{t=vm.eval("__mg_run").toString();}catch(err){t=msg(err);}return t;},msg).then(function(t){postMessage({type:"result",id:d.id,text:t});vmP=fresh();});}};';
function workerEngine(mod){return new Promise(function(res,rej){var w;try{w=new Worker(URL.createObjectURL(new Blob([WORKER_SRC],{type:'text/javascript'})))}catch(e){rej(e);return}
 var ok=false;w.onerror=function(ev){if(!ok){ev.preventDefault&&ev.preventDefault();w.terminate();rej(new Error('worker'))}};
 w.onmessage=function(e){if(e.data.type==='ready'){ok=true;res(api(w))}else if(e.data.type==='fail'){w.terminate();rej(new Error(e.data.message))}};
 w.postMessage({type:'init',module:mod,runner:RUNNER})})}
function api(w){var seq=0,chain=Promise.resolve(),dead=false;
 function one(prog){return new Promise(function(res){if(dead){res(null);return}var id=++seq,t;
  w.onmessage=function(e){if(e.data.type==='result'&&e.data.id===id){clearTimeout(t);res(e.data.text)}};
  t=setTimeout(function(){dead=true;w.terminate();engine=null;bootP=null;res('（'+TIMEOUT/1000+'秒たっても終わらなかったので止めました。終わらない繰り返しになっています）\n')},TIMEOUT);
  w.postMessage({type:'run',id:id,prog:prog})})}
 return {run:function(prog){var r=chain.then(function(){return one(prog)});chain=r.then(function(){},function(){});
  return r.then(function(t){return t!==null?t:boot(function(){}).then(function(e){return e.run(prog)})})}}}
function mainEngine(mod){return new Promise(function(res,rej){var lib;
 function fresh(){var p=lib.DefaultRubyVM(mod,{consolePrint:false}).then(function(r){r.vm.eval(RUNNER);return r.vm});p.catch(function(){});return p}
 var go=function(){lib=self['ruby-wasm-wasi'];var vmP=fresh();vmP.then(function(){var chain=Promise.resolve();
  res({run:function(prog){var r=chain.then(function(){return vmP}).then(function(vm){window.__mgProg=prog;try{return vm.eval('__mg_run').toString()}catch(err){return String(err&&err.message||err)}},function(err){return String(err&&err.message||err)}).then(function(t){vmP=fresh();return t});chain=r.then(function(){},function(){});return r}})},rej)};
 if(self['ruby-wasm-wasi'])return go();var s=document.createElement('script');s.src=LIB;s.onload=go;s.onerror=function(){rej(new Error('script'))};document.head.appendChild(s)})}
function boot(st){if(engine)return Promise.resolve(engine);if(bootP)return bootP;
 bootP=loadModule(st).then(function(m){st('Ruby を起動しています…');return workerEngine(m).catch(function(){return mainEngine(m)})}).then(function(e){engine=e;return e});
 bootP.catch(function(){bootP=null});return bootP}
function runBox(q,a){var w=el('div','runb'),T={};q.opts.forEach(function(o){T[o[0]]=o[1]});
 var out=el('div','runo');out.hidden=true;
 var b=btn('あなたの並べ方を実際に動かして、正解の出力と比べる',function(){b.disabled=true;out.hidden=false;out.textContent='';var st=el('p','hint','準備しています…');out.appendChild(st);
  var prog=q.given+'\n'+a.split('').map(function(k){return T[k]}).join('\n')+'\n'+q.test;
  boot(function(m){st.textContent=m}).then(function(e){st.textContent='動かしています…';return e.run(prog)}).then(function(t){
   out.textContent='';var same=t.replace(/\s+$/,'')===q.expect.replace(/\s+$/,'');
   out.appendChild(el('p','ol','確かめに使った呼び出し'));out.appendChild(el('pre','code',q.test.replace(/\s+$/,'')));
   out.appendChild(el('p','ol','あなたの並べ方の出力'));out.appendChild(el('pre','code',t.replace(/\s+$/,'')||'（何も表示されませんでした）'));
   out.appendChild(el('p','ol','正解の出力'));out.appendChild(el('pre','code',q.expect.replace(/\s+$/,'')));
   out.appendChild(el('p',same?'res ok':'res ng',same?'この呼び出しでは正解と同じ出力になりました。ただし本番の採点は並べ方そのものを正解の一覧と比べるので、点にはならないことがあります（return を書かない形など）。':'出力が正解と違います。違う行がどう効いているか、上の見比べと合わせて確かめてください。'));
   b.disabled=false},function(err){out.textContent='Ruby を起動できませんでした（'+String(err&&err.message||err)+'）。';b.disabled=false})});
 w.appendChild(b);w.appendChild(out);return w}
})();
