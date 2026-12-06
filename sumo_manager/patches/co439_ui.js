<script>/* v436 「部屋付き親方」タブ(雇っている親方)の札も v435 と同じ形に(ダルマさん「実施」)。
   上に藍の帯(部屋付き親方・年寄名)、左に絵 84×170、右に今の名(年寄名+親方)を大きく・元のしこ名・年齢・最高位、その下に指導の数字と「契約を終える」。
   稽古の担当・人物とつながり・研修はその下に今までどおり。名跡がない架空の親方は v435 と同じく名跡の一覧から決まる 1 つを表示だけ。 */
(function(){
const st=document.createElement('style');st.id='co439';st.textContent=
 '#app .stp.xcp{padding:0!important;background:linear-gradient(180deg,#1b1712,#0f0d0a)!important;border:1px solid #c9a24a!important;box-shadow:inset 0 0 0 3px #0f0d0a,inset 0 0 0 4px #c9a24a55,0 6px 16px #000a!important;border-radius:6px!important;overflow:hidden}'+
 '.xcp>.xhd{background:linear-gradient(90deg,rgb(18,32,58),rgb(28,48,84));color:#f6d77a;font:700 13px var(--min,serif);letter-spacing:.1em;padding:6px 12px;display:flex;justify-content:space-between;border-bottom:1px solid #c9a24a}'+
 '.xcp>.xhd small{color:#c8d3ea;letter-spacing:0;font-weight:400}'+
 '#app .xcp>.stf{display:grid!important;grid-template-columns:96px minmax(0,1fr);column-gap:8px;padding:10px 12px 8px 0!important;margin:0!important}'+
 '.xcp .xpic{grid-row:1/span 3;width:84px;height:170px;margin-left:12px;border:2px solid #c9a24a;border-radius:3px;background:#2a241c center top/cover no-repeat;box-shadow:0 3px 8px #0008}'+
 '.xcp .xnm{font:900 24px var(--min,serif);color:#f3e7c9;letter-spacing:.06em;line-height:1.2}.xcp .xnm small{font-size:14px;color:#c9b88f;margin-left:2px}'+
 '.xcp .xsub{font-size:12px;color:#b9ad93;margin:2px 0 6px}.xcp .xsub b{color:#e9dcc0}'+
 '.xcp>.stf>.btns{grid-column:2;margin-top:6px}'+
 '.xcp>.stco,.xcp>details,.xcp>.stken{margin-left:12px!important;margin-right:12px!important}.xcp>.stken{margin-bottom:10px!important}';
document.head.appendChild(st);
function nameOf(s,mo){let myo=s.myo;if(!myo&&G.myo&&Object.keys(G.myo).length){const L=Object.keys(G.myo).filter(k=>!G.heya.some(h=>h.n===k));let h=7;for(const ch of mo)h=(h*31+ch.charCodeAt(0))>>>0;myo=L[h%L.length];}return myo||mo;}
function picOf(s,mo){let img=(typeof piOfS==='function'&&piOfS(s))||'';if(!img&&typeof gpPic==='function'){try{const ks=['p012','p020','p031','p044','p057','p063','p075','p081'];let h=3;for(const ch of mo)h=(h*31+ch.charCodeAt(0))>>>0;img=gpPic({h:ME(),n:'　',gp:ks[h%ks.length]},'y')||'';}catch(e){}}return img;}
function xcp(){if(!G||UI.view!=='staff')return;
 document.querySelectorAll('#app .stp:not(.xcp)').forEach(p=>{try{const f=p.querySelector(':scope>.stf');const b=f&&f.querySelector('[onclick^="askFire("]');if(!b)return;
  const sid=+b.getAttribute('onclick').match(/\d+/)[0];const s=(G.staff||[]).find(x=>x.sid===sid);if(!s||s.role!=='co')return;
  const mo=String(s.n||'').replace(/^元・/,'');const myo=nameOf(s,mo);const img=picOf(s,mo);
  const top=f.firstElementChild;let meta=((top&&top.querySelector('.mute'))||{}).textContent||'';meta=meta.replace(/・?年寄\s*\S+/,'');
  const sks=f.querySelector('.sks'),bt=f.querySelector(':scope>.btns');
  f.innerHTML='<div class="xpic" style=\'background-image:url("'+img+'")\'></div><div><div class="xnm">'+esc(myo)+'<small>親方</small></div><div class="xsub">元・<b>'+esc(mo)+'</b> ・ '+esc(meta)+'</div></div>';
  if(sks)f.appendChild(sks);if(bt)f.appendChild(bt);
  p.insertAdjacentHTML('afterbegin','<div class="xhd"><span>部屋付き親方</span><small>'+(s.myo?'年寄 '+esc(s.myo):'')+'</small></div>');
  p.classList.add('xcp');}catch(e){}});}
window.coXCP=xcp;
const R0=render;render=function(){const x=R0.apply(this,arguments);try{xcp();}catch(e){}return x;};
setInterval(()=>{try{xcp();}catch(e){}},700);
})();
</script>
