/* v221 土俵の場面と番付編成会議の日(画面)。
   ・土俵で見る:取組の前に懸賞旗の本数、終わったら物言い(物言い!→協議→結果)、懸賞を受け取る、金星なら座布団が舞う。
     部屋の画面の中で流れる一番にも、実況のひとこと(いまの場面)を下に出す。
   ・番付編成会議の日:場所のあと「番付発表へ進む」で、当落線上の弟子(幕下上位の勝ち越し・十両上位の勝ち越し・十両下位の負け越し・
     関脇で直近 3 場所 31 勝以上=大関とりの目安の 33 勝に近い)がいれば、部屋で知らせを待つ場面を出してから番付を決める。昇進なら会見のひとこと、見送りなら声のかけ方を選ぶ。
     声のかけ方の効き目は性格で変わる(推定)。実際も新十両は番付編成会議で決まり、部屋で会見する(デイリー 2019/5/29 ほか)。 */
(function(){
const MONO={g:['軍配どおり','#d9b25e'],s:['差し違え','#e0583c'],t:['取り直し','#8fb0e0']};
window.cmTag=function(b,win){let t='';if(b.mono)t+=' <span class="mbt">物言い・'+MONO[b.mono][0]+'</span>';if(b.ksn)t+=' <span class="ksn">'+(win?'懸賞 '+b.ksn+' 本を獲得':'懸賞 '+b.ksn+' 本は相手に')+'</span>';return t;};
window.cmPre=function(a,o){try{const x=ksnBase(a,o);return x?'<span class="ksn">懸賞 約 '+Math.max(1,Math.round(x))+' 本</span>':'';}catch(e){return '';}};
function ov(id){const w=document.getElementById(id+'w');if(!w)return null;let o=w.querySelector('.cmov');if(!o){o=document.createElement('div');o.className='cmov';w.appendChild(o);}return o;}
function zab(id){const w=document.getElementById(id+'w');if(!w)return;const z=document.createElement('div');z.className='zabs';let h='';for(let i=0;i<16;i++){const x=Math.round(Math.random()*90+5),d=(Math.random()*.6).toFixed(2),r=Math.round(Math.random()*360-180),c=['#7a3b8a','#8a2b2b','#5a3b8a','#9a6a2a'][i%4];h+='<i style="left:'+x+'%;animation-delay:'+d+'s;--r:'+r+'deg;background:'+c+'"></i>';}z.innerHTML=h;w.appendChild(z);setTimeout(()=>z.remove(),3200);}
const dr0=dhRun;dhRun=function(id,b){const res=dr0.apply(this,arguments);try{const o=ov(id);if(!o)return res;const T=o._t=(o._t||0)+1;const W=G.R[b.w];
 o.innerHTML=b.ksn?'<div class="ksf">懸賞 '+b.ksn+' 本</div>':'';o.className='cmov';
 const at=(ms,f)=>setTimeout(()=>{if(o._t===T)f();},ms);
 let t=5300;
 if(b.mono){at(t,()=>{o.innerHTML='<div class="mono a">物言い!</div>';});at(t+1300,()=>{o.innerHTML='<div class="mono b">協議中…</div>';});at(t+2600,()=>{o.innerHTML='<div class="mono c" style="color:'+MONO[b.mono][1]+'">'+MONO[b.mono][0]+'</div><div class="monos">'+esc(W?W.n:'')+'の勝ち</div>';});t+=3800;}
 if(b.zab)at(b.mono?t-1000:5300,()=>zab(id));
 if(b.ksn&&W)at(t,()=>{o.innerHTML='<div class="ksg">'+esc(W.n)+'が懸賞 '+b.ksn+' 本を受け取る<small>'+(b.ksn*6)+' 万円(1 本 6 万円)</small></div>';});
 at(t+2600,()=>{o.innerHTML='';});}catch(e){console.error(e);}return res;};
/* ---------- 番付編成会議の日 ---------- */
function cands(){const R0=G.lastB&&G.lastB.rec;if(!R0)return [];const L=[];own().forEach(r=>{const c=R0[r.id];if(!c||r.ret)return;const kk=c.w>c.l+c.ab;const p=r.pos-divStart(r.d);
 if(r.d===2&&p<15&&kk)L.push({r,k:'j',why:'新十両の当落'});else if(r.d===1&&p<6&&kk)L.push({r,k:'m',why:'新入幕の当落'});else if(r.d===1&&p>=divSz(1)-5&&!kk)L.push({r,k:'x',why:'十両に残れるか'});
 else if(r.t==='S'&&c.w>=10){const H=(r.hist||[]).slice(-3);const s3=H.reduce((t,h)=>t+(h.w||0),0);if(H.length>=3&&s3>=31)L.push({r,k:'o',why:'大関とり(3 場所 '+s3+' 勝)'});}});return L.slice(0,4);}
const dn0=doNext;doNext=function(){try{if(G.phase==='post'&&!anyEv()&&!UI.bkGo){const C=cands();if(C.length){UI.bkGo=1;const old={};C.forEach(c=>{old[c.r.id]={d:c.r.d,t:c.r.t};});
  openM('<div class="memx bkw"><div class="memk">番付編成会議</div><h2>知らせを待つ</h2><p class="kaku">'+esc(bname(G.bnum+1))+'の番付を決める会議が、国技館で開かれています。部屋では皆が電話を待っています。</p><div class="bkd"><i></i><i></i><i></i></div><p class="mute">'+C.map(c=>esc(c.r.n)+'('+c.why+')').join('・')+'</p></div>');
  setTimeout(()=>{UI.bkGo=0;try{closeM();}catch(e){}dn0();try{C.forEach(c=>{const r=G.R[c.r.id];if(!r||r.ret)return;const o=old[r.id];let up=null;
   if(c.k==='j')up=r.d<=1;else if(c.k==='m')up=r.d===0;else if(c.k==='x')up=r.d<=1;else if(c.k==='o')up=r.t==='O';
   (UI.bkQ=UI.bkQ||[]).push({id:r.id,k:c.k,up:up});});save();render();}catch(e){console.error(e);}},2800);return;}}}catch(e){console.error(e);}
 return dn0.apply(this,arguments);};
const TX={j:['新十両','関取'],m:['新入幕','幕内力士'],o:['大関','大関'],x:['十両残留','関取']};
function bkModal(){const q=UI.bkQ;if(!q||!q.length||document.querySelector('#mdl.on'))return;const x=q[0];const r=G.R[x.id];if(!r){q.shift();return;}UI.bkCur=x;
 if(x.k==='x'){q.shift();openM('<div class="memx"><div class="memk">番付編成会議</div><h2>'+esc(r.n)+'</h2><p class="kaku">'+(x.up?'十両に踏みとどまりました。「首の皮一枚、つながりました。」':'幕下に落ちました。関取の座を失い、付け人をする側に戻ります。')+'</p>'+(x.up?'<button class="btn main" onclick="closeM()">OK</button>':bkBtns(0))+'</div>');return;}
 q.shift();
 if(x.up){const T=TX[x.k];openM('<div class="memx"><div class="memk">番付編成会議</div><h2>'+esc(r.n)+' '+T[0]+'!</h2><p class="kaku">'+(x.k==='o'?'審判部の親方と理事が使者として部屋を訪れ、大関昇進を伝えました。口上は?':'部屋の電話が鳴りました。'+(G.okami?esc(G.okami.n)+'さんが「上がったよ」と伝えます。':'「上がったぞ」。')+'このあと会見です。ひとことは?')+'</p>'+bkBtns(1)+'</div>');}
 else openM('<div class="memx"><div class="memk">番付編成会議</div><h2>'+esc(r.n)+' 見送り</h2><p class="kaku">'+TX[x.k][0]+'はかないませんでした。本人は黙って下を向いています。どう声をかけますか。</p>'+bkBtns(0)+'</div>');}
function bkBtns(up){const L=up?(UI.bkCur.k==='o'?['「謹んでお受けいたします。師匠のおかげです」','「大関の名に恥じぬよう、一層精進いたします」','「ふるさとの皆さんに恩返しをいたします」']:['「師匠のおかげです」','「次は'+(UI.bkCur.k==='j'?'幕内':'三役')+'を目指します」','「ふるさとに恩返しをしたいです」']):['励ます','厳しく言う','そっとしておく'];
 return '<div class="bkbt">'+L.map((t,i)=>'<button class="btn'+(i===0?' main':'')+'" onclick="bkAp('+up+','+i+')">'+esc(t)+'</button>').join('')+'</div>';}
window.bkAp=function(up,i){const x=UI.bkCur;const r=x&&G.R[x.id];closeM();if(!r)return;const p=r.per||'';let msg='';
 if(up){const T=TX[x.k];if(i===0){r.tr=cl((r.tr==null?50:r.tr)+3,0,100);msg='師匠への感謝を語りました。弟子の信頼が深まりました。';}
  else if(i===1){r.mor=cl(r.mor+6,0,100);msg='次の目標をはっきり口にしました。気力が上がりました。';}
  else{G.sup+=10;r.pop=cl((r.pop||20)+2,0,100);msg='ふるさとへの思いを語り、地元の後援会が増えました。';}
  storySx(r,'番付編成会議で'+T[0]+'が決まる。会見で'+['師匠への感謝を語る','次の目標を語る','ふるさとへの恩返しを誓う'][i],x.k==='o'?90:x.k==='m'?60:50);}
 else{const tab={'負けず嫌い':[4,8,1],'繊細':[8,-6,2],'マイペース':[3,0,4],'冷静':[3,2,4],'明るい':[6,2,1],'真面目':[5,5,2]};const v=(tab[p]||[5,2,2])[i];
  r.mor=cl(r.mor+v,0,100);r.tr=cl((r.tr==null?50:r.tr)+(v>=4?1:v<0?-2:0),0,100);
  msg=r.n+'('+(p||'性格')+')は'+(v>=6?'顔を上げ、「次こそ」と言いました。':v>=3?'うなずきました。':v>=0?'黙って稽古場へ向かいました。':'かえって肩を落としてしまいました。')+'(気力 '+(v>=0?'+':'')+v+')';}
 addNews(r.n+':'+msg);alertM('番付編成会議のあと',msg);save();};
const rn0=render;render=function(){const x=rn0.apply(this,arguments);try{if(!UI.title&&G&&UI.bkQ&&UI.bkQ.length&&!UI.bkGo)setTimeout(bkModal,150);}catch(e){}return x;};
document.head.insertAdjacentHTML('beforeend','<style>.cmov{position:absolute;left:0;right:0;top:0;bottom:0;pointer-events:none;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:5}'+
 '.ksf{position:absolute;left:8px;top:8px;background:rgba(0,0,0,.6);color:#ecd07a;border:1px solid #ecd07a;border-radius:4px;padding:2px 8px;font-size:13px}'+
 '.mono{font-size:34px;font-weight:700;letter-spacing:.15em;color:#fff;text-shadow:0 0 6px #000,0 0 14px #000;background:rgba(0,0,0,.45);padding:6px 18px;border-radius:6px}.mono.a{color:#ff6a4a;animation:mop .4s ease-out}.mono.b{font-size:24px}.monos{margin-top:6px;color:#fff;text-shadow:0 0 6px #000;font-size:16px}@keyframes mop{0%{transform:scale(1.8);opacity:0}100%{transform:none;opacity:1}}'+
 '.ksg{background:rgba(0,0,0,.6);color:#ecd07a;border:1px solid #ecd07a;border-radius:6px;padding:6px 14px;font-size:16px;text-align:center}.ksg small{display:block;font-size:12px;color:#ddd}'+
 '.zabs{position:absolute;left:0;right:0;top:0;bottom:0;pointer-events:none;overflow:hidden;z-index:6}.zabs i{position:absolute;bottom:-20px;width:22px;height:16px;border-radius:3px;opacity:.95;animation:zab 2.2s ease-out forwards}@keyframes zab{0%{transform:translateY(0) rotate(0)}55%{transform:translateY(-260px) rotate(var(--r))}100%{transform:translateY(-120px) rotate(calc(var(--r)*2));opacity:0}}'+
 '.ksn{display:inline-block;font-size:11px;padding:1px 7px;border-radius:10px;background:rgba(236,208,122,.15);color:var(--kin);margin:2px 4px}'+
 '.dhin .dhph{list-style:none;margin:4px 0 0;padding:0;min-height:1.5em;max-height:none;overflow:hidden}.dhin .dhph li{display:none}.dhin .dhph li.now{display:block;font-size:13px;color:var(--kin)}'+
 '.bkd{display:flex;gap:10px;justify-content:center;margin:14px 0}.bkd i{width:12px;height:12px;border-radius:50%;background:#c9a24a;animation:bkd 1s infinite}.bkd i:nth-child(2){animation-delay:.2s}.bkd i:nth-child(3){animation-delay:.4s}@keyframes bkd{0%,100%{opacity:.2}50%{opacity:1}}'+
 '.bkbt{display:flex;flex-direction:column;gap:8px;max-width:420px;margin:10px auto 0}</style>');
})();
