/* v410 二人相撲:どちらかが「次へ進む」(準備できた)を押したら、もう片方に知らせ(見本 cd418m1)と、右下に数え下げの丸(見本 cd417a)
   (ダルマさん 12-05「2人相撲 どちらかが次の週を選択したら もう片方に 残り5分のメッセージを表示 画面はじにカウンドダウンを表示」→ 見本 →「1 a」)
   ・親が先:子の画面に知らせと数え下げ。時間がたつと、親の iPad が今までどおり子の部屋を前の週と同じ設定のまま進める。
   ・子が先:親の画面に知らせと数え下げ。時間がたつと、親の部屋も今の設定のまま、短いほうの進め方(1 週間を過ごす/次の日を取る/次の場所へ)で進める(新しくした)。
   ・待つ時間は親の「相手を待つ時間」(5・10・30 分・待たない)。ふつうを 10 分 → 5 分にした。「待たない」のときは数え下げを出さない。
   ・host.json に since(親が押した時刻)と wait(待つ時間 ms)、guest.json に since(子が押した時刻)を足して、相手の画面で数える。
   ・知らせは 1 回の「準備」ごとに 1 回だけ。ボタンは「了解」(閉じる)と「準備完了」(自分も準備できたにする)。 */
(function(){
if(typeof MPT==='undefined'||typeof mpHostReady!=='function')return;
const CD={shown:'',auto:'',el:null,box:null};
window.CD417=CD;
const css='<style id="cd417">'+
 '.cdm{position:fixed;inset:0;z-index:400;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center}'+
 '.cdm .bx{width:min(360px,88vw);background:rgb(18,32,58);border:2px solid #c9a24a;border-radius:12px;padding:14px 16px;color:#fff;font-family:var(--min);box-shadow:0 10px 40px #000a}'+
 '.cdm h3{margin:0 0 8px;color:#f6d77a;font-size:16px}.cdm p{margin:6px 0;line-height:1.6;font-size:13px}.cdm .big{font-size:30px;font-family:Dela,sans-serif;color:#f6d77a;text-align:center;margin:4px 0}'+
 '.cdm .bt{display:flex;gap:10px;justify-content:center;margin-top:12px}.cdm button{font:inherit;font-size:13px;padding:6px 14px;border-radius:8px;border:1px solid #c9a24a;background:#c9a24a;color:#1a1408;cursor:pointer}.cdm button.s{background:none;color:#f6d77a}'+
 '.cda{position:fixed;right:calc(16px + env(safe-area-inset-right));bottom:calc(16px + env(safe-area-inset-bottom));z-index:350;width:118px;height:118px;border-radius:50%;background:rgb(18,32,58);border:3px solid #c9a24a;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 20px #000a;font-family:var(--min);cursor:pointer;text-align:center}'+
 '.cda small{font-size:11px;color:#c8d3ea}.cda b{font-family:Dela,sans-serif;font-size:30px;color:#f6d77a;line-height:1.1}.cda i{font-style:normal;font-size:11px;color:#c8d3ea}'+
 '@media(max-width:700px){.cda{width:96px;height:96px}.cda b{font-size:24px}}'+
 '</style>';
document.head.insertAdjacentHTML('beforeend',css);
/* 1) 押した時刻と待つ時間を、host.json・guest.json に足す */
{const W=MPT.write;MPT.write=async function(id,files){try{if(files){files=Object.assign({},files);
  if(files['host.json']&&G&&G.mp&&G.mp.role==='host'){const o=JSON.parse(files['host.json']);const m=G.mp;o.since=m.hReady?(m.since||0):0;const w=mpWaitMs();o.wait=w===Infinity?0:w;files['host.json']=JSON.stringify(o);}
  if(files['guest.json']&&UI.mpGuest){const o=JSON.parse(files['guest.json']);o.since=o.ready?(MPG.rSince||Date.now()):0;files['guest.json']=JSON.stringify(o);}}}catch(e){}
 return W.apply(this,[id,files]);};}
{const g0=mpGuestReady;mpGuestReady=function(v){try{if(v&&!MPG.ready)MPG.rSince=Date.now();if(!v)MPG.rSince=0;}catch(e){}return g0.apply(this,arguments);};}
/* 2) いまの数え下げ(相手が準備できていて、こちらはまだ) */
function act(){return G.phase==='basho'?'stepDay':G.phase==='post'?'doNext':'doWeekUI';}
function what(){return G.phase==='basho'?'次の日':G.phase==='post'?'次の場所':'次の週';}
function state(){if(!G||UI.title)return null;const now=Date.now();
 if(UI.mpGuest){if(!MPG.id||typeof mpIsP!=='function'||!mpIsP())return null;const h=MPG.host||{};
  if(!(h.ready&&h.n===MPG.n)||MPG.ready||!h.wait||!h.since)return null;
  return {key:'g'+MPG.n,dl:h.since+h.wait,total:h.wait,who:typeof mpHeyaN==='function'?mpHeyaN(0)+'(親)':'親',a:h.act,host:0};}
 const m=G.mp;if(!m||m.role!=='host'||!m.id||!(m.gh>0))return null;const g=MP.peer||{};
 if(!(g.n===m.n&&g.ready)||m.hReady)return null;const w=mpWaitMs();if(w===Infinity)return null;
 if(m.gSeenN!==m.n){m.gSeenN=m.n;m.gSeen=now;}
 const st=(g.since&&g.since<=now+60000&&g.since>=m.gSeen-w)?g.since:m.gSeen;
 return {key:'h'+m.n,dl:st+w,total:w,who:typeof mpHeyaN==='function'?mpHeyaN(m.gh)+'(子)':'子',a:g.act,host:1};}
const mmss=ms=>{const s=Math.max(0,Math.ceil(ms/1000));return Math.floor(s/60)+':'+('0'+s%60).slice(-2);};
function badge(st){if(!st){if(CD.el){CD.el.remove();CD.el=null;}return;}
 if(!CD.el){CD.el=document.createElement('div');CD.el.className='cda';CD.el.onclick=()=>{CD.shown='';};document.body.appendChild(CD.el);}
 const r=st.dl-Date.now();CD.el.innerHTML='<small>'+what()+'まで</small><b>'+mmss(r)+'</b><i>'+(r>0?'相手は準備できた':'まもなく進みます')+'</i>';}
function closeBox(){if(CD.box){CD.box.remove();CD.box=null;}}
function readyNow(){closeBox();try{if(UI.mpGuest)mpGuestReady(1,act());else mpHostReady(act());}catch(e){try{sysLog('二人相撲の準備完了',e);}catch(x){}}}
window.cdReady=readyNow;window.cdClose=closeBox;
function box(st){closeBox();const an=(typeof MP_ACT!=='undefined'&&st.a&&MP_ACT[st.a])?'「'+MP_ACT[st.a]+'」':'「次へ進む」';const min=Math.round(st.total/60000);
 CD.box=document.createElement('div');CD.box.className='cdm';
 CD.box.innerHTML='<div class="bx"><h3>相手が'+what()+'へ進む準備をしました</h3><p>'+esc(st.who)+'が'+an+'を押しました。</p><div class="big">残り <span class="cdl">'+mmss(st.dl-Date.now())+'</span></div>'+
  '<p>'+min+' 分たつと、こちらの部屋は<b>今の稽古・作戦のまま</b>'+what()+'へ進みます。決めることがあれば、今のうちにどうぞ。</p><div class="bt"><button onclick="cdClose()">了解</button><button class="s" onclick="cdReady()">準備完了</button></div></div>';
 CD.box.addEventListener('click',e=>{if(e.target===CD.box)closeBox();});document.body.appendChild(CD.box);}
function tick(){let st=null;try{st=state();}catch(e){st=null;}
 badge(st);
 if(!st){closeBox();return;}
 if(CD.shown!==st.key){CD.shown=st.key;box(st);}
 if(CD.box){const l=CD.box.querySelector('.cdl');if(l)l.textContent=mmss(st.dl-Date.now());}
 /* 子が先に準備して時間がたった:親の部屋も今の設定で進める */
 if(st.host&&Date.now()>=st.dl&&CD.auto!==st.key){
  if(G.phase==='post'&&G.ev&&G.ev.length)return; /* 場所後の出来事に返事が要るときは進めない(親が返事をしてから) */
  CD.auto=st.key;closeBox();
  try{addNews('〔二人相撲〕'+st.who.replace('(子)','')+'の準備ができてから '+Math.round(st.total/60000)+' 分たったので、親の部屋も今の設定のまま進めました。');}catch(e){}
  try{mpHostReady(act());}catch(e){try{sysLog('二人相撲の自動で進める',e);}catch(x){}}}}
window.cdTick=tick;
setInterval(tick,1000);
})();
