/* 稽古タブと予定タブを 1 つに(ダルマさん「稽古タブ 予定タブ の使い分け?」→「見本」12-04)
   MODE='tab'=稽古タブの小さいタブに 5 つ目「予定」(カレンダーをそのまま)/ MODE='strip'=「今週の稽古」の上に、この先 6 週の予定を横一列の帯で(1 年の予定は窓で)
   どちらも上の「予定」タブはなくす。 */
(function(){const MODE='__MODE__';
document.head.insertAdjacentHTML('beforeend','<style id="kccss">.kcst{margin:0 0 10px;padding:8px 10px;border:1px solid #4a3c26;border-radius:10px;background:#120e0a}'+
'.kcst .kch{display:flex;align-items:center;gap:8px;margin-bottom:6px}.kcst .kch b{color:#f3e7c9;font-size:15px}.kcst .kch small{color:#8a7a5a;font-size:12px}.kcst .kch button{margin-left:auto}'+
'.kcst .cmo{display:grid!important;grid-template-columns:repeat(7,minmax(0,1fr))!important;gap:6px}.kcst .cwk{min-height:0!important;flex-direction:column!important;padding:5px!important;font-size:12px}.kcst .cwk .btn.sm{font-size:11px;padding:3px 4px;margin-top:auto}'+
'.kcst .cwh span{display:none}.kcst .cwh b{font-size:12px}.kcst .cit{font-size:11px}.kcst .cwb{margin:3px 0}'+
'@media (max-width:760px){.kcst .cmo{grid-template-columns:repeat(4,minmax(0,1fr))!important}}</style>');
function hideNav(){document.querySelectorAll('#nav button').forEach(b=>{if(/^\s*予定/.test(b.textContent))b.style.display='none';});}
function calInner(v){const k=UI.calV;UI.calV=v;let h='';try{h=calHTML();}finally{UI.calV=k;}return h;}
window.kcYear=function(){openM('<button class="btn sm x" onclick="closeM()">閉じる</button>'+calInner('y'));};
function put(){if(UI.view==='yotei'){UI.view='keiko';UI.kTab=MODE==='tab'?'cal':'week';render();return;}
 hideNav();if(UI.view!=='keiko')return;const app=document.getElementById('app');const bar=app&&app.querySelector(':scope>.ktabs');if(!bar)return;
 if(MODE==='tab'){if(!bar.querySelector('[data-k="cal"]'))bar.insertAdjacentHTML('beforeend','<button data-k="cal" onclick="kkTabGo(\'cal\')">予定<small>先の週の予定・行事</small></button>');
  if(!app.querySelector(':scope>.kpane[data-k="cal"]')){const p=document.createElement('div');p.className='kpane';p.dataset.k='cal';p.innerHTML=calHTML();const last=[...app.querySelectorAll(':scope>.kpane')].pop();(last||bar).after(p);}
  kkTabShow();}
 else{const km=app.querySelector(':scope>.kmain');if(km&&!km.querySelector('.kcst')){const d=document.createElement('div');d.className='kcst';
   d.innerHTML='<div class="kch"><b>この先の予定</b><small>行事と入れた予定。押すと予定を入れられます</small><button class="btn sm" onclick="kcYear()">1 年の予定</button></div>'+((calInner('m').match(/<div class="cmo">[\s\S]*?<\/div><\/div><\/div>(?=<div class="hl")/)||[''])[0]);
   const h2=km.querySelector(':scope>h2');(h2||km.firstChild).after?(h2?h2.after(d):km.prepend(d)):km.prepend(d);}}}
const R0=render;render=function(){const x=R0.apply(this,arguments);try{put();}catch(e){console.error(e)}return x;};
})();
