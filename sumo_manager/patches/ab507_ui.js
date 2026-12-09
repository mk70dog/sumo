/* v504 育つまでが長い(ダルマさん「育つまでが長い」→ 案 A+B → 見本 ab1〜ab3 →「ab3」)
 A「▶▶ 次の場所まで進める」(一人相撲だけ):稽古の残りの週・本場所・番付発表までまとめて進める。
   止まる:決めることが出た(G.ev が増えた・窓が開いた)/見せ場の一番(自分の部屋。止まるかは選べる)/場所後の出来事に返事が要る。
 B「場所の通信簿」(一人相撲・二人相撲の親と子):番付発表のあと(稽古の第 1 週)に、先場所の成績・番付の上がり下がり(枚)・伸び・節目・次の節目を札で。
   節目:各段優勝・新十両・新入幕・初めての○○昇進・○○に戻った・初めての勝ち越し・自己最高位。次の節目=上の段までの枚数(番付の並びから数える)。
   見たかどうかは端末に控える(localStorage gsmAbSeen{部屋名:場所番号})。 */
(function(){
const DV=['幕内','十両','幕下','三段目','序二段','序ノ口'];
const is2p=()=>!!((G&&G.mp)||(UI&&UI.mpGuest));
const modalOn=()=>!!document.querySelector('#mdl.on');
const SK='gsmAbSeen';
const seenGet=()=>{try{return JSON.parse(localStorage.getItem(SK)||'{}');}catch(e){return {};}};
const seenSet=(n,b)=>{try{const o=seenGet();o[n]=b;localStorage.setItem(SK,JSON.stringify(o));}catch(e){}};
const mbOn=()=>{try{return localStorage.getItem('gsmAbMb')!=='0';}catch(e){return true;}};
window.abMb=function(v){try{localStorage.setItem('gsmAbMb',v?'1':'0');}catch(e){}};
/* ---------- B 通信簿 ---------- */
/* 記録が入門からそろっている力士だけ「初めての勝ち越し」「自己最高位」を数える。実在の力士(ゲームの前からいる)は、
   番付発表の前に最高位の段(bestS)を控えて(G.abPre)、それより上の段に上がったときだけ「初めて」にする。 */
const bdOf=s=>{if(!s)return 9;for(const [k,d] of [['序ノ口',5],['序二段',4],['三段目',3],['幕下',2],['十両',1]])if(String(s).includes(k))return d;return 0;};
function abFull(r){const H=r.hist||[];return r.join!=null&&H.length>0&&H[0].b<=r.join+1;}
const nc0=nextCycle;nextCycle=function(){try{if(G&&G.order){const m={};G.order.forEach(id=>{const r=G.R[id];if(r&&!r.ret&&!abFull(r))m[id]=bdOf(r.bestS);});G.abPre={b:G.bnum,m:m};}}catch(e){}return nc0.apply(this,arguments);};
const om0=openM;openM=function(){try{if(!UI.abOpening&&document.querySelector('#mdl.on #mbox .abm')&&G)UI.abPend=G.bnum;}catch(e){}return om0.apply(this,arguments);};
const cm0=closeM;closeM=function(){const x=cm0.apply(this,arguments);setTimeout(abCheck,250);return x;};
function abData(){const pb=G.bnum-1;const act=G.order.map(id=>G.R[id]).filter(r=>r&&!r.ret&&r.pos!=null);
 const ext={};act.forEach(r=>{const e=ext[r.d]||(ext[r.d]={mn:1e9,mx:-1});e.mn=Math.min(e.mn,r.pos);e.mx=Math.max(e.mx,r.pos);});
 const KA=(G.kbA&&G.kbA.bn===pb)?G.kbA.r:null;
 const L=[];own().forEach(r=>{const H=r.hist||[];const last=H.find(h=>h.b===pb);if(!last||(last.w+last.l===0&&!(last.ab>0)))return;
  const prev=H.filter(h=>h.b<pb);const ms=[];const full=abFull(r);const pre=(G.abPre&&G.abPre.b===pb&&G.abPre.m)?G.abPre.m[r.id]:null;const w=last.w||0,l=last.l||0,ab=last.ab||0;
  if(last.yu)ms.push(DV[last.d]+'優勝'+(l===0&&ab===0&&w>=7?'(全勝)':''));
  let prom=false;if(r.d!=null&&last.d!=null&&r.d<last.d){prom=true;const first=full?prev.every(h=>h.d>r.d):(pre!=null&&pre>r.d);
   ms.push(first?(r.d===1?'新十両':r.d===0?'新入幕':'初めて'+DV[r.d]+'に'):DV[r.d]+'に戻った');}
  if(full&&w>l&&!prev.some(h=>(h.w||0)>(h.l||0)))ms.push('初めての勝ち越し');
  if(full&&!prom&&prev.length&&r.pos<Math.min(...prev.map(h=>h.pos==null?1e9:h.pos),last.pos==null?1e9:last.pos))ms.push('自己最高位');
  const mv=last.pos!=null?Math.round((last.pos-r.pos)/2):0;
  let nx='',pr=0;const e=ext[r.d];if(e&&e.mx>e.mn)pr=Math.round(100*(e.mx-r.pos)/(e.mx-e.mn));
  if(r.d>=1){const up=ext[r.d-1];if(up){const n=Math.max(1,Math.round((r.pos-up.mx)/2));nx=(r.d===2?'十両(関取)':DV[r.d-1])+'まで あと '+n+' 枚';}}
  else nx=r.t?'':'三役まで';
  let g=null;if(KA&&KA[r.id]&&KA[r.id].d){g=Object.values(KA[r.id].d).reduce((a,b)=>a+(+b||0),0);}
  const say=last.yu?'「優勝、うれしいです!」':prom?'「上がれました。ここからです」':ms.includes('初めての勝ち越し')?'「やっと勝ち越せました」':ab>0?(r.inj?'「けがを治して出直します」':'「休んだぶん、取り返します」'):w>l?(mv>0?'「次も勝ち越します」':'「勝ち越せてほっとしました」'):'「もっと稽古します」';
  L.push({r,last,ms,mv,nx,pr,g,say,w,l,ab});});
 L.sort((a,b)=>(b.ms.length>0)-(a.ms.length>0)||a.r.pos-b.r.pos);return L;}
window.abOpen=function(){if(!G||G.bnum<2)return;const L=abData();
 if(!L.length){alertM('場所の通信簿','先場所に土俵に上がった弟子がいません。');return;}
 const kk=L.filter(x=>x.w>x.l).length,up=L.filter(x=>x.mv>0).length,nm=L.reduce((t,x)=>t+x.ms.length,0);
 const gs=L.filter(x=>x.g!=null);const ga=gs.length?gs.reduce((t,x)=>t+x.g,0)/gs.length:null;
 const sg=v=>(v>0?'+':'')+v.toFixed(1);
 const cards=L.map(x=>'<div class="abrc'+(x.ms.length?' hot':'')+'"><h4>'+esc(x.r.n)+'</h4><div class="rk">'+esc(x.last.rk||'')+' ・ '+x.w+'勝'+x.l+'敗'+(x.ab?x.ab+'休':'')+' ・ '+(x.mv>0?'<span class="up">↑'+x.mv+'枚</span>':x.mv<0?'<span class="dn">↓'+(-x.mv)+'枚</span>':'<span>→</span>')+'</div>'+
  '<div class="rk2">来場所 <b>'+esc(x.r.rk||'')+'</b>'+(x.g!=null?' ・ 伸び <span class="'+(x.g>=0?'up':'dn')+'">'+sg(x.g)+'</span>':'')+'</div>'+
  x.ms.map(m=>'<span class="abmb">★ '+esc(m)+'</span>').join('')+
  (x.nx?'<div class="abnx">次の節目:'+x.nx+'</div><div class="abbar"><i style="width:'+Math.max(3,Math.min(100,x.pr))+'%"></i></div>':'')+'<div class="absay">'+x.say+'</div></div>').join('');
 UI.abOpening=1;openM('<button class="btn sm x" onclick="closeM()">閉じる</button><div class="abm"><h2>'+bname(G.bnum-1)+'の通信簿</h2><div class="sub2">'+esc(me().n)+'部屋 ・ '+bname(G.bnum)+'の番付が出ました</div>'+
  '<div class="sum"><div><b>'+kk+'/'+L.length+'</b><span>勝ち越し</span></div><div><b>'+up+'</b><span>番付が上がる</span></div><div><b>'+nm+'</b><span>節目</span></div><div><b>'+(ga==null?'—':sg(ga))+'</b><span>伸び(平均)</span></div></div>'+
  '<div class="cards">'+cards+'</div><div class="btns" style="margin-top:10px"><button class="btn main" onclick="closeM()">OK</button></div>'+
  '<p class="note">枚数は番付の並びから数えた目安。伸びは先場所前の稽古の合計。</p></div>');UI.abOpening=0;UI.abPend=0;};
function abCheck(){try{if(!G||UI.title||!me()||G.phase!=='train')return;const n=me().n;const s=seenGet();
 const busy=()=>modalOn()||!!document.querySelector('.cvov');/* 部屋の会話の窓(v153)が出ている間は待つ */
 if(UI.abPend===G.bnum){if(busy())return;UI.abPend=0;abOpen();return;}/* ほかの知らせに上書きされたので、もう一度出す */
 if(s[n]===G.bnum)return;
 if(s[n]!==G.bnum-1){seenSet(n,G.bnum);return;}/* はじめて・別のゲーム:出さずに控えるだけ */
 if(busy()||(UI.memQ&&UI.memQ.length)||(UI.oyQ&&UI.oyQ.length))return;
 seenSet(n,G.bnum);if(abData().length)abOpen();}catch(e){console.error(e);}}
window.abCheck=abCheck;
/* ---------- A まとめて進める ---------- */
const mineMb=bs=>(bs||[]).some(b=>b.mb&&G.R[b.w]&&G.R[b.l]&&(G.R[b.w].h===ME()||G.R[b.l].h===ME()));
function stop(k,v){UI.abStop={k:k,ph:G.phase,wk:G.wk,day:G.B?G.B.day:0};save();UI.view=v;render();try{const p=document.querySelector('.abgo');if(p)p.scrollIntoView({block:'start'});}catch(e){}}
window.abGo=function(){if(!G||is2p())return;if(UI.bkGo||modalOn()){toast('お知らせを閉じてから進めてください。');return;}/* 番付編成会議を待っている間(UI.bkGo)は押しても何もしない */UI.abStop=null;let k=0;
 while(k++<200){
  if(G.phase==='train'){const n=(G.ev||[]).length;doWeek();if(modalOn())return stop('modal','keiko');if((G.ev||[]).length>n)return stop('ev','home');continue;}
  if(G.phase==='basho'){if(!G.B)return stop('modal','basho');UI.bouts=advanceDay();if(modalOn())return stop('modal','basho');
   if(G.phase==='basho'&&mbOn()&&mineMb(UI.bouts))return stop('mb','basho');continue;}
  if(G.phase==='post'){if(anyEv())return stop('post','home');doNext();return;}
  break;}
 save();render();};
function routeHTML(){const ph=G.phase;const c=(on,t)=>'<span'+(on?' class="now"':'')+'>'+t+'</span>';
 return '<div class="rt">'+c(ph==='train','稽古'+(ph==='train'?' 第'+G.wk+'週':''))+'<i>▶</i>'+c(ph==='basho','本場所'+(ph==='basho'&&G.B?' '+(G.B.day+1)+'日目':''))+'<i>▶</i>'+c(ph==='post','場所後')+'<i>▶</i>'+c(false,'番付発表・通信簿')+'</div>';}
function abPanel(){const s=UI.abStop;const same=s&&s.ph===G.phase&&(G.phase!=='train'||s.wk===G.wk)&&(G.phase!=='basho'||s.day===(G.B?G.B.day:0));
 const why=!same?'':s.k==='mb'?'<b>見せ場の一番がありました('+((G.B?G.B.day:0))+'日目)。</b>取組を見たら、続きから進めてください。':s.k==='post'?'<b>場所後の出来事に返事が要ります。</b>部屋の画面で返事をしてから、続きから進めてください。':s.k==='ev'?'<b>決めることが出たので止まりました。</b>部屋の画面で返事をしてから、続きから進めてください。':'<b>お知らせが出たので止まりました。</b>読んだら、続きから進めてください。';
 return '<div class="abgo"><div class="hd"><button class="btn main big" onclick="abGo()">▶▶ '+(same?'続きから進める':'次の場所まで進める')+'</button><div class="tx">稽古の残りの週・本場所・番付発表まで、まとめて進めます。終わったら<b>「場所の通信簿」</b>で弟子ひとりひとりの成績・番付・節目を見せます。</div></div>'+
  routeHTML()+(why?'<div class="abstop">'+why+'</div>':'')+
  '<div class="op"><label><input type="checkbox" '+(mbOn()?'checked':'')+' onchange="abMb(this.checked)"> 見せ場の一番で止まる</label><span>止まるのは、けが・相談・勧誘の返事など決めることが出たときと、場所後の出来事。1 週ずつ進めるボタンも今までどおり使えます。</span>'+
  (G.bnum>1?'<button class="btn sm" onclick="abOpen()">先場所の通信簿</button>':'')+'</div></div>';}
const R0=render;render=function(){const x=R0.apply(this,arguments);try{
 if(G&&!UI.title&&me()){
  const v=UI.view,ph=G.phase;const want=!is2p()&&((ph==='train'&&v==='keiko')||(ph==='basho'&&v==='basho')||(ph==='post'&&v==='home'));
  if(want&&!document.querySelector('.abgo')){const a=document.querySelector('#app');const f=a&&[...a.children].find(c=>c.id!=='hdr'&&c.id!=='nav'&&c.tagName!=='IMG'&&!c.matches('.ktabs,#mdl'));if(f)f.insertAdjacentHTML('beforebegin',abPanel());}
  if(v==='rikishi'&&G.bnum>1&&!document.querySelector('.abrk')){const a=document.querySelector('#app');const f=a&&[...a.children].find(c=>c.matches('.pn'));if(f)f.insertAdjacentHTML('beforebegin','<div class="abrk"><button class="btn sm" onclick="abOpen()">先場所の通信簿</button></div>');}
  setTimeout(abCheck,180);}
 }catch(e){console.error(e);}return x;};
const st=document.createElement('style');st.textContent=`
.abgo{border:2px solid #e0b44a;border-radius:10px;padding:10px 12px;background:rgba(224,180,74,.10);margin:8px 0;font:13px/1.55 var(--kaku)}
.abgo .hd{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.abgo .tx{flex:1;min-width:220px}
.abgo .big{font:bold 18px var(--min);padding:10px 22px}
.abgo .rt{display:flex;align-items:center;gap:6px;margin-top:8px;font-size:12px;flex-wrap:wrap}
.abgo .rt span{border:1px solid #6b5a33;border-radius:12px;padding:1px 8px}.abgo .rt span.now{background:#e0b44a;color:#1a140c;font-weight:bold;border-color:#e0b44a}.abgo .rt i{font-style:normal;color:#c9a24a}
.abgo .abstop{border:1px solid #b4452f;border-radius:8px;background:rgba(180,69,47,.14);padding:6px 10px;margin-top:8px}.abgo .abstop b{color:#f0a08a}
.abgo .op{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin-top:6px;font-size:12px}.abgo .op span{opacity:.75;flex:1;min-width:200px}
.abrk{margin:6px 0}
.abm{font:13px/1.55 var(--kaku)}.abm h2{margin:0 0 2px}.abm .sub2{opacity:.8;font-size:12px}
.abm .sum{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:8px 0}
.abm .sum div{border:1px solid rgba(201,162,74,.5);border-radius:6px;padding:6px 2px;text-align:center}.abm .sum b{display:block;font-size:22px;color:#e0b44a}.abm .sum span{font-size:11px;opacity:.8}
.abm .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;max-height:60vh;overflow:auto}
.abm .abrc{border:1px solid #6b5a33;border-radius:8px;padding:8px 10px;background:rgba(20,16,12,.6)}
.abm .abrc.hot{border-color:#e0b44a;box-shadow:0 0 0 1px #e0b44a inset}
.abm .abrc h4{margin:0;font:bold 16px var(--min);color:#f3e7c9}.abm .rk,.abm .rk2{font-size:12px;opacity:.9}
.abm .up{color:#7fc48a}.abm .dn{color:#e08a7a}
.abm .abmb{display:inline-block;background:#e0b44a;color:#1a140c;border-radius:9px;padding:0 7px;font-size:11px;font-weight:bold;margin:3px 4px 0 0}
.abm .abnx{font-size:11px;opacity:.85;margin-top:4px}
.abm .abbar{height:8px;border-radius:4px;background:#3d3322;margin:3px 0 2px;position:relative}.abm .abbar i{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:#c9a24a}
.abm .absay{font-size:12px;opacity:.85;margin-top:4px}.abm .note{font-size:11px;opacity:.65;margin:6px 0 0}
@media(max-width:760px){.abm .cards{grid-template-columns:1fr}.abm .sum{grid-template-columns:repeat(2,1fr)}.abgo .big{width:100%}}
`;document.head.appendChild(st);
})();
