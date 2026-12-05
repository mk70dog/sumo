/* v400 マネージャーも取り合いに(ダルマさん「マネージャーも実施する」12-05)。v399 の部品(部屋付き親方の取り合い・移籍の申し入れ(見本 st402、ダルマさん「2人相撲 部屋付き親方 スタッフの取り合いはどうかね?」→ 案 → 移籍の決まりを調べて案を直す →「実施」→ 見本 →「実施」12-05)
   ①実在の親方から来る部屋付き親方(tid つき)は、同じ一門のプレイヤーの「雇える人」にも出る(共通の人)
   ②会って話す(1 週 1 回・5 万円)・一門の親方に口添え(1 回)・迎える支度(ふつう/30 万/60 万)・本人が気にしていること 5 種
   ③両方が声をかけたら週の終わりに本人が選ぶ(決め手つき) ④同じ一門のプレイヤーの部屋付き親方に「移籍の申し入れ」→ 相手が受けたら次の場所の前に移る。数字は推定。 */
(function(){
const MP=()=>!!(G&&G.P&&G.P.length>1);
const hn=h=>G.heya[h]?G.heya[h].n+'部屋':'ほかの部屋';
function hs(s){let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h;}
const key=s=>s&&s.tid!=null?'t'+s.tid:(s&&s.mgS?s.mgS:null);
const isMg=s=>s&&s.role==='sc';
const mgPow=s=>['meki','net','jim','eig'].reduce((t,k)=>t+((s.sk||{})[k]||0),0);/* 腕のいいマネージャー(4 つの合計 46 以上=平均 11.5、推定)は共通の人 */
const WANT_CO=[['sei','部屋の勢い(関取の数)'],['nin','弟子の数'],['mak','指導を任せてもらえるか'],['sht','迎える支度'],['en','師匠との縁']];
const WANT_MG=[['kyu','給与の条件'],['sei','部屋の勢い(関取の数)'],['nin','弟子の数'],['mak','仕事を任せてもらえるか'],['hyo','部屋の評判']];
const WL=s=>isMg(s)?WANT_MG:WANT_CO;let WANT=WANT_CO;
const wantOf=s=>WL(s)[hs(key(s)||s.sid)%5][0];
function match(s,k){k=k||wantOf(s);const o=own();
 if(k==='sei')return Math.min(1,o.filter(r=>r.d<=1).length/3);
 if(k==='nin')return Math.min(1,o.length/18);
 if(k==='mak')return Math.max(0,1-(G.staff||[]).filter(x=>x.role===(isMg(s)?'sc':'co')).length/(isMg(s)?2:3));
 if(k==='kyu')return ((s.stLv||0))/2;
 if(k==='hyo')return Math.min(1,Math.max(0,((G.rep==null?50:G.rep)-20)/60));
 if(k==='sht')return ((s.stLv||0))/2;
 if(k==='en'){const fh=s.from?G.heya.find(h=>h.n===s.from):null;return fh&&fh.ic===me().ic?1:.3;}return 0;}
const mk=v=>v>=.66?'◎':v>=.33?'○':'△';
const icOf=h=>G.heya[h]?G.heya[h].ic:-1;
/* 他のプレイヤーの同じ人 */
function rivals(s){if(!MP()||!key(s))return [];const a=G.PA||0;const out=[];G.P.forEach((P,i)=>{if(i===a)return;const q=(P.market||[]).find(x=>key(x)===key(s));if(q)out.push({i,h:P.h,q});});return out;}
/* 親の iPad:共通の人を写す */
function share(){if(!MP())return;const L=[];forP(i=>{(G.market||[]).forEach(s=>{if(isMg(s)&&!s.mgS&&!s.mgNo){if(mgPow(s)>=46)s.mgS='m'+s.sid;else s.mgNo=1;}if((s.role==='co'||isMg(s))&&key(s))L.push({i,h:G.P[i].h,s});});});
 L.forEach(x=>{const fh=!isMg(x.s)&&x.s.from?G.heya.find(h=>h.n===x.s.from):null;G.P.forEach((P,j)=>{if(j===x.i)return;if(fh&&icOf(P.h)!==fh.ic)return;if(G.heya[P.h]&&G.heya[P.h].n===x.s.from)return;
  inP(P.h,()=>{if((G.market||[]).some(y=>key(y)===key(x.s))||(G.staff||[]).some(y=>key(y)===key(x.s)))return;const c=JSON.parse(JSON.stringify(x.s));delete c.stOff;delete c.stTalk;delete c.stPush;delete c.stLv;if(c.salB){c.sal=c.salB;delete c.salB;}c.stShared=1;G.market.push(c);x.s.stShared=1;});});});}
/* 口説く */
const nmOf=s=>isMg(s)?s.n+'さん':s.n.replace(/^元・/,'')+'親方';
window.stTalk=function(sid){const s=G.market.find(x=>x.sid===sid);if(!s)return;if(s.stTW===vWk()){alertM('会って話す','今週はもう会いました。');return;}if(G.money<5){alertM('会って話す','資金が足りません。');return;}
 G.money-=5;s.stTW=vWk();s.stTalk=(s.stTalk||0)+1;const L=['部屋の稽古のことを、じっくり話しました。','会食で、現役時代の話に花が咲きました。','弟子たちの様子を、熱心に聞いてくれました。'];save();stOpen(sid);alertM('会って話す',nmOf(s)+'と'+(isMg(s)?['部屋の仕事のことを、じっくり話しました。','会食で、前の仕事の話を聞きました。','後援会や弟子の暮らしのことを、熱心に聞いてくれました。']:L)[s.stTalk%3]);};
window.stPushGo=function(sid){const s=G.market.find(x=>x.sid===sid);if(!s||s.stPush)return;s.stPush=1;save();stOpen(sid);alertM(isMg(s)?'後援会の口添え':'一門の親方に口添え',(isMg(s)?'後援会の方が、':'一門の親方が、')+nmOf(s)+'に「あの部屋はいいところだ」と話してくれました。');};
window.stLvSet=function(sid,v){const s=G.market.find(x=>x.sid===sid);if(!s)return;s.stLv=v;save();stOpen(sid);};
const seg=(l,c)=>[1,2,3].map(k=>'<i class="'+(k<=l?c:'')+'"></i>').join('');
window.stOpen=function(sid){const s=G.market.find(x=>x.sid===sid);if(!s)return closeM();const R=rivals(s);const n=s.stTalk||0;const w=wantOf(s);const lv=s.stLv||0;
 WANT=WL(s);const mg=isMg(s);let h='<h2>'+esc(s.n)+' <small class="mute" style="font-size:12px">'+(mg?'マネージャー':'部屋付き親方')+'・'+Math.floor(s.age)+' 歳'+(!mg&&s.from?'・'+esc(s.from)+'部屋から':'')+(mg?'・給与 '+man(s.sal)+'/場所':'')+'</small></h2>';
 if(R.length)h+='<div class="trbox"><h4>取り合い:'+R.map(x=>esc(hn(x.h))).join('・')+'も声をかけています</h4><div class="trvs"><b>'+esc(hn(ME()))+'</b><span class="sg">'+seg(Math.min(3,n),'me')+'</span>話した '+n+' 回'+(s.stOff?'・<b style="color:#9cc3f0">声をかけた</b>':'')+'</div>'+
  R.map(x=>'<div class="trvs"><b>'+esc(hn(x.h))+'</b><span class="sg">'+seg(Math.min(3,x.q.stTalk||0),'rv')+'</span>話した '+(x.q.stTalk||0)+' 回'+(x.q.stOff?'・<b style="color:#9cc3f0">声をかけた</b>':'')+'</div>').join('')+'<div class="mute" style="font-size:12px">両方が声をかけたら、その週の終わりに本人が選びます。</div></div>';
 h+='<div class="trbox"><h4>本人が気にしていること</h4><div class="trw">'+WANT.map(x=>'<span class="'+(n>=2&&x[0]===w?'on':n===1&&(x[0]===w||x[0]===WANT[(hs(s.sid)%4+1+WANT.findIndex(y=>y[0]===w))%5][0])?'mb':'')+'">'+x[1]+(n>=2&&x[0]===w?' '+mk(match(s)):'')+'</span>').join('')+'</div><div class="mute" style="font-size:12px;margin-top:4px">'+(n===0?'会って話すとわかってきます。':n===1?'2 つにしぼれました(点線)。もう一度会うとはっきりします。':'◎○△ は、いまの部屋が合っているか。')+'</div></div>';
 h+='<div class="trbox"><h4>口説く</h4><div class="trp"><button class="'+(s.stTW===vWk()?'no':'')+'" onclick="stTalk('+sid+')">会って話す<small>'+(s.stTW===vWk()?'今週は会いました':'1 週に 1 回・会食 5 万円')+'</small></button><button class="'+(s.stPush?'no':'')+'" onclick="stPushGo('+sid+')">'+(mg?'後援会の口添え':'一門の親方に口添え')+'<small>'+(s.stPush?'頼みました':'1 回だけ'+(MP()?'・相手には見えません':''))+'</small></button></div>'+
  '<div style="margin-top:8px;font-size:13px">'+(mg?'給与の条件:':'迎える支度:')+(mg?['今のまま','2 割増し','5 割増し']:['ふつう','手厚く(30 万円)','最高(60 万円)']).map((t,i)=>'<button class="btn sm'+(lv===i?' main':'')+'" onclick="stLvSet('+sid+','+i+')">'+t+'</button>').join(' ')+'</div></div>'+
  '<div class="btns" style="margin-top:10px"><button class="btn main" onclick="closeM();doHire('+sid+')">'+(R.length?'声をかける':'雇う')+'</button><button class="btn" onclick="closeM()">閉じる</button></div>';openM(h);};
/* 支度・口添え・話したことで来てくれやすく(一人用でも) */
const ca=coAcc;coAcc=function(s){if(window._stForce&&s&&s.sid===window._stForce)return 1;let p=ca.apply(this,arguments);try{p+=Math.min(3,s.stTalk||0)*.04+(s.stPush?.06:0)+(s.stLv||0)*.04+match(s)*.04;}catch(e){}return Math.min(.97,p);};
/* 声をかける:相手も持っていれば週の終わりに返事 */
const LVC=s=>isMg(s)?0:[0,30,60][s.stLv||0];const LVS=s=>isMg(s)?[1,1.2,1.5][s.stLv||0]:1;
const hs0=hireStaff;hireStaff=function(sid){const s=G.market.find(x=>x.sid===sid);if(s&&isMg(s)&&s.stLv&&!s.salB){s.salB=s.sal;s.sal=Math.round(s.sal*LVS(s));}else if(s&&isMg(s)&&s.salB){s.sal=Math.round(s.salB*LVS(s));}
 if(window._stGo||!s||!MP()||!rivals(s).length){if(s&&!window._stGo&&s.stLv&&!isMg(s)){const c=[0,30,60][s.stLv];if(G.money<c)return '支度の資金が足りません。';const m=hs0.apply(this,arguments);if(m==='OK')G.money-=c;return m;}return hs0.apply(this,arguments);}
 if(G.phase==='basho')return '本場所の最中は話を進められません。';if(s.stOff)return '返事を待っています。返事はこの週の終わりに出ます。';
 if(G.staff.filter(x=>x.role===s.role).length>=ROLE[s.role].max)return ROLE[s.role].n+'は '+ROLE[s.role].max+' 人までです。';
 const c=LVC(s);if(G.money<c)return '支度の資金が足りません。';s.stOff={lv:s.stLv||0,wk:vWk()};save();
 return nmOf(s)+'に声をかけました。'+rivals(s).map(x=>hn(x.h)).join('・')+'も声をかけています。返事はこの週の終わりに出ます。';};
function score(s){const F=typeof oyFame==='function'?oyFame()[0]:1;return {talk:.3*Math.min(1,(s.stTalk||0)/3),lv:.15*(s.stOff?s.stOff.lv:0)/2,fame:.15*Math.min(1,Math.max(0,F-1)*2),want:.3*match(s),push:s.stPush?.12:0,luck:.1*Math.random()};}
const RN={talk:'何度も会って話したこと',lv:'迎える支度',fame:'親方の名声',push:'一門の親方の口添え'};
function rec(h,o){const H=G.heya[h];if(!H)return;H.stori=H.stori||{w:0,l:0,L:[]};if(o.win)H.stori.w++;else H.stori.l++;H.stori.L.unshift(o);if(H.stori.L.length>20)H.stori.L.length=20;(H.trMsg=H.trMsg||[]).push(o);}
function resolve(){if(!MP())return;const all=[];forP(i=>{(G.market||[]).forEach(s=>{if(s.stOff)all.push({i,h:G.P[i].h,sid:s.sid,k:key(s)});});});const seen=new Set();
 all.forEach(x=>{if(seen.has(x.k))return;seen.add(x.k);const O=all.filter(y=>y.k===x.k);
  const hire=(y,force)=>{let m='';inP(y.h,()=>{const s=G.market.find(q=>q.sid===y.sid);if(!s)return;const lv=s.stOff.lv;delete s.stOff;window._stGo=1;if(force)window._stForce=s.sid;try{m=hs0(s.sid);if(m==='OK')G.money-=isMg(s)?0:[0,30,60][lv];else addNews(nmOf(s)+'の返事:'+m);}finally{window._stGo=0;window._stForce=null;}});return m;};
  if(O.length===1){hire(O[0],false);return;}
  const S=O.map(y=>inP(y.h,()=>{const s=G.market.find(q=>q.sid===y.sid);if(!s)return null;const sc=score(s);return {y,s,sc,t:Object.values(sc).reduce((a,b)=>a+b,0),m:match(s),want:wantOf(s)};})).filter(Boolean);if(S.length<2)return;
  S.sort((a,b)=>b.t-a.t);const W=S[0],L=S[1];let bk='talk',bd=-9;['talk','lv','fame','want','push'].forEach(k=>{const d=W.sc[k]-L.sc[k];if(d>bd){bd=d;bk=k;}});
  WANT=WL(W.s);const RN2=isMg(W.s)?{talk:'何度も会って話したこと',lv:'給与の条件',fame:'親方の名声',push:'後援会の口添え'}:RN;const why=bk==='want'?(WANT.find(z=>z[0]===W.want)||['',''])[1]:RN2[bk];const nm=nmOf(W.s);
  const tbl=S.map(z=>({n:hn(z.y.h),nj:'話した '+(z.s.stTalk||0)+' 回',lv:z.s.stOff?z.s.stOff.lv:0,m:mk(z.m),push:z.s.stPush?(isMg(z.s)?'後援会の口添え':'一門の口添え'):'なし'}));
  const ok=hire(W.y,true);inP(L.y.h,()=>{G.market=G.market.filter(q=>q.sid!==L.y.sid);addNews(nm+'は'+hn(W.y.h)+'を選びました。決め手は「'+why+'」だったようです。');});
  const base={n:nm,b:G.bnum,winH:W.y.h,why:why,say:'本人は「'+(bk==='want'?'あの部屋なら、自分の力を生かせると思った':bk==='talk'?'何度も足を運んでもらって、気持ちが決まった':bk==='push'?'一門の先輩の言葉が背中を押した':bk==='lv'?'温かく迎えてもらえると思った':'あの親方のもとで働きたい')+'」と話していました',want:(WANT.find(z=>z[0]===W.want)||['',''])[1],tbl:tbl,ok:ok==='OK',st:1,mg:isMg(W.s)?1:0};
  rec(W.y.h,Object.assign({},base,{win:1,vs:hn(L.y.h)}));rec(L.y.h,Object.assign({},base,{win:0,vs:hn(W.y.h)}));});}
/* ===== 移籍の申し入れ ===== */
window.stAsk=function(sid,h){const H=G.heya[ME()];if(!H)return;if(H.xReq&&H.xReq.b===G.bnum){alertM('移籍の申し入れ','申し入れは 1 場所に 1 回までです。');return;}H.xReq={sid:sid,to:h,b:G.bnum};save();render();alertM('移籍の申し入れ',hn(h)+'に申し入れました。次の週に、相手の部屋に知らせが届きます。');};
EVT.stXfer={t:'移籍の申し入れ',d:e=>{const s=(G.staff||[]).find(x=>x.sid===e.sid);return hn(e.from)+'から「部屋付きの'+(s?s.n.replace(/^元・/,'')+'親方':'親方')+'を、うちに迎えたい」と申し入れがありました。'+(e.will?'本人も前向きなようです。':'本人は迷っているようです。');},
 c:()=>['受ける(次の場所の前に移る)','断る'],
 ap:(e,i)=>{const s=(G.staff||[]).find(x=>x.sid===e.sid);if(!s)return '';const nm=s.n.replace(/^元・/,'')+'親方';if(i===0){G.stXQ=G.stXQ||[];G.stXQ.push({sid:e.sid,from:ME(),to:e.from});return '申し入れを受けました。'+nm+'は、次の場所の前に理事会の承認を受けて'+hn(e.from)+'へ移ります。';}
  if(e.will)s.hito=Math.max(1,(s.hito||10)-1);(G.heya[e.from].trMsg=G.heya[e.from].trMsg||[]).push({n:nm,b:G.bnum,winH:ME(),why:'相手の部屋が申し入れを断った',say:'今回は話がまとまりませんでした',want:'',tbl:[],ok:false,xf:1});return '申し入れを断りました。'+nm+'は部屋に残ります。';}};
if(typeof EVH==='object'&&EVH)EVH.stXfer=[{j:0,h:'次の場所の前に移る',ar:''},{j:0,h:'部屋に残る',ar:''}];
function asks(){if(!MP())return;G.P.forEach((P,i)=>{const H=G.heya[P.h];const q=H&&H.xReq;if(!q||q.sent)return;q.sent=1;inP(q.to,()=>{const s=(G.staff||[]).find(x=>x.sid===q.sid);if(!s)return;const will=(s.hito||10)<12||Math.random()<.5;G.ev.push({k:'stXfer',id:'x'+Date.now()+i,sid:q.sid,from:P.h,will:will?1:0});});});}
function moveAll(){if(!G.stXQ||!G.stXQ.length)return;G.stXQ.forEach(q=>{let s=null;inP(q.from,()=>{s=(G.staff||[]).find(x=>x.sid===q.sid);if(!s)return;G.staff=G.staff.filter(x=>x.sid!==q.sid);if(s.myo){G.myoL=(G.myoL||[]).filter(x=>x.n!==s.myo);}});
  if(!s)return;inP(q.to,()=>{if(G.staff.filter(x=>x.role==='co').length>=ROLE.co.max){addNews(s.n+'は部屋付き親方の枠がいっぱいで、移れませんでした。');return;}G.staff.push(s);if(s.myo){G.myoL=G.myoL||[];G.myoL.push({n:s.myo,h:s.sid});}if(s.tid!=null&&G.toshi&&G.toshi[s.tid])G.toshi[s.tid].heya=me().n;addNews(s.n+'が理事会の承認を受けて、'+hn(q.from)+'から移ってきました。');});
  inP(q.from,()=>addNews(s.n+'は理事会の承認を受けて、'+hn(q.to)+'へ移りました。'));});G.stXQ=[];}
const dw=doWeek;doWeek=function(){try{share();resolve();asks();}catch(e){console.error(e);}return dw.apply(this,arguments);};
const nc=nextCycle;nextCycle=function(){const r=nc.apply(this,arguments);try{if(G.phase==='train')moveAll();}catch(e){console.error(e);}return r;};
window.stShare=share;window.stResolve=resolve;window.stAsks=asks;window.stMoveAll=moveAll;
/* ===== 画面 ===== */
function cards(){document.querySelectorAll('#app .card').forEach(c=>{if(c.dataset.st)return;const b=c.querySelector('[onclick^="doHire("]');if(!b)return;c.dataset.st=1;const sid=+b.getAttribute('onclick').match(/doHire\((\d+)\)/)[1];const s=G.market.find(x=>x.sid===sid);if(!s||!(s.role==='co'||(isMg(s)&&key(s))))return;
  const R=rivals(s);if(R.length){c.classList.add('stc');const nm=c.querySelector('.nm');nm&&nm.insertAdjacentHTML('afterend','<div><span class="trk">'+(s.stOff?'声をかけた・返事は週末':'取り合い')+'</span> <span style="font-size:12px;color:#9cc3f0">'+R.map(x=>esc(hn(x.h))).join('・')+'も声をかけています</span></div>');}
  b.insertAdjacentHTML('beforebegin','<button class="btn sm" onclick="stOpen('+sid+')">'+(R.length?'取り合いのようす':'口説く')+'</button>');if(R.length)b.textContent=s.stOff?'返事待ち':'声をかける';});}
function askPanel(){if(!MP()||UI.stT!=='hire'||document.getElementById('stask'))return;const myIc=me().ic;const L=[];G.P.forEach((P,i)=>{if(i===(G.PA||0))return;if(icOf(P.h)!==myIc||myIc<0)return;(P.staff||[]).filter(s=>s.role==='co').forEach(s=>L.push({h:P.h,s}));});
 const H=G.heya[ME()];const q=H&&H.xReq&&H.xReq.b===G.bnum?H.xReq:null;
 const d=document.createElement('div');d.className='pn';d.id='stask';d.innerHTML='<h2>移籍の申し入れ<span class="sub">同じ一門のプレイヤーの部屋付き親方に</span></h2>'+(L.length?'<div class="cards">'+L.map(x=>'<div class="card" style="display:block;cursor:default"><div class="rk">'+esc(hn(x.h))+'の部屋付き親方</div><div class="nm">'+esc(x.s.n)+' <span class="mute" style="font-size:12px">'+Math.floor(x.s.age)+'歳'+(x.s.mo?'・最高位 '+esc(x.s.mo):'')+'</span></div><div class="cot">人柄 '+(x.s.hito||'?')+'・教え方 '+(x.s.tch||'?')+'</div><div class="btns" style="margin-top:6px">'+(q&&q.sid===x.s.sid?'<span class="kaku">申し入れ中</span>':'<button class="btn sm" onclick="stAsk('+x.s.sid+','+x.h+')"'+(q?' disabled':'')+'>移籍を申し入れる</button>')+'</div></div>').join('')+'</div>':'<p class="mute">同じ一門のプレイヤーの部屋に、部屋付き親方がいません。</p>')+
  '<p class="mute" style="font-size:12px">相手の部屋が「受ける」と、次の場所の前に理事会で承認されて移ります。断られたら移りません。黙って引き抜くことはできません(本物でも、部屋の移籍は師匠どうしの合意と理事会の承認が要ります)。申し入れは 1 場所に 1 回まで。</p>';
 const app=document.getElementById('app');const last=[...app.querySelectorAll(':scope>.pn,:scope>.kacc')].filter(e=>e.style.display!=='none').pop();(last||app.lastElementChild).after(d);}
function kiroku(){const H=G.heya[ME()];const t=H&&H.stori;if(!t||document.getElementById('stkr'))return;const app=document.getElementById('app');if(!app)return;const d=document.createElement('div');d.className='pn';d.id='stkr';
 d.innerHTML='<h2>部屋付き親方・マネージャーの取り合い<span class="sub">'+t.w+' 勝 '+t.l+' 敗</span></h2><table class="trtb"><tr><th>場所</th><th>親方</th><th>相手</th><th>結果</th><th>決め手</th></tr>'+t.L.map(o=>'<tr><td>'+esc(bname(o.b).replace(/^\d+年 /,''))+'</td><td>'+esc(o.n)+(o.mg?'(マネージャー)':'')+'</td><td>'+esc(o.vs)+'</td><td class="'+(o.win?'win':'lose')+'">'+(o.win?'来てくれた':'取られた')+'</td><td>'+esc(o.why)+'</td></tr>').join('')+'</table>';app.appendChild(d);}
document.head.insertAdjacentHTML('beforeend','<style id="stcss">.card.stc{outline:2px solid #5a8fd0;outline-offset:-1px}</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='staff'){cards();askPanel();}if(UI.view==='kiroku')kiroku();}catch(e){console.error(e)}return x;};
document.addEventListener('click',()=>setTimeout(()=>{try{if(UI&&UI.view==='staff')cards();}catch(e){}},30),true);
})();
