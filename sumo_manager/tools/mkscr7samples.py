# 見本 scr7・scr8:力士タブの弟子の札に小さな顔の絵(ダルマさん「弟子のパネルにも小さな画像を表示 サンプル」)
# 絵は、いま札を開いたときに出ている全身の絵(piOfR)の顔のあたりを切り抜いて見せる(新しい絵は足さない)。
# scr7=番付の行の左に四角い顔 / scr8=縦の名札の上に顔
# 使い方: python3 tools/mkscr7samples.py → samples/scr7.html・scr8.html(#list / #maku=幕下も開く)
base = open('sumo_manager_v367.html', encoding='utf-8').read()
CSS = r'''<style>
.rkf{display:inline-block;width:46px;height:46px;border-radius:8px;border:1px solid #c9a24a88;background:#e9dfc8 no-repeat;background-size:240% auto;background-position:50% 4%;vertical-align:middle;margin-right:8px;flex:none}
.rkhd{display:flex;align-items:center;gap:0}
.card .fuda.rk8{writing-mode:horizontal-tb;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:6px;padding-top:6px}
.card .fuda.rk8 .rkf{width:44px;height:44px;margin:0;border-radius:6px}
.card .fuda.rk8{align-self:stretch}.card .fuda.rk8 .nm{flex:1;display:flex;align-items:center;justify-content:center;width:100%;padding-bottom:6px}.card .fuda.rk8 .nm span{writing-mode:vertical-rl}
@media (max-width:600px){.rkf{width:40px;height:40px}}
</style>'''
JS = r'''<script>
(function(){const V='__V__';const T=location.hash.slice(1)||'list';
 function src(r){try{return piOfR(r);}catch(e){return null;}}
 function deco(){document.querySelectorAll('.card[onclick^="showR("]').forEach(c=>{if(c.querySelector('.rkf'))return;const id=+c.getAttribute('onclick').match(/showR\((\d+)/)[1];const r=G.R[id];const s=src(r);if(!s)return;
  const st='background-image:url('+s+')';
  if(V==='scr7'){const rk=c.querySelector('.info .rk');if(!rk)return;const w=document.createElement('div');w.className='rkhd';rk.before(w);w.innerHTML='<span class="rkf" style="'+st+'"></span>';w.appendChild(rk);}
  else{const f=c.querySelector('.fuda');if(!f)return;const t=f.textContent;f.classList.add('rk8');f.innerHTML='<span class="rkf" style="'+st+'"></span><span class="nm"><span>'+t+'</span></span>';}});}
 const R0=render;render=function(){const x=R0.apply(this,arguments);try{deco();}catch(e){console.error(e)}return x;};
 window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='rikishi';render();
  if(T==='maku'){document.querySelectorAll('details.kacc').forEach(d=>d.open=true);deco();const d=document.querySelectorAll('details.kacc')[1];if(d)d.scrollIntoView();}
  window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));})();
</script>'''
NOTE = {'scr7': 'scr7:番付の行の左に四角い顔', 'scr8': 'scr8:縦の名札の上に顔'}
for k, n in NOTE.items():
    s = base.replace('</body>', CSS + JS.replace('__V__', k) + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v367</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
