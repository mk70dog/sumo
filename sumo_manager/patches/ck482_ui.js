/* v479 チェックしていた新弟子がよその部屋に入門したら、部屋タブで知らせる(ダルマさん「チェックしていた新弟子が何処かの部屋に入門した時は部屋タブでお知らせを表示。知り合いの記者やマネージャーからの情報でもいい」→ 見本 ck1・ck2 →「1」)。
 「今週やること」(部屋タブの上の絵の帯)のすぐ下に、知らせてくれた人の絵と言葉の札。知らせる人:マネージャーがいればマネージャー、いなければ仲の良い記者。
 「わかった」で消える。「新弟子タブへ」で新弟子タブ。部屋日誌の一行(v237)はそのまま。 */
(function(){
 const snapC=()=>{const m={};(G.pros||[]).forEach(p=>{if(p.ck)m[p.cid]={n:p.n,rid:p.r&&p.r.id,riv:p.riv||0,home:p.r&&p.r.home||'',age:Math.floor(p.age||p.r&&p.r.age||0),kind:p.kind||''};});return m;};
 const mg=()=>(G.staff||[]).filter(s=>s.role==='sc').sort((a,b)=>(b.sk.net||0)-(a.sk.net||0))[0];
 function chk(m){for(const cid in m){if((G.pros||[]).some(p=>String(p.cid)===String(cid)))continue;const o=m[cid];const r=o.rid!=null?G.R[o.rid]:null;
   if(!r||r.h==null||r.h===ME()||!G.heya[r.h])continue;
   const M=mg();G.ckN=G.ckN||[];if(G.ckN.some(x=>x.cid===cid))continue;
   G.ckN.push({cid:cid,rid:o.rid,n:o.n,home:o.home,age:o.age,kind:o.kind,riv:o.riv,heya:G.heya[r.h].n,b:G.bnum,wk:G.phase==='train'?G.wk:0,ph:G.phase,who:M?{k:'mg',sid:M.sid,n:M.n}:{k:'ki'},v:Math.floor(Math.random()*3)});}
  if(G.ckN&&G.ckN.length>6)G.ckN=G.ckN.slice(-6);}
 ['doWeek','nextCycle','advanceDay'].forEach(fn=>{const f0=window[fn];if(typeof f0!=='function')return;
  window[fn]=function(){let m={};try{m=snapC();}catch(e){}const r=f0.apply(this,arguments);try{chk(m);}catch(e){console.error(e);}return r;};});
 const when=x=>{try{return BASHO[((x.b-1)%6+6)%6]+'場所'+(x.ph==='train'?' 稽古 第 '+x.wk+' 週':x.ph==='basho'?' 場所中':' 場所のあと');}catch(e){return '';}};
 function card(x){const s=x.who.k==='mg'?(G.staff||[]).find(t=>String(t.sid)===String(x.who.sid)):null;
  let pic=null,who;try{if(x.who.k==='mg'){pic=s?piOfS(s):null;who='マネージャーの'+(s?s.n:x.who.n);}else{pic=STF.ki;who='仲の良い記者';}}catch(e){}
  if(!who)who=x.who.k==='mg'?'マネージャー':'仲の良い記者';
  const kid='<b>'+esc(x.n)+'</b>くん('+(x.age?x.age+' 歳':'')+(x.home?'・'+esc(x.home):'')+')';
  const MG=['「親方、チェックしていた'+kid+'ですが、<b>'+esc(x.heya)+'部屋</b>に入門が決まったそうです。」','「親方、残念な知らせです。'+kid+'は<b>'+esc(x.heya)+'部屋</b>に決めたと聞きました。」','「親方、'+kid+'の件です。<b>'+esc(x.heya)+'部屋</b>に入ることになったそうです。」'];
  const KI=['「ちょっと耳に入れておきます。チェックされていた'+kid+'、<b>'+esc(x.heya)+'部屋</b>に決まったようですよ。」','「親方、ご存じでしたか。'+kid+'は<b>'+esc(x.heya)+'部屋</b>に入門だそうです。明日の記事になります。」','「取材先で聞いたんですが、'+kid+'は<b>'+esc(x.heya)+'部屋</b>を選んだそうです。」'];
  const q=(x.who.k==='mg'?MG:KI)[x.v%3];
  const sub=esc(when(x))+(x.riv>=2?'・この子にはほかに '+x.riv+' 部屋が声をかけていました':'');
  return '<div class="ckn"><div class="ic">'+(pic?'<img src="'+pic+'" alt="">':'')+'</div><div class="bd"><div class="w">📰 お知らせ・'+esc(who)+'</div><div class="q">'+q+'</div><div class="s">'+sub+'</div><div class="bt"><button class="btn sm" onclick="ckNok(\''+x.cid+'\')">わかった</button><button class="btn sm" onclick="ckNgo(\''+x.cid+'\')">新弟子タブへ</button></div></div></div>';}
 window.ckNok=function(cid){G.ckN=(G.ckN||[]).filter(x=>x.cid!==cid);save();render();};
 window.ckNgo=function(cid){G.ckN=(G.ckN||[]).filter(x=>x.cid!==cid);save();UI.view='scout';render();try{window.scrollTo(0,0);}catch(e){}};
 window.ckNall=function(){G.ckN=[];save();render();};
 window.ckNHTML=function(){const L=G&&G.ckN||[];return (L.length>=2?'<div class="cknh">チェックしていた子のお知らせ '+L.length+' 件<button class="btn sm" onclick="ckNall()">全部わかった</button></div>':'')+L.map(card).join('');};
 const rd0=render;render=function(){const x=rd0.apply(this,arguments);try{if(UI.view==='home'&&G&&G.ckN&&G.ckN.length){const app=document.getElementById('app');if(!app.querySelector('.cknw')){
   const hero=app.querySelector('.hbs.fcover')||(app.querySelector('.hbp.hbt')||{}).parentElement;const w=document.createElement('div');w.className='cknw';w.innerHTML=ckNHTML();
   if(hero&&hero.parentNode)hero.parentNode.insertBefore(w,hero.nextSibling);else app.prepend(w);}}}catch(e){console.error(e);}return x;};
 document.head.insertAdjacentHTML('beforeend','<style>.cknw{display:grid;gap:8px;margin:10px 0}.ckn{display:flex;gap:12px;border:1px solid #a0483a;background:rgba(160,72,58,.14);border-radius:12px;padding:10px 12px}.ckn .ic{width:56px;height:56px;border-radius:8px;overflow:hidden;flex:none;background:#3a3024}.ckn .ic img{width:100%;height:100%;object-fit:cover;object-position:top}.ckn .bd{flex:1;min-width:0}.ckn .w{font-size:12px;color:#e8a090;font-weight:700}.ckn .q{font-size:14px;line-height:1.6;margin:3px 0 4px}.ckn .q b{color:#f2d27a}.ckn .s{font-size:12px;opacity:.65}.cknh{display:flex;align-items:center;gap:10px;font-size:13px;color:#e8a090}.ckn .bt{display:flex;gap:8px;margin-top:6px;flex-wrap:wrap}</style>');
})();
