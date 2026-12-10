/* v505 二人相撲でも「▶▶ 次の場所まで進める」(ダルマさん「実施」→ 見本 ab2p →「OK」)
 ・ボタンは MP_ACT の 1 つ(abGo)。押すと「準備できた(次の場所まで)」。ふたりとも abGo のときだけ親の iPad がまとめて進める。
   片方がほかの進め方(1 週・1 日・初日まで・千秋楽まで・次の場所へ)なら短いほう=相手の選んだもの。相手を待たずに進めるときは 1 週・1 日・次の場所へ。
 ・まとめて進める間はどちらの部屋も見る:決めることが出た(各部屋の G.ev が増えた)/場所後の出来事に返事が要る/見せ場の一番
   (その部屋の持ち主が「見せ場の一番で止まる」にしていれば。設定は G.abMb{部屋:0/1} で子の分は差分で届く)で止まり、G.abStop2 に理由を残す(世界といっしょに子へ)。
 ・通信は止まったとき・終わったときの 1 回(親の mpHostTick が進めたあとに書く)。 */
(function(){
if(typeof MP_ACT==='undefined')return;
MP_ACT.abGo='次の場所まで進める';
const modalOn=()=>!!document.querySelector('#mdl.on');
const solo=window.abGo;
const hasGuest=()=>!!(G&&G.mp&&G.mp.role==='host'&&G.mp.id&&G.mp.gh>=0);
const live2=()=>!!(G&&((G.mp&&G.mp.role==='host'&&G.mp.id&&G.mp.gh>0)||(UI.mpGuest&&typeof mpIsP==='function'&&mpIsP())));
const lsMb=()=>{try{return localStorage.getItem('gsmAbMb')!=='0';}catch(e){return true;}};
/* 自分の部屋はこの端末の設定。親の iPad が子の部屋を見るときは、子から差分で届いた G.abMb[子の部屋] */
function mbPref(h){if(h===ME())return lsMb();if(G&&G.abMb&&G.abMb[h]!=null)return !!G.abMb[h];return true;}
window.abMb=function(v){try{localStorage.setItem('gsmAbMb',v?'1':'0');}catch(e){}if(G&&UI.mpGuest&&live2()){G.abMb=G.abMb||{};G.abMb[ME()]=v?1:0;}};
function ab2pRun(){const m=G.mp||{};const gh=(m.gh>0&&G.P&&pI(m.gh)>=0)?m.gh:0;const me=ME();G.abStop2=null;
 const evOf=h=>h===me?(G.ev||[]).length:inP(h,()=>(G.ev||[]).length);
 const stop=(k,h)=>{G.abStop2={k:k,h:h,ph:G.phase,wk:G.wk,day:G.B?G.B.day:0,b:G.bnum};};
 let k=0;while(k++<200){
  if(G.phase==='train'){const a=evOf(me),b=gh?evOf(gh):0;doWeek();if(modalOn())return stop('modal',me);
   if(evOf(me)>a)return stop('ev',me);if(gh&&evOf(gh)>b)return stop('ev',gh);continue;}
  if(G.phase==='basho'){if(!G.B)return stop('modal',me);UI.bouts=advanceDay();if(modalOn())return stop('modal',me);
   if(G.phase==='basho'){for(const x of (UI.bouts||[])){if(!x.mb||!G.R[x.w]||!G.R[x.l])continue;for(const h of [G.R[x.w].h,G.R[x.l].h]){if((h===me||(gh&&h===gh))&&mbPref(h))return stop('mb',h);}}}
   continue;}
  if(G.phase==='post'){if(anyEv())return stop('post',me);if(gh&&inP(gh,()=>anyEv()))return stop('post',gh);MP_ORIG.doNext();return;}
  break;}}
MP_ORIG.abGo=ab2pRun;
window.abGo=function(){
 if(UI.mpGuest)return (typeof mpIsP==='function'&&mpIsP())?mpGuestReady(1,'abGo'):undefined;
 if(hasGuest()){if(UI.bkGo||modalOn()){toast('お知らせを閉じてから進めてください。');return;}return mpHostReady('abGo');}
 if(G&&G.mp){ab2pRun();save();render();return;}/* 親だけ(子の参加を待っている間) */
 return solo.apply(this,arguments);};
/* 進め方:abGo はいちばん長い。相手がほかを選べば相手のもの、相手を待たずに進めるときは今の段階の 1 歩 */
const pk0=mpPickAct;mpPickAct=function(h,g){
 if(h==='abGo'){if(g==='abGo')return 'abGo';const k=(g&&MP_ACT[g])?g:(G.phase==='basho'?'stepDay':G.phase==='post'?'doNext':'doWeekUI');
  try{addNews('〔二人相撲〕'+(g?'子は「'+MP_ACT[g]+'」を選んだので、':'子の準備がなかったので、')+'短いほうに合わせて「'+MP_ACT[k]+'」で進めました(親は「次の場所まで進める」)。');toast('短いほうに合わせて「'+MP_ACT[k]+'」で進めました');}catch(e){}return k;}
 if(g==='abGo')return pk0(h,h);return pk0(h,g);};
/* 画面 */
const DV=['幕内','十両','幕下','三段目','序二段','序ノ口'];
function routeHTML(){const ph=G.phase;const c=(on,t)=>'<span'+(on?' class="now"':'')+'>'+t+'</span>';
 return '<div class="rt">'+c(ph==='train','稽古'+(ph==='train'?' 第'+G.wk+'週':''))+'<i>▶</i>'+c(ph==='basho','本場所'+(ph==='basho'&&G.B?' '+(G.B.day+1)+'日目':''))+'<i>▶</i>'+c(ph==='post','場所後')+'<i>▶</i>'+c(false,'番付発表・通信簿')+'</div>';}
function st2(){const host=!UI.mpGuest;let my,pt,myH,ptH;
 if(host){const m=G.mp,g=MP.peer||{};myH=0;ptH=m.gh;my={r:m.hReady,a:m.act};pt={r:g.n===m.n&&g.ready,a:g.act};}
 else{const H=MPG.host||{};myH=MPG.gh;ptH=0;my={r:MPG.ready,a:MPG.act};pt={r:H.ready&&H.n===MPG.n,a:H.act};}
 return {host,my,pt,myH,ptH};}
function curStop(){const s=G.abStop2;if(!s)return null;if(s.b!==G.bnum||s.ph!==G.phase)return null;if(G.phase==='train'&&s.wk!==G.wk)return null;if(G.phase==='basho'&&s.day!==(G.B?G.B.day:0))return null;return s;}
function ab2Panel(){const S=st2();const s=curStop();const mine=mpMine();
 const lab=(x,h)=>x.r?'<span class="ok">● '+esc(MP_ACT[x.a]||'準備できた')+'</span>':(s&&s.h===h&&s.k!=='mb'?'<span class="wt">返事をしています…</span>':'<span class="wt">… まだ選んでいません</span>');
 let btn;if(mine.r&&mine.k==='abGo')btn='<button class="btn main big mprd" onclick="'+mine.cancel+'">✓ 準備できた(次の場所まで)・取り消す</button>';
 else if(mine.r)btn='<button class="btn main big" disabled>▶▶ 次の場所まで進める</button>';
 else btn='<button class="btn main big" onclick="abGo()">▶▶ '+(s?'続きから進める':'次の場所まで進める')+'</button>';
 const who=h=>esc(mpHeyaN(h))+(h===ME()?'(あなた)':'');
 const why=!s?'':s.k==='mb'?'<b>'+(G.B?G.B.day:'')+'日目で止まりました:'+who(s.h)+'の見せ場の一番がありました。</b>取組を見たら、もう一度ふたりで ▶▶ を押すと続きから進みます。':
  s.k==='post'?'<b>場所後で止まりました:'+who(s.h)+'に場所後の出来事の返事が要ります。</b>返事をしたら、もう一度ふたりで ▶▶ を押すと番付発表へ進みます。':
  s.k==='ev'?'<b>'+(G.phase==='train'?'稽古 第'+G.wk+'週':'')+'で止まりました:'+who(s.h)+'に決めることが出ました。</b>'+(s.h===ME()?'部屋の画面で返事をしてから':'相手が返事をしたら')+'、もう一度ふたりで ▶▶ を押すと続きから進みます。':
  '<b>親の iPad でお知らせが出たので止まりました。</b>もう一度ふたりで ▶▶ を押すと続きから進みます。';
 return '<div class="abgo ab2"><div class="hd">'+btn+'<div class="tx">稽古の残りの週・本場所・番付発表まで、まとめて進めます。終わったら<b>「場所の通信簿」</b>で弟子ひとりひとりの成績・番付・節目を見せます。</div></div>'+routeHTML()+
  '<div class="p2"><span><b>二人相撲</b></span><span>'+esc(mpHeyaN(S.myH))+'('+(S.host?'親':'子')+'・あなた):'+lab(S.my,S.myH)+'</span><span>'+esc(mpHeyaN(S.ptH))+'('+(S.host?'子':'親')+'):'+lab(S.pt,S.ptH)+'</span>'+
  '<span class="ex">ふたりとも ▶▶ を選ぶと、親の iPad が次の場所までまとめて進めます。相手が「1 週間を過ごす」などを選んだら、短いほうに合わせてそこまで進みます。</span></div>'+
  (why?'<div class="abstop">'+why+'</div>':'')+
  '<div class="op"><label><input type="checkbox" '+(mbPref(ME())?'checked':'')+' onchange="abMb(this.checked)"> 見せ場の一番で止まる(自分の部屋)</label><span>止まるのは、どちらかの部屋に決めることが出たときと、場所後の出来事に返事が要るとき。1 週ずつ進めるボタンも今までどおり使えます。</span>'+
  (G.bnum>1?'<button class="btn sm" onclick="abOpen()">先場所の通信簿</button>':'')+'</div></div>';}
const R1=render;render=function(){const x=R1.apply(this,arguments);try{
 if(G&&!UI.title&&me()&&live2()&&!document.querySelector('.abgo')){const v=UI.view,ph=G.phase;
  if((ph==='train'&&v==='keiko')||(ph==='basho'&&v==='basho')||(ph==='post'&&v==='home')){const a=document.querySelector('#app');
   const L=a?[...a.children]:[];const ni=L.findIndex(c=>c.id==='nav');/* 二人相撲の帯(#hdr より上)の下、#nav より後ろに置く */
   const f=L.slice(ni+1).find(c=>c.tagName!=='IMG'&&!c.matches('.ktabs,#mdl'));if(f)f.insertAdjacentHTML('beforebegin',ab2Panel());}}
 }catch(e){console.error(e);}return x;};
const st=document.createElement('style');st.textContent=`
.abgo .p2{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin-top:8px;padding:6px 10px;border:1px solid #3d6b8a;border-radius:8px;background:rgba(61,107,138,.14);font-size:13px}
.abgo .p2 b{color:#9cc9e8}.abgo .p2 .ok{color:#7fc48a;font-weight:bold}.abgo .p2 .wt{color:#e0b44a}.abgo .p2 .ex{flex-basis:100%;opacity:.8;font-size:12px}
.abgo .big.mprd{background:#2f5a3a;border-color:#7fc48a;color:#fff}`;document.head.appendChild(st);
})();
