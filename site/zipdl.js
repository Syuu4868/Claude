(function(){
  var box=document.getElementById("zipdl");
  if(!box)return;
  var btn=document.getElementById("zipdl-btn");
  var msg=document.getElementById("zipdl-msg");
  var files=null;
  var T=[];
  for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++){c=(c&1)?(0xEDB88320^(c>>>1)):(c>>>1);}T[n]=c>>>0;}
  function crc(b){var c=0xFFFFFFFF;for(var i=0;i<b.length;i++){c=T[(c^b[i])&255]^(c>>>8);}return (c^0xFFFFFFFF)>>>0;}
  function build(){
    var enc=new TextEncoder(),parts=[],cen=[],off=0,d=new Date();
    var dt=((d.getHours()<<11)|(d.getMinutes()<<5)|(d.getSeconds()>>1))&0xFFFF;
    var dd=(((d.getFullYear()-1980)<<9)|((d.getMonth()+1)<<5)|d.getDate())&0xFFFF;
    files.forEach(function(f){
      var name=enc.encode(f[0]),data=enc.encode(f[1]),cr=crc(data);
      var h=new DataView(new ArrayBuffer(30));
      h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(6,0x0800,true);h.setUint16(8,0,true);
      h.setUint16(10,dt,true);h.setUint16(12,dd,true);h.setUint32(14,cr,true);h.setUint32(18,data.length,true);
      h.setUint32(22,data.length,true);h.setUint16(26,name.length,true);h.setUint16(28,0,true);
      parts.push(new Uint8Array(h.buffer),name,data);
      var c=new DataView(new ArrayBuffer(46));
      c.setUint32(0,0x02014b50,true);c.setUint16(4,20,true);c.setUint16(6,20,true);c.setUint16(8,0x0800,true);
      c.setUint16(10,0,true);c.setUint16(12,dt,true);c.setUint16(14,dd,true);c.setUint32(16,cr,true);
      c.setUint32(20,data.length,true);c.setUint32(24,data.length,true);c.setUint16(28,name.length,true);
      c.setUint32(42,off,true);
      cen.push(new Uint8Array(c.buffer),name);
      off+=30+name.length+data.length;
    });
    var csize=0;cen.forEach(function(p){csize+=p.length;});
    var e=new DataView(new ArrayBuffer(22));
    e.setUint32(0,0x06054b50,true);e.setUint16(8,files.length,true);e.setUint16(10,files.length,true);
    e.setUint32(12,csize,true);e.setUint32(16,off,true);
    return new Blob(parts.concat(cen,[new Uint8Array(e.buffer)]));
  }
  var dl=null;
  btn.addEventListener("click",function(){
    if(!dl||!files)return;
    msg.textContent="";
    dl.save({filename:box.getAttribute("data-zip"),data:build()}).then(function(){
      msg.textContent="保存しました。";
    },function(err){
      var code=err&&err.code;
      if(code==="declined"){msg.textContent="保存を取りやめました。";}
      else if(code==="rate_limited"){msg.textContent="少し待ってからもう一度押してください。";}
      else if(code==="host_unavailable"){msg.textContent="このアプリでは保存できません。ブラウザかパソコンで開いてください。";btn.hidden=true;}
      else{msg.textContent="この画面では保存できません。";btn.hidden=true;}
    });
  });
  function start(){
  if(window.claude&&typeof window.claude.use==="function"){
    window.claude.use("downloads").then(function(d){
      if(!d){msg.textContent="この画面ではダウンロードできません。";return;}
      dl=d;
      fetch(box.getAttribute("data-src")).then(function(r){
        if(!r.ok)throw new Error("load");
        return r.json();
      }).then(function(j){
        files=j;
        btn.hidden=false;
      },function(){
        msg.textContent="コードを読み込めませんでした。ページを開き直してください。";
      });
    });
  }else{msg.textContent="この画面ではダウンロードできません。";}
  }
  if(window.claude){start();}
  else{window.addEventListener("load",start);}
})();
