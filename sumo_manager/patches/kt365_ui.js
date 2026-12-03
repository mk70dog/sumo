/* v362 稽古タブの小さいタブで、同じ欄がダブって見えていたのを直す(ダルマさん「稽古タブ内にタブが4つできて見やすくなったが同じ項目がダブっている」)。
   原因:v361 の並べ替えに入っていない欄(関取の申し合い相手・部屋付き親方の担当 など)が、どのタブでも出ていた。
   直し:稽古タブの見出し・タブより下にある、どのタブにも入っていない欄を振り分ける。関取の申し合い相手 → 今週の稽古(稽古を決める人の下)、
   部屋付き親方の担当 → 部屋の方針、そのほか → 今週の稽古のいちばん下。描いたすぐあとと、少しあと(あとから足される欄のため)に振り分ける。 */
function kkSweep(){const app=document.getElementById('app');if(!app)return;const tb=app.querySelector(':scope>.ktabs');if(!tb)return;
 const week=app.querySelector(':scope>.kmain>.kpane[data-k="week"]'),pol=app.querySelector(':scope>.kpane[data-k="pol"]');if(!week||!pol)return;
 const kids=[...app.children];const i0=kids.indexOf(app.querySelector(':scope>#nav')||app.querySelector(':scope>div:nth-child(2)'));
 let moved=0;
 kids.forEach((e,i)=>{if(i<=i0||e===tb||e.classList.contains('kmain')||e.classList.contains('kpane'))return;
  if(!e.matches('div.pn,details')||e.matches('.mpb,.cnx,.sbb,.mpc,.mpq,#hdr,#nav'))return;/* 欄(pn・たたみ)だけを動かす。二人相撲の帯などは動かさない */
  const t=(e.innerText||'').trim();
  if(/^部屋付き親方の担当/.test(t))pol.appendChild(e);
  else if(e.classList.contains('mshp')||/^関取の申し合い相手/.test(t)){const w=week.querySelector(':scope>.kwho');if(w)w.after(e);else week.prepend(e);}
  else{const env=week.querySelector(':scope>.kenv');if(env)env.before(e);else week.appendChild(e);}
  moved++;});
 if(moved)kkTabShow();}
{const r0=render;render=function(){const x=r0.apply(this,arguments);try{if(typeof UI!=='undefined'&&UI.view==='keiko'&&G&&!UI.title){kkSweep();setTimeout(()=>{try{if(UI.view==='keiko')kkSweep();}catch(e){}},0);}}catch(e){try{sysLog('稽古タブの振り分け',e);}catch(x){}}return x;};}
