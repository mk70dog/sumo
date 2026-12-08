/* v475 場所ごとの伸び(ダルマさん「1 週の伸びが小さい」→ 見本 kb1〜kb3 →「A」)。
 「第 N 週の伸び」の窓に切りかえ「この週|この場所」。この場所=前の本場所のあとからの稽古の週の合計(G.kbA)。
 先場所の合計(G.kbP)と比べて ↑↓。疲れは週の平均、けがは休んだ週の数。v474 の週の伸びが 0.1 単位に丸められて「+0.0」ばかりだったのも直す。 */
(function(){
 const PH=['str','exp','end','rec','kos'],TE=['tac','tsk','mae','mig','hid','yor','nag','hik','ash','tgw'],MI=['tos','rei','sho','ken','gam','pro'];
 const CATS=[['体力',PH],['技術',TE],['柔軟性',['flx']],['心',MI]];
 const snap=()=>{const o={};ownAll().forEach(r=>{o[r.id]={a:Object.assign({},r.a||{}),menu:r.menu,it:r.it};});return o;};
 const tot=x=>CATS.reduce((t,[n])=>t+(x.d[n]||0),0);
 const dw0=doWeek;doWeek=function(){let S=null,bn=G&&G.bnum;try{if(G&&G.phase==='train')S=snap();}catch(e){}
  const res=dw0.apply(this,arguments);
  try{if(S){
    if(!G.kbA||G.kbA.bn!==bn){if(G.kbA&&G.kbA.n){const P={};Object.keys(G.kbA.r).forEach(id=>{P[id]=tot(G.kbA.r[id]);});G.kbP={bn:G.kbA.bn,t:P};}G.kbA={bn:bn,n:0,r:{}};}
    const A=G.kbA;A.n++;const raw={};
    ownAll().forEach(r=>{const s=S[r.id];if(!s||!r.a)return;const d={};CATS.forEach(([n,K])=>{d[n]=Math.round(K.reduce((t,k)=>t+((r.a[k]||0)-(s.a[k]||0)),0)*1000)/1000;});raw[r.id]=d;
     const e=A.r[r.id]||(A.r[r.id]={d:{体力:0,技術:0,柔軟性:0,心:0},fs:0,n:0,inj:0,m:{}});
     CATS.forEach(([n])=>{e.d[n]=Math.round((e.d[n]+d[n])*1000)/1000;});e.fs+=r.fat||0;e.n++;if(r.inj&&r.inj.s>=2)e.inj++;
     if(s.menu){const k=s.menu+'|'+(s.it==null?1:s.it);e.m[k]=(e.m[k]||0)+1;}});
    /* v474 の週の表は 0.1 に丸めていたので、丸めない値に置きかえる */
    if(G.wkG&&G.wkG.rows)G.wkG.rows.forEach(x=>{if(raw[x.id])x.d=raw[x.id];});}}catch(e){console.error(e);}
  return res;};
 const f2=v=>(v>=0?'+':'')+v.toFixed(2),cl=v=>v>=.3?'up':v<=0?'mu':'';
 const mainM=e=>{let b=null,c=0;Object.keys(e.m||{}).forEach(k=>{if(e.m[k]>c){c=e.m[k];b=k;}});if(!b)return '—';const [m,it]=b.split('|');return (MENU[m]?MENU[m].n.replace(/\(.*\)/,''):m)+(INT[+it]?'・'+INT[+it].n:'');};
 const bn=b=>{try{return BASHO[((b-1)%6+6)%6]+'場所';}catch(e){return '';}};
 function bashoHTML(){const A=G.kbA;if(!A||!A.n||A.bn!==G.bnum)return '<div class="kvn">本場所のあとの稽古がまだありません。週を進めると、ここに合計が出ます。</div>';
  const P=G.kbP&&G.kbP.t||{};const ids=Object.keys(A.r).filter(id=>G.R[id]&&!G.R[id].ret);
  if(!ids.length)return '';
  let best=null,worst=null;const old=[];
  const rows=ids.map(id=>{const r=G.R[id],e=A.r[id],t=tot(e),pt=P[id];if(!best||t>best[1])best=[r.n,t];if(t<0&&(r.age||0)>=32)old.push(r.n);
   const fa=Math.round(e.fs/Math.max(1,e.n));if(fa>=70||e.inj)if(!worst||t<worst[1])worst=[r.n,t,fa,e.inj];
   const ar=pt==null?'':t>pt+.05?' <span class="up">↑</span>':t<pt-.05?' <span class="dn">↓</span>':' <span class="mu">→</span>';
   return '<tr><td><b class="nm" onclick="showR('+id+')">'+esc(r.n)+'</b> <small>'+esc(r.rkS||'')+'</small><br><small>'+esc(mainM(e))+'</small></td>'+
    CATS.map(([n])=>'<td class="'+cl(e.d[n])+'">'+f2(e.d[n])+'</td>').join('')+
    '<td><b class="'+cl(t>=.5?.3:t)+'">'+f2(t)+'</b>'+ar+'<br><small>'+(pt==null?'先場所 —':'先場所 '+f2(pt))+'</small></td>'+
    '<td class="'+(fa>=70?'dn':'')+'">'+fa+(e.inj?'<br><small class="dn">けが '+e.inj+' 週</small>':'')+'</td></tr>';});
  const from=bn(G.bnum-1),to=bn(G.bnum);
  return '<div class="kvn">'+(from?esc(from)+'のあとから':'本場所のあとから')+(to?esc(to)+'に向けて':'')+'の稽古 '+A.n+' 週の合計。疲れは週の平均。↑↓=先場所(同じ週数とはかぎらない)と比べて。</div>'+
   '<div class="kvtw"><table><tr><th>力士・主な稽古</th>'+CATS.map(c=>'<th>'+c[0]+'</th>').join('')+'<th>合計</th><th>疲れ</th></tr>'+rows.join('')+'</table></div>'+
   '<div class="kvn">'+(best&&best[1]>0?'いちばん伸びたのは <b class="up">'+esc(best[0])+'(合計 '+f2(best[1])+')</b>。':'')+
   (worst?esc(worst[0])+'は'+(worst[2]>=70?'疲れすぎ':'')+(worst[2]>=70&&worst[3]?'と':'')+(worst[3]?'けが '+worst[3]+' 週':'')+'で、伸びが鈍っています。':'')+(old.length?esc(old.join('・'))+'は年齢で力が落ちてくる時期です。':'')+'</div>';}
 /* 金色のしきい:週の表は 0.1 以上、場所の表は 0.3 以上(合計は 0.5 以上) */
 window.kbMode=function(m){UI.kbM=m;render();};
 const rd0=render;render=function(){const x=rd0.apply(this,arguments);try{if(UI.view==='keiko'&&G&&G.phase==='train'){const app=document.getElementById('app');
   let g=app.querySelector('.kvg');const A=G.kbA;const hasB=A&&A.n&&A.bn===G.bnum;
   if(!g&&hasB){const km=app.querySelector('.pn.kmain');if(km){km.insertAdjacentHTML('beforebegin','<details class="pn kvg" open><summary><b></b><span class="sub"></span></summary></details>');g=app.querySelector('.kvg');UI.kbM='b';}}
   if(g&&!g.querySelector('.kbsw')){const M=UI.kbM==='b'||!G.wkG?'b':'w';const sm=g.querySelector('summary');
    sm.insertAdjacentHTML('afterend','<div class="kbsw"><button class="'+(M==='w'?'on':'')+'" onclick="kbMode(\'w\')">この週</button><button class="'+(M==='b'?'on':'')+'" onclick="kbMode(\'b\')">この場所</button></div>');
    if(M==='b'){sm.querySelector('b').textContent=(bn(G.bnum-1)?bn(G.bnum-1)+'から':'')+(bn(G.bnum)?bn(G.bnum)+'まで':'')+'の伸び('+(hasB?A.n:0)+' 週)';
     sm.querySelector('.sub').textContent='数字は 1〜20 の力の伸び(合計)。金色=大きく伸びた・赤=疲れすぎ/けが';
     g.querySelectorAll(':scope>.kvtw,:scope>.kvn').forEach(e=>e.remove());g.insertAdjacentHTML('beforeend','<div class="kbb">'+bashoHTML()+'</div>');}}}}catch(e){console.error(e);}return x;};
 document.head.insertAdjacentHTML('beforeend','<style>.kbsw{display:inline-flex;border:1px solid rgba(201,162,74,.45);border-radius:8px;overflow:hidden;margin:8px 0 2px}.kbsw button{background:none;border:0;color:inherit;padding:6px 16px;font-size:14px;cursor:pointer}.kbsw button.on{background:#1d2a44;color:#cfe3ff;font-weight:700}.kbb .kvn b.up{color:#f2d27a}.kbb td small{opacity:.6}.kbb td:first-child{white-space:normal;min-width:120px}</style>');
})();
