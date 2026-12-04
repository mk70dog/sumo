/* 新弟子タブ:札を押すと、くわしい中身を札の下に広げるのをやめ、ポップアップ(窓)で開く(ダルマさん「ポップアップで開く閉じるに変更」12-04)
   窓の中のボタン(会いに行く・勧誘・チェック)を押すと画面が作り直されるので、そのたびに同じ候補の中身を入れ直す。
   閉じる:右上の「閉じる」・窓の外・Esc。 */
(function(){
document.head.insertAdjacentHTML('beforeend','<style id="npcss">.nl.ncg>.nopen{display:none!important}'+
'#nspop{position:fixed;inset:0;z-index:55;background:rgba(0,0,0,.62);display:none;align-items:flex-start;justify-content:center;padding:4vh 10px;overflow:auto}#nspop.on{display:flex}'+
'#nspop .npb{position:relative;width:min(860px,100%);background:#1b140d;border:1px solid #c9a24a;border-radius:12px;padding:46px 12px 12px;box-shadow:0 10px 40px #000c}'+
'#nspop .npx{position:absolute;top:8px;right:10px}#nspop .npb>.nopen{display:block!important}#nspop .nopen>.card{margin:0!important}'+
'#nspop .nph{position:absolute;top:12px;left:14px;font:700 15px sans-serif;color:#f3c64a}'+
'body.nsp-on{overflow:hidden}</style>');
const pop=document.createElement('div');pop.id='nspop';pop.innerHTML='<div class="npb"><span class="nph"></span><button class="btn sm npx">閉じる</button><div class="npc"></div></div>';
document.addEventListener('DOMContentLoaded',()=>document.body.appendChild(pop));if(document.body)document.body.appendChild(pop);
const close=()=>{UI.nsPop=null;pop.classList.remove('on');document.body.classList.remove('nsp-on');pop.querySelector('.npc').innerHTML='';};
pop.addEventListener('click',e=>{if(e.target===pop||e.target.closest('.npx'))close();});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&pop.classList.contains('on'))close();});
window.nsPopClose=close;
function rowOf(nm){return [...document.querySelectorAll('.nl.ncg>.nr.nc')].find(c=>{const b=c.querySelector('.t b');return b&&b.textContent.trim()===nm;});}
function show(){const nm=UI.nsPop;if(!nm||UI.view!=='scout'){if(pop.classList.contains('on'))close();return;}const r=rowOf(nm);const box=r&&r.nextElementSibling&&r.nextElementSibling.classList.contains('nopen')?r.nextElementSibling:null;
 if(!box){close();return;}const c=pop.querySelector('.npc');c.innerHTML='';box.style.display='';c.appendChild(box);pop.querySelector('.nph').textContent=nm;pop.classList.add('on');document.body.classList.add('nsp-on');}
function hook(){if(!UI||UI.view!=='scout'){if(pop.classList.contains('on'))close();return;}
 document.querySelectorAll('.nl.ncg>.nr.nc').forEach(c=>{if(c.dataset.np)return;c.dataset.np=1;c.addEventListener('click',e=>{if(e.target.closest('button,select,a,input'))return;e.stopImmediatePropagation();e.preventDefault();const b=c.querySelector('.t b');if(!b)return;UI.nsPop=b.textContent.trim();show();},true);});
 if(UI.nsPop)show();}
const R0=render;render=function(){const x=R0.apply(this,arguments);try{hook();}catch(e){console.error(e)}return x;};
})();
