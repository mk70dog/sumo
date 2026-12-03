/* v346 二人相撲:子が部屋を選ぶとき、部屋の詳しい説明を見られる(ダルマさん「子が参加する際に部屋の詳細を確認できるようにする」)
   受け持つ部屋の一覧を、一人用の「実在の部屋を選ぶ」と同じ札(hcard)にする。数字は親の世界の今の番付から。
   札を押すと説明(師匠・力士・関取の名前・部屋頭・資金力と施設・場所・創設・歩み)が出て、「この部屋を受け持つ」で決める。
   資金力・始めのお金・施設は、実在の部屋なら一人用と同じ推定(heyaList・realFac)。独立してできた部屋などは「—」。 */
function mpHInfo(i){const h=G.heya[i];const ids=G.order.filter(id=>G.R[id].h===i);const R=ids.map(id=>G.R[id]);
 const sk=R.filter(r=>r.d<=1);const top=R.slice().sort((a,b)=>a.pos-b.pos)[0];
 let x=null;try{x=heyaList().find(y=>y.n===h.n)||null;}catch(e){}
 return {i:i,h:h,c:R.length,sk:sk,top:top,x:x};}
function mpHCard(i){const o=mpHInfo(i),h=o.h,x=o.x;
 return '<button class="hcard" onclick="mpHSheet('+i+')"><div class="t"><b>'+esc(h.n)+'</b>'+(h.ic>=0&&typeof ICR!=='undefined'&&ICR[h.ic]?'<span class="hic i'+h.ic+'">'+ICR[h.ic]+'一門</span>':'')+(x?hFr(x):'')+'</div>'+
  '<div class="s">師匠 '+(h.o2?'元・'+esc(h.o2):'—')+'</div><div class="n"><span><em>'+o.c+'</em>人</span><span>関取<em>'+o.sk.length+'</em>人</span>'+(x?hLv(x):'')+'</div>'+
  '<div class="s">部屋頭 '+(o.top?esc(o.top.n)+'('+esc(o.top.rkS||'')+')':'—')+'</div></button>';}
function mpHSheetIn(i){const o=mpHInfo(i),h=o.h,x=o.x;let fac='';
 try{if(x){const q=realFac(x.n,x.sk,x.c,x.fr,x.age);fac='稽古場 '+q.f.keiko+'・医務室 '+q.f.iryo+'・食堂 '+q.f.shoku+'・宿舎 '+q.f.shuku+' / '+(q.b==='own'?'持ち家':'借りもの')+(q.src?'(資料あり)':'(推定)');}}catch(e){}
 return '<h2>'+esc(h.n)+'部屋 '+(h.ic>=0&&typeof ICR!=='undefined'&&ICR[h.ic]?'<span class="hic i'+h.ic+'">'+ICR[h.ic]+'一門</span>':'')+(x?hLv(x).replace('margin-left:auto',''):'')+'<button class="x" onclick="heyaClose()">閉じる</button></h2>'+
 '<dl><dt>師匠</dt><dd>'+(h.o2?'元・'+esc(h.o2):'—')+(h.gen>1?'('+h.gen+' 代目)':'')+'</dd>'+
 '<dt>力士</dt><dd>'+o.c+' 人(うち関取 '+o.sk.length+' 人)</dd>'+
 '<dt>関取</dt><dd>'+(o.sk.length?o.sk.sort((a,b)=>a.pos-b.pos).map(r=>esc(r.n)+'('+esc(r.rkS||'')+')').join('・'):'いません')+'</dd>'+
 '<dt>部屋頭</dt><dd>'+(o.top?esc(o.top.n)+'('+esc(o.top.rkS||'')+')':'—')+'</dd>'+
 '<dt>資金力</dt><dd>'+(x?hFr(x)+' 始めのお金 '+man(x.money)+'(推定)':'—')+'</dd>'+
 (fac?'<dt>施設</dt><dd>'+fac+'</dd>':'')+(h.loc?'<dt>場所</dt><dd>'+esc(h.loc)+'</dd>':'')+(h.est?'<dt>創設</dt><dd>'+h.est+' 年</dd>':'')+(h.hist?'<dt>歩み</dt><dd>'+esc(h.hist)+'</dd>':'')+'</dl>'+
 '<div class="btns" style="margin-top:10px"><button class="btn main" onclick="heyaClose();mpPick('+i+')">この部屋を受け持つ</button></div>';}
/* 子の画面は数秒ごとに描き直すので、開いている説明は UI.mpHS に覚えて、描き直しても開いたままにする */
function mpHSheet(i){UI.mpHS=i;const y=window.scrollY;render();window.scrollTo(0,y);}
{const hc=heyaClose;heyaClose=function(){UI.mpHS=null;return hc.apply(this,arguments);};}
{const g1=mpGuestHTML;mpGuestHTML=function(){let h=g1.apply(this,arguments);try{if(MPG.gh<0&&!MPG.dk){const a=h.indexOf('<div class="mpsel">');if(a>=0){const b=h.indexOf('</div>',a);const seg=h.slice(a,b+6);
  const ids=[...seg.matchAll(/mpPick\((\d+)\)/g)].map(m=>+m[1]);
  const grid='<div class="hsnote">部屋を押すと詳しい説明が出ます。数字は親の世界の今の番付から。資金力・始めのお金・施設は推定です。</div><div class="hgrid mphg">'+ids.map(mpHCard).join('')+'</div>'+(()=>{const on=UI.mpHS!=null&&ids.includes(UI.mpHS);let inn='';if(on){try{inn=mpHSheetIn(UI.mpHS);}catch(e){}}return '<div id="hcover"'+(on?' class="on"':'')+' onclick="heyaClose()"></div><div id="hsheet"'+(on?' class="on"':'')+'><div class="in">'+inn+'</div></div>';})();
  h=h.slice(0,a)+grid+h.slice(b+6);}}}catch(e){console.error(e);try{sysLog('エラー','部屋選び:'+(e&&e.stack||e));}catch(z){}}return h;};}
/* 「勝負の形」の欄(明るい背景)の字が薄くて読めなかったのを濃くする */
(function(){const st=document.createElement('style');st.textContent='.mpp[style*="fff7e0"]{color:#2a1f10!important}.mpp[style*="fff7e0"] b{color:#6a3c08!important}.mpp[style*="fff7e0"] .kaku,.mpp[style*="fff7e0"] div{color:#3a2c18!important}';document.head.appendChild(st);})();
