# v465 部屋タブを作り直し(見本 home5_6「1 と 2 のいいとこどり」。ダルマさん「ごちゃごちゃしているのでリニューアル」→「6」)
# ・稽古場の絵(.hbs)は残して高さ 240〜320px に。下の端に「今週やること」を重ねる。
# ・絵の左右に重ねていた札は、絵の下の 3 列のカードへ:左=部屋の声+部屋日誌、真ん中=名札掛け+注目選手、右=部屋の様子。
# ・.hbs は残す(会話の吹き出し cvPlace が .hbs の位置を使う)。並べかえのあと cvPlace をもう一度呼ぶ。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=464;", "const APPV=465;")
rep("const SAVE='sumoManager464',SAVE463", "const SAVE='sumoManager465',SAVE464='sumoManager464',SAVE463")
rep('[SAVE463,SAVE462,SAVE461', '[SAVE464,SAVE463,SAVE462,SAVE461')
rep("<title>It's a Sumo World v464", "<title>It's a Sumo World v465")
rep("body.vh1 .hbs~*{display:none!important}","body.vh1 .hbs:not(.hm6s)~*{display:none!important}")
rep("function hbFit(){const st=document.querySelector('.hbs');if(!st)return;","function hbFit(){const st=document.querySelector('.hbs');if(!st||window.HM6)return;")
rep("const el=document.querySelector('.hbs');if(!el)return;","const el=document.querySelector('.hbs');if(!el)return;if(window.HM6){el.style.removeProperty('height');return;}")
JS=r"""<style>/* v465 部屋タブ */
html body #app .hbs.hm6s{height:clamp(240px,27vw,320px)!important;min-height:0!important;max-height:none!important;margin-bottom:0!important}
html body #app .hm6s .hbslot.hbleft,html body #app .hm6s .hbslot.hbright,html body #app .hm6s .hbcap{display:none!important}
html body #app .hm6s .hbslot.hbtop{position:absolute!important;left:12px!important;right:12px!important;top:auto!important;bottom:12px!important;width:auto!important;height:auto!important;max-height:none!important;transform:none!important}
html body #app .hm6s .hbslot.hbtop{background:#0f0d0be6!important;border:1px solid #6b5432!important;border-radius:10px!important;padding:8px 12px!important;display:block!important}
html body #app .hm6s .hbtop .hbp{background:none!important;background-color:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;margin:0!important;max-width:none!important;width:auto!important;backdrop-filter:none!important}
html body #app .hm6s .hbtop .hbp>div{background-color:transparent!important;border:0!important;box-shadow:none!important}
html body #app .hm6s .hbblur,html body #app .hbs.hm6s::before,html body #app .hbs.hm6s::after{display:none!important}
html body #app .hm6s .hbimg{position:absolute!important;left:0!important;top:0!important;right:auto!important;bottom:auto!important;width:100%!important;height:100%!important;aspect-ratio:auto!important;background-size:cover!important;background-position:center 45%!important;border-radius:10px}
.hm6g{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:12px;margin:12px 0 14px}
.hm6c{background:#171410;border:1px solid #4a3c26;border-radius:10px;padding:12px 14px;min-width:0}
html body #app .hm6c .hbp{position:static!important;width:auto!important;max-width:none!important;max-height:none!important;height:auto!important;background:none!important;background-color:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;margin:0 0 12px!important;backdrop-filter:none!important;transform:none!important;overflow:visible!important}
html body #app .hm6c .hbp>div{background-color:transparent!important;border:0!important;box-shadow:none!important}
html body #app .hm6c .hbp:last-child{margin-bottom:0!important}
@media (max-width:900px){.hm6g{grid-template-columns:1fr 1fr}.hm6g .hm6c:last-child{grid-column:1/-1}}
@media (max-width:760px){html body #app .hbs.hm6s{height:auto!important}html body #app .hm6s .hbimg{position:relative!important;height:210px!important;display:block!important}html body #app .hm6s .hbslot.hbtop{position:static!important;margin-top:8px}.hm6g{grid-template-columns:1fr}}
</style>
<script>/* v465 部屋タブの並べかえ */
(function(){
window.HM6=1;
function hm6(){if(UI.view!=='home')return;const st=document.querySelector('.hbs');if(!st||st.classList.contains('hm6s'))return;
 const g=c=>st.querySelector('.hbslot .hbp.'+c);const P={v:g('hbv'),dy:g('hbdy'),nf:g('nfb'),o:g('hbo'),y:g('hby')};
 const used=new Set(Object.values(P).filter(Boolean));const rest=[...st.querySelectorAll('.hbleft .hbp,.hbright .hbp')].filter(e=>!used.has(e));
 const card=L=>{L=L.filter(Boolean);if(!L.length)return null;const d=document.createElement('div');d.className='hm6c';L.forEach(e=>{e.style.cssText='';d.appendChild(e);});return d;};
 const G2=document.createElement('div');G2.className='hm6g';[card([P.v,P.dy]),card([P.nf,P.o]),card([P.y].concat(rest))].forEach(c=>c&&G2.appendChild(c));
 const ob=st.previousElementSibling;if(ob&&ob.classList.contains('hbout')){const t=st.querySelector('.hbslot.hbtop');if(t){while(ob.firstChild)t.appendChild(ob.firstChild);}ob.remove();}
 st.querySelectorAll('.hbslot').forEach(e=>e.style.cssText='');st.style.removeProperty('height');
 st.classList.add('hm6s');st.after(G2);
 try{if(typeof cvPlace==='function')cvPlace();}catch(e){}}
window.hm6=hm6;
const R0=window.render;window.render=function(){const x=R0.apply(this,arguments);try{hm6();}catch(e){console.error(e)}return x;};
addEventListener('resize',()=>{try{if(typeof cvPlace==='function'&&document.querySelector('.hm6s'))setTimeout(cvPlace,60);}catch(e){}});
})();
</script>
</body>"""
rep("</body>",JS)
open(dst,'w',encoding='utf-8').write(s)
