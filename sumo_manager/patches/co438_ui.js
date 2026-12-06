<script>/* v435 雇う画面の部屋付き親方の札に、絵と今の名(年寄名+親方)(ダルマさん「部屋付き親方の画像と今の名を表示 サンプル」→見本 samples/co438/→「実施」)。
   上に藍の帯(部屋付き親方・どの部屋から)、左に絵(piOfS=紋付きの親方の絵。なければ架空の力士の浴衣姿)、右に今の名を大きく・元のしこ名・年齢・最高位、その下は今までどおり。
   架空の部屋で名跡がないときは、名跡の一覧(部屋の名と同じものは除く)から元のしこ名で決まる 1 つを出す(表示だけ)。iPad 横は札 2 枚分の幅。 */
(function(){
const st=document.createElement('style');st.id='co438';st.textContent='#app .card.xco{display:grid!important;grid-template-columns:96px minmax(0,1fr);padding:0!important;background:linear-gradient(180deg,#1b1712,#0f0d0a)!important;border:1px solid #c9a24a!important;box-shadow:inset 0 0 0 3px #0f0d0a,inset 0 0 0 4px #c9a24a55,0 6px 16px #000a!important;border-radius:6px!important;overflow:hidden;grid-column:span 2;max-width:none!important;width:auto!important}@media(max-width:700px){#app .card.xco{grid-column:auto}}'+
 '.xco .xhd{grid-column:1/-1;background:linear-gradient(90deg,rgb(18,32,58),rgb(28,48,84));color:#f6d77a;font:700 13px var(--min,serif);letter-spacing:.1em;padding:6px 12px;display:flex;justify-content:space-between;border-bottom:1px solid #c9a24a;margin-bottom:10px}'+
 '.xco .xhd small{color:#c8d3ea;letter-spacing:0;font-weight:400}'+
 '.xco .xpic{width:84px;height:170px;margin-left:12px;border:2px solid #c9a24a;border-radius:3px;background:#2a241c center top/cover no-repeat;box-shadow:0 3px 8px #0008}'+
 '.xco .xpic.no{display:flex;align-items:center;justify-content:center;color:#6b5f48;font-size:11px}'+
 '.xco .xrt{min-width:0;padding:0 12px 10px 0}'+
 '.xco .xnm{font:900 24px var(--min,serif);color:#f3e7c9;letter-spacing:.06em;line-height:1.2}.xco .xnm small{font-size:14px;color:#c9b88f;margin-left:2px}'+
 '.xco .xsub{font-size:12px;color:#b9ad93;margin:2px 0 6px}.xco .xsub b{color:#e9dcc0}'+
 '.xco .sks{margin:0}.xco>.btns{grid-column:1/-1;padding:0 12px 10px;margin:0!important;border-top:1px dashed #c9a24a44;padding-top:8px}';document.head.appendChild(st);
function xco(){if(!G||UI.view!=='staff')return;
 document.querySelectorAll('#app .card[data-st]').forEach(c=>{if(c.classList.contains('xco'))return;const rk=c.querySelector('.rk');if(!rk||rk.textContent.trim()!=='部屋付き親方')return;
  const b=c.querySelector('[onclick^="doHire("],[onclick^="stOpen("]');const sid=b?+b.getAttribute('onclick').match(/\d+/)[0]:null;const s=(G.market||[]).concat(G.staff||[]).find(x=>x.sid===sid);if(!s)return;
  const mo=String(s.n||'').replace(/^元・/,'');let myo=s.myo;
  if(!myo&&G.myo&&Object.keys(G.myo).length){const L=Object.keys(G.myo).filter(k=>!G.heya.some(h=>h.n===k));let h=7;for(const ch of mo)h=(h*31+ch.charCodeAt(0))>>>0;myo=L[h%L.length];}
  let img=(typeof piOfS==='function'&&piOfS(s))||'';
  if(!img&&typeof gpPic==='function'){try{const ks=['p012','p020','p031','p044','p057','p063','p075','p081'];let h=3;for(const ch of mo)h=(h*31+ch.charCodeAt(0))>>>0;img=gpPic({h:ME(),n:'　',gp:ks[h%ks.length]},'y')||'';}catch(e){}}
  const meta=(c.querySelector('.nm .mute')||{}).textContent||'';const from=s.from?s.from+'部屋から':'';
  const sks=c.querySelector('.sks');const btns=c.querySelector('.btns');
  c.innerHTML='<div class="xhd"><span>部屋付き親方</span><small>'+esc(from)+'</small></div><div class="xpic'+(img?'':' no')+'" style=\'background-image:url("'+img+'")\'>'+(img?'':'絵なし')+'</div><div class="xrt"><div class="xnm">'+esc(myo||mo)+'<small>親方</small></div><div class="xsub">元・<b>'+esc(mo)+'</b> ・ '+esc(meta)+'</div></div>';
  c.querySelector('.xrt').appendChild(sks);c.appendChild(btns);c.classList.add('xco');});
}
window.coXCO=xco;
const R0=render;render=function(){const x=R0.apply(this,arguments);try{xco();}catch(e){}return x;};
setInterval(()=>{try{xco();}catch(e){}},700);
})();
</script>
