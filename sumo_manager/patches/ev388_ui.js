/* v385 悩みごとがあっても iPad 横の部屋は 1 画面のまま。上の帯「親方の悩みごと N 件」を押すと、悩みごとを窓で開いて答える(ダルマさん「親方の悩みごとがあると部屋タブの下に色々表示されるが正常？」→ 案 →「実施」) */
(function(){
document.head.insertAdjacentHTML('beforeend','<style id="evmcss">#mbox .evmw .pn{margin:0;border:0;padding:0;background:none}#mbox .evmw .pn>h2{display:none}#mbox .evmw h2.evmh{margin:0 0 8px}#mbox .evmw .evmn{font-size:12px;opacity:.75;margin-left:8px}'+
'body.vh1 .hbevb{animation:evmp 1.6s ease-in-out infinite;cursor:pointer}@keyframes evmp{0%,100%{box-shadow:0 0 0 0 rgba(201,162,74,.0)}50%{box-shadow:0 0 0 4px rgba(201,162,74,.45)}}</style>');
const one=()=>window.matchMedia('(min-width:900px) and (max-width:1300px) and (min-height:600px)').matches;
/* 1 画面にまとめるかどうか:悩みごとがあってもまとめる(画面が大きいときだけ) */
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='home'&&G&&G.ev&&G.ev.length&&one())document.body.classList.add('vh1');}catch(e){}
 try{if(UI.evM){if(G&&G.ev&&G.ev.length&&UI.view==='home')evmOpen();else{UI.evM=0;if(document.querySelector('#mbox .evmw'))closeM();}}}catch(e){}return x;};
function evmHTML(){const L=[...document.querySelectorAll('#app .pn')].filter(p=>{const h=p.querySelector(':scope>h2');return h&&/親方の悩みごと/.test(h.textContent);});const p=L[0];if(!p)return '';
 return '<div class="evmw"><h2 class="evmh">親方の悩みごと<span class="evmn">'+G.ev.length+' 件・選ぶと次の悩みごとへ</span></h2>'+p.outerHTML+'<div class="btns" style="margin-top:10px"><button class="btn" onclick="UI.evM=0;closeM()">あとで</button></div></div>';}
function evmOpen(){const h=evmHTML();if(!h)return;openM(h);const mb=document.getElementById('mbox');if(mb)mb.scrollTop=0;}
const j0=window.evJump;window.evJump=function(){if(document.body.classList.contains('vh1')&&UI.view==='home'){UI.evM=1;evmOpen();return;}return j0&&j0.apply(this,arguments);};
})();
