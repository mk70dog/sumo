/* v398 弟子の取り合い(見本 tr401、ダルマさん「2人相撲の際に弟子の取り合いを面白くしたい」→ 設計案 →「実施」→ 見本 →「実施」12-05)
   ①相手の動きが見える ②本人が大事にしていること(会うたびにわかる) ③両方が勧誘したら週の終わりに本人が選ぶ(決め手つき) ④最後のひと押し(1 回) ⑤取り合いの戦績。
   一人用でも ② と ④ は使える(決まりやすさに足す)。数字は推定。 */
(function(){
const MP=()=>!!(G&&G.P&&G.P.length>1);
const key=p=>p&&p.r?(p.r.amaId!=null?'a'+p.r.amaId:'r'+p.r.id):null;
function hs(s){let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h;}
const WANT=[['hito','親方の人柄'],['seki','関取が多い'],['ken','同じ県の兄弟子'],['sch','学校の先輩'],['kib','稽古の厳しさ']];
const wantOf=p=>WANT[hs(key(p)||p.cid)%5][0];window.trWant=wantOf;
const wName=k=>(WANT.find(x=>x[0]===k)||['',''])[1];
const nVis=p=>(p.vlog||[]).filter(v=>!v.first).length;
const pref=s=>String(s||'').replace(/(都|府|県)$/,'');
/* 他のプレイヤーの同じ候補 */
function rivals(p){if(!MP())return [];const k=key(p);const a=G.PA||0;const out=[];G.P.forEach((P,i)=>{if(i===a)return;const q=(P.pros||[]).find(x=>key(x)===k);if(q)out.push({i,h:P.h,q});});return out;}
window.trRivals=rivals;
const hn=h=>G.heya[h]?G.heya[h].n+'部屋':'ほかの部屋';
/* 本人の大事なことに今の部屋が合うか(0〜1) */
function match(p,k){k=k||wantOf(p);const o=own();
 if(k==='hito')return Math.min(1,Math.max(0,((G.jin==null?50:G.jin)-30)/50)*.6+((p.visOyN||(p.vlog||[]).some(v=>v.who==='親方'))?.4:0));
 if(k==='seki')return Math.min(1,o.filter(r=>r.d<=1).length/3);
 if(k==='ken')return o.some(r=>pref(r.home)===pref(p.r.home))?1:0;
 if(k==='sch')return o.some(r=>r.schFrom&&r.schFrom===p.sch)?1:0;
 if(k==='kib'){const n=o.length||1;return Math.min(1,o.filter(r=>r.sh==='厳').length/n*2+.2);}return 0;}
const mk=v=>v>=.66?'◎':v>=.33?'○':'△';
/* ひと押し */
const PUSH={oy:{n:'親方が直接頼む',d:'人柄の子に強い・親方が 1 週部屋を空ける',w:'hito'},kou:{n:'後援会の口添え',d:'30 万円・関取が多い子に強い',w:'seki',c:30},sch:{n:'同じ学校・同じ県の弟子から',d:'先輩・同郷の子に強い',w:'sch'}};
function pushOK(p,t){if(p.trPush)return '使いました';if(t==='kou'&&G.money<30)return '資金が足りません';if(t==='sch'&&!own().some(r=>(r.schFrom&&r.schFrom===p.sch)||pref(r.home)===pref(p.r.home)))return '同じ学校・同じ県の弟子がいません';if(G.phase==='basho')return '本場所の最中です';return '';}
window.trPush=function(cid,t){const p=G.pros.find(x=>x.cid===cid);if(!p)return;const ng=pushOK(p,t);if(ng){alertM('最後のひと押し',ng);return;}
 p.trPush=t;if(t==='kou')G.money-=30;if(t==='oy'){G.tmp.away=(G.tmp.away||0)+1;}
 const L={oy:'親方が'+p.n+'の家を訪ね、「うちに来てほしい」と頭を下げました。',kou:'後援会の方が、'+p.n+'の家族に部屋のことを話してくれました。',sch:'同じ学校・同じ県の弟子が、'+p.n+'に声をかけてくれました。'};
 save();render();alertM('最後のひと押し',L[t]);};
const pushV=p=>{if(!p.trPush)return 0;const P=PUSH[p.trPush];const w=wantOf(p);return .12+((P.w===w)||(p.trPush==='sch'&&w==='ken')?.15:0);};
/* 一人用でも:大事なことが合う・ひと押しで決まりやすく */
const ob=offerBonus;offerBonus=function(p){let b=ob.apply(this,arguments);try{if(p&&p.r)b+=match(p)*.06+pushV(p)*.5;}catch(e){}return b;};
/* 決め手の点数 */
function score(p){const nj=typeof njOf==='function'?njOf(p):0;const lv=(p.trOff&&p.trOff.lv)||0;const F=typeof oyFame==='function'?oyFame()[0]:1;
 return {nj:.35*Math.min(1,nj/8),lv:.15*lv/2,fame:.15*Math.min(1,Math.max(0,F-1)*2),want:.3*match(p),push:pushV(p),luck:.1*Math.random()};}
const FN={nj:'なじみ',lv:'支度金',fame:'親方の名声',want:'大事にしていること',push:'最後のひと押し'};
function reason(k,p){const w=wName(wantOf(p));return {nj:'何度も通ってくれたこと',lv:'支度金の条件',fame:'親方の名声',want:w,push:PUSH[p.trPush]?PUSH[p.trPush].n:'最後のひと押し'}[k];}
const SAYK={nj:['家族は「何度も足を運んでくださった」と話していました','本人は「いちばん話しやすかった」と言っていました'],lv:['家族は「条件をよく考えてくださった」と話していました'],fame:['本人は「あの親方のもとで稽古したい」と言っていました'],
 want:{hito:['家族は「親方が信頼できる人だと思った」と話していました'],seki:['本人は「関取の胸を借りたい」と言っていました'],ken:['本人は「同じ県の兄弟子がいて心強い」と言っていました'],sch:['本人は「学校の先輩がいるので安心です」と言っていました'],kib:['本人は「厳しい部屋で強くなりたい」と言っていました']},
 push:['家族は「最後のひと言で決めました」と話していました']};
const pk=a=>a[Math.floor(Math.random()*a.length)];
/* 勧誘:二人相撲で相手も持っている候補は、週の終わりに返事 */
const op=offerPros;offerPros=function(cid,lv){const p=G.pros.find(x=>x.cid===cid);
 if(window._trGo||!p||!MP()||!rivals(p).length)return op.apply(this,arguments);
 if(G.phase==='basho')return '本場所の最中は勧誘できません。';if(p.trOff)return '勧誘の返事を待っています。返事はこの週の終わりに出ます。';
 const c=offerCost(p,lv);if(G.money<c)return '支度金 '+man(c)+' が足りません。';if(ownAll().length>=cap())return '宿舎がいっぱいです。';
 p.trOff={lv:lv,wk:vWk()};const R=rivals(p);return p.n+'に入門をお願いしました。'+R.map(x=>hn(x.h)).join('・')+'も声をかけています。返事はこの週の終わりに出ます。';};
const of=offerP;offerP=function(p){if(window._trForce&&p&&p.cid===window._trForce)return 1;return of.apply(this,arguments);};
function rec(h,o){const H=G.heya[h];if(!H)return;H.tori=H.tori||{w:0,l:0,L:[]};if(o.win)H.tori.w++;else H.tori.l++;H.tori.L.unshift(o);if(H.tori.L.length>30)H.tori.L.length=30;(H.trMsg=H.trMsg||[]).push(o);}
/* 週の終わり:返事 */
function resolve(){if(!MP())return;const seen=new Set();const a0=G.PA||0;
 const all=[];forP(i=>{(G.pros||[]).forEach(p=>{if(p.trOff)all.push({i,h:G.P[i].h,cid:p.cid,k:key(p)});});});
 all.forEach(x=>{if(seen.has(x.k))return;seen.add(x.k);const O=all.filter(y=>y.k===x.k);
  if(O.length===1){inP(x.h,()=>{const p=G.pros.find(q=>q.cid===x.cid);if(!p)return;const lv=p.trOff.lv;delete p.trOff;window._trGo=1;let m='';try{m=offerPros(x.cid,lv);}finally{window._trGo=0;}if(m!=='OK'&&m)addNews(p.n+'の返事:'+m);});return;}
  /* 取り合い */
  const S=O.map(y=>inP(y.h,()=>{const p=G.pros.find(q=>q.cid===y.cid);if(!p)return null;const s=score(p);const t=Object.values(s).reduce((a,b)=>a+b,0);return {y,p,s,t,lv:p.trOff.lv,push:p.trPush||'',m:match(p),nj:typeof njLv==='function'?njLv(p):0,name:p.n,want:wantOf(p)};})).filter(Boolean);
  if(S.length<2)return;S.sort((a,b)=>b.t-a.t);const W=S[0],L=S[1];
  let bk='nj',bd=-9;['nj','lv','fame','want','push'].forEach(k=>{const d=W.s[k]-L.s[k];if(d>bd){bd=d;bk=k;}});
  const why=reason(bk,W.p);const sayA=bk==='want'?SAYK.want[W.want]:SAYK[bk];const say=pk(sayA);
  const LV=['まだ','顔見知り','通って少し','打ち解けた'];
  const tbl=S.map(z=>({h:z.y.h,n:hn(z.y.h),nj:LV[z.nj],lv:z.lv,m:mk(z.m),push:z.push?PUSH[z.push].n:'なし'}));
  /* 勝った部屋で入門(必ず決まる) */
  let ok='';inP(W.y.h,()=>{const p=G.pros.find(q=>q.cid===W.y.cid);if(!p)return;delete p.trOff;window._trGo=1;window._trForce=p.cid;try{ok=offerPros(p.cid,W.lv);}finally{window._trGo=0;window._trForce=null;}});
  inP(L.y.h,()=>{const p=G.pros.find(q=>q.cid===L.y.cid);if(p)delete p.trOff;});
  const base={n:W.name,b:G.bnum,win:0,winH:W.y.h,why:why,say:say,want:wName(W.want),tbl:tbl,ok:ok==='OK'};
  rec(W.y.h,Object.assign({},base,{win:1,vs:hn(L.y.h)}));rec(L.y.h,Object.assign({},base,{win:0,vs:hn(W.y.h)}));
  inP(W.y.h,()=>addNews('取り合いの末、'+W.name+'が'+hn(W.y.h)+'を選びました(決め手:'+why+')。'));
  inP(L.y.h,()=>addNews(W.name+'は'+hn(W.y.h)+'を選びました。決め手は「'+why+'」だったようです。'));});
 if((G.PA||0)!==a0)pUse(a0);}
/* 相手が会いに行ったら知らせる */
function watch(){if(!MP())return;forP(()=>{(G.pros||[]).forEach(p=>{const R=rivals(p);if(!R.length)return;const c=R.reduce((t,x)=>t+nVis(x.q),0);if(c>(p.trRv||0)){const x=R[0];const lw=(x.q.vlog||[]).slice(-1)[0];addNews(hn(x.h)+'の'+(lw&&lw.who==='親方'?'親方':'人')+'が、'+p.n+'に会いに行ったそうです。');}p.trRv=c;});});}
const dw=doWeek;doWeek=function(){try{resolve();}catch(e){console.error(e);}const x=dw.apply(this,arguments);try{watch();}catch(e){console.error(e);}return x;};
window.trResolve=resolve;
/* ========== 画面 ========== */
function pOfCard(c){const nx=c.nextElementSibling;const b=nx&&nx.querySelector('[onclick*="ckTog"]');if(b){const m=b.getAttribute('onclick').match(/ckTog\('([^']+)'\)/);if(m)return G.pros.find(x=>x.cid===m[1]);}const nm=(c.querySelector('.t b')||{}).textContent;return G.pros.find(x=>x.n===nm);}
const seg=(l,cls)=>[1,2,3].map(k=>'<i class="'+(k<=l?cls:'')+'"></i>').join('');
const LVN=['まだ','顔見知り','通って少し','打ち解けた'];
function cards(){document.querySelectorAll('.nl.ncg>.nr.nc').forEach(c=>{if(c.dataset.tr)return;c.dataset.tr=1;const p=pOfCard(c);if(!p)return;const R=rivals(p);
  const t=c.querySelector('.t b');if(p.trOff&&t)t.insertAdjacentHTML('afterend','<span class="trk">勧誘中・返事は週末</span>');else if(R.length&&t)t.insertAdjacentHTML('afterend','<span class="trk">取り合い</span>');
  if(R.length){const x=R[0];const l=typeof njLv==='function'?njLv(x.q):0;const row=c.querySelector('.njr')||c.querySelector('.row');const h='<div class="row trr"><span>取り合い</span><div class="sg">'+seg(l,'on')+'</div><em>'+esc(hn(x.h))+'</em></div>';row?row.insertAdjacentHTML('afterend',h):0;}});}
function boxHTML(p){const R=rivals(p);const n=nVis(p);const w=wantOf(p);let h='';
 if(R.length){const me_=typeof njLv==='function'?njLv(p):0;h+='<div class="trbox"><h4>取り合い:'+R.map(x=>esc(hn(x.h))).join('・')+'も通っています</h4>'+
  '<div class="trvs"><b>'+esc(hn(ME()))+'</b><span class="sg">'+seg(me_,'me')+'</span>なじみ '+LVN[me_]+'・会った '+n+' 回'+(p.trOff?'・<b style="color:#9cc3f0">勧誘中</b>':'')+'</div>'+
  R.map(x=>{const l=typeof njLv==='function'?njLv(x.q):0;const oy=(x.q.vlog||[]).filter(v=>v.who==='親方').length;return '<div class="trvs"><b>'+esc(hn(x.h))+'</b><span class="sg">'+seg(l,'rv')+'</span>なじみ '+LVN[l]+(oy?'・親方が '+oy+' 回':'')+(x.q.trOff?'・<b style="color:#9cc3f0">勧誘中</b>':'')+'</div>';}).join('')+
  '<div class="mute" style="font-size:12px">両方が勧誘したら、その週の終わりに本人が選びます。</div></div>';}
 const alt=WANT[(WANT.findIndex(x=>x[0]===w)+1+hs(p.cid)%4)%5][0];
 h+='<div class="trbox"><h4>本人が大事にしていること</h4><div class="trw">'+WANT.map(x=>'<span class="'+(n>=2&&x[0]===w?'on':n===1&&(x[0]===w||x[0]===alt)?'mb':'')+'">'+x[1]+(n>=2&&x[0]===w?' '+mk(match(p)):'')+'</span>').join('')+'</div>'+
  '<div class="mute" style="font-size:12px;margin-top:4px">'+(n===0?'会いに行くとわかってきます。':n===1?'2 つにしぼれました(点線)。もう一度会うとはっきりします。':'◎○△ は、いまの部屋が合っているか。')+'</div></div>';
 h+='<div class="trbox"><h4>最後のひと押し(この子に 1 回だけ'+(MP()?'・相手には見えません':'')+')</h4>'+(p.trPush?'<div style="font-size:13px">使いました:'+PUSH[p.trPush].n+'</div>':'<div class="trp">'+Object.keys(PUSH).map(t=>{const ng=pushOK(p,t);return '<button class="'+(ng?'no':'')+'" onclick="trPush(\''+p.cid+'\',\''+t+'\')">'+PUSH[t].n+'<small>'+(ng||PUSH[t].d)+'</small></button>';}).join('')+'</div>')+'</div>';
 return h;}
function boxes(){document.querySelectorAll('.nopen .card .info, #nspop .info').forEach(info=>{if(info.querySelector('.trbox'))return;const b=info.querySelector('[onclick*="ckTog"]');const m=b&&b.getAttribute('onclick').match(/ckTog\('([^']+)'\)/);const p=m&&G.pros.find(x=>x.cid===m[1]);if(!p)return;
  const at=info.querySelector('.ckrow');const d=document.createElement('div');d.className='trwrap';d.innerHTML=boxHTML(p);at?at.after(d):info.prepend(d);});}
function resultHTML(o){const T=o.tbl||[];return '<div class="trres"><h2>取り合いの結果</h2><div class="who"><span class="w">'+esc(o.n)+'</span><span>は <b style="color:#f3c64a;font-size:18px">'+esc(hn(o.winH))+'</b> を選びました</span></div>'+
 '<div class="kime">決め手は「'+esc(o.why)+'」。'+esc(o.say)+'。</div>'+(o.ok?'':'<div class="mute" style="font-size:12px">(ただし入門の手続きでつまずき、入門は見送りになりました)</div>')+
 '<table class="trtb"><tr><th></th>'+T.map(z=>'<th>'+esc(z.n)+'</th>').join('')+'</tr><tr><td>なじみ</td>'+T.map(z=>'<td>'+z.nj+'</td>').join('')+'</tr><tr><td>支度金の条件</td>'+T.map(z=>'<td>'+['ふつう','手厚く','最高'][z.lv]+'</td>').join('')+'</tr><tr><td>本人の大事なこと('+esc(o.want)+')</td>'+T.map(z=>'<td>'+z.m+'</td>').join('')+'</tr><tr><td>最後のひと押し</td>'+T.map(z=>'<td>'+esc(z.push)+'</td>').join('')+'</tr></table>'+
 (function(){const H=G.heya[ME()];const t=H&&H.tori;return t?'<p class="mute" style="font-size:12px;margin-top:8px">取り合いの戦績:'+esc(hn(ME()))+' '+t.w+' 勝 '+t.l+' 敗(記録タブに残ります)</p>':'';})()+'<div class="btns"><button class="btn main" onclick="closeM()">OK</button></div></div>';}
function popup(){const H=G.heya[ME()];if(!H||!H.trMsg||!H.trMsg.length)return;if(document.getElementById('mdl').classList.contains('on'))return;const o=H.trMsg.shift();openM(resultHTML(o));}
function kiroku(){const H=G.heya[ME()];const t=H&&H.tori;if(!t||document.getElementById('trkr'))return;const app=document.getElementById('app');if(!app)return;
 const d=document.createElement('div');d.className='pn';d.id='trkr';d.innerHTML='<h2>新弟子の取り合い<span class="sub">'+t.w+' 勝 '+t.l+' 敗</span></h2><table class="trtb"><tr><th>場所</th><th>候補</th><th>相手</th><th>結果</th><th>決め手</th><th>今</th></tr>'+t.L.map(o=>{const r=Object.values(G.R).find(x=>x&&x.h===o.winH&&x.join===o.b&&x.ep0!=null&&(x.nm0===o.n));return '<tr><td>'+esc(bname(o.b).replace(/^\d+年 /,''))+'</td><td>'+esc(o.n)+'</td><td>'+esc(o.vs)+'</td><td class="'+(o.win?'win':'lose')+'">'+(o.win?'取った':'取られた')+'</td><td>'+esc(o.why)+'</td><td>'+(r?esc(r.n)+'・'+esc(r.rk||''):'')+'</td></tr>';}).join('')+'</table>';app.appendChild(d);}
/* 入門した子に学校と元の名前を残す(先輩の判定・戦績の「今」) */
const op2=offerPros;offerPros=function(cid){const p=G.pros.find(x=>x.cid===cid);const r=p&&p.r;const m=op2.apply(this,arguments);try{if(m==='OK'&&r){r.schFrom=p.sch||r.schFrom;r.nm0=p.n;}}catch(e){}return m;};
document.head.insertAdjacentHTML('beforeend','<style id="trcss">.trr .sg{display:flex;gap:3px;flex:1;max-width:88px}.trr .sg i{flex:1;height:7px;border-radius:2px;background:#2a2218}.trr .sg i.on{background:#5a8fd0}.trr em{color:#9cc3f0!important;font-style:normal;font-weight:700}'+
'.trk{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:8px;background:#1d3a5a;color:#cfe3ff;font-size:11px;font-weight:700;vertical-align:middle}'+
'.trbox{margin:8px 0;padding:10px 12px;border:1px solid #3a4f6a;border-radius:10px;background:#0f1620}.trbox h4{margin:0 0 6px;font-size:14px;color:#9cc3f0}'+
'.trw{display:flex;gap:6px;flex-wrap:wrap}.trw span{padding:3px 9px;border-radius:12px;border:1px solid #4a5a70;color:#8a9ab0;font-size:13px}.trw span.on{background:#c9a24a;color:#1d1a16;border-color:#c9a24a;font-weight:700}.trw span.mb{border-style:dashed;color:#cbd8e8}'+
'.trp{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:6px;margin-top:6px}.trp button{background:#1a2330;color:#eadfc8;border:1px solid #4a5a70;border-radius:8px;padding:8px 6px;font-size:13px;text-align:left;cursor:pointer}.trp button small{display:block;color:#8a9ab0;font-size:11px;margin-top:2px}.trp button.no{opacity:.45}'+
'.trvs{display:flex;align-items:center;gap:10px;margin:6px 0;font-size:13px;flex-wrap:wrap}.trvs>b{min-width:70px}.trvs .sg{display:flex;gap:3px;width:70px}.trvs .sg i{flex:1;height:7px;border-radius:2px;background:#2a2218}.trvs .sg i.me{background:#d06a4a}.trvs .sg i.rv{background:#5a8fd0}'+
'.trres h2{font-size:19px}.trres .who{display:flex;gap:12px;align-items:center;margin:8px 0;flex-wrap:wrap}.trres .who .w{font:900 26px serif;color:#f3c64a}'+
'.trtb{width:100%;border-collapse:collapse;font-size:13px;margin-top:8px}.trtb td,.trtb th{border-bottom:1px solid #3a2f20;padding:5px 6px;text-align:left}.trtb th{color:#8a7a5a;font-weight:400}.trtb .win{color:#f3c64a;font-weight:700}.trtb .lose{color:#8a7a5a}'+
'.kime{margin-top:8px;padding:8px 12px;border-left:3px solid #c9a24a;background:#1f1810;font-size:14px}</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='scout'){cards();boxes();}if(UI.view==='kiroku')kiroku();popup();}catch(e){console.error(e)}return x;};
/* 札を開いたとき(描き直しなしで開く場合) */
document.addEventListener('click',()=>setTimeout(()=>{try{if(UI&&UI.view==='scout')boxes();}catch(e){}},30),true);
})();
