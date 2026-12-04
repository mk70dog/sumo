/* v368 力士タブの弟子の札に小さな顔の絵(見本 scr8:縦の名札の上に顔) */
(function(){
document.head.insertAdjacentHTML('beforeend','<style id="rkcss">.rkf{display:block;width:44px;height:44px;border-radius:6px;border:1px solid #c9a24a88;background:#e9dfc8 no-repeat;background-size:240% auto;background-position:50% 4%;flex:none}'+
'.rkf.rkg{background-size:cover;background-position:50% 50%}'+
'.card .fuda.rk8{writing-mode:horizontal-tb;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:6px;padding-top:6px;align-self:stretch}'+
'.card .fuda.rk8 .nm{flex:1;display:flex;align-items:center;justify-content:center;width:100%;padding-bottom:6px}.card .fuda.rk8 .nm span{writing-mode:vertical-rl}'+
'@media (max-width:600px){.rkf{width:40px;height:40px}}</style>');
/* 顔:新弟子の札から来た弟子(r.gp)はその顔の絵、ほかは札を開いたときの全身の絵の顔のあたり */
function face(r){try{if(r&&r.gp&&typeof pzFace==='function'){const f=pzFace({r:r});if(f)return [f,1];}}catch(e){}
 try{const s=typeof piOfR==='function'?piOfR(r):null;if(s)return [s,0];}catch(e){}return null;}
function deco(){document.querySelectorAll('.card[onclick^="showR("]').forEach(c=>{if(c.querySelector('.rkf'))return;const m=(c.getAttribute('onclick')||'').match(/showR\((\d+)/);if(!m)return;const r=G.R[+m[1]];const s=face(r);if(!s)return;
 const f=c.querySelector('.fuda');if(!f)return;const t=f.textContent;f.classList.add('rk8');f.innerHTML='<span class="rkf'+(s[1]?' rkg':'')+'" style="background-image:url('+s[0]+')"></span><span class="nm"><span>'+esc(t)+'</span></span>';});}
window.rkDeco=deco;
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI&&UI.view==='rikishi')deco();}catch(e){console.error(e)}return x;};
document.addEventListener('toggle',e=>{try{if(UI&&UI.view==='rikishi'&&e.target&&e.target.tagName==='DETAILS')deco();}catch(_){}} ,true);
})();
