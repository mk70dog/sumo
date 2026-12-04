# 見本 scr16:新弟子の札を押すとポップアップで開く(ダルマさん「ポップアップで開く閉じるに変更」)
base = open('sumo_manager_v380.html', encoding='utf-8').read()
js = open('patches/np385_ui.js', encoding='utf-8').read()
RUN = r'''<script>window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();go('scout');const c=document.querySelector('.nl.ncg>.nr.nc');c.scrollIntoView();c.click();window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));</script>'''
s = base.replace('</body>', '<script>' + js + '</script>' + RUN + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 scr16:札を押すとポップアップ</div></body>', 1)
s = s.replace('<title>Grand Sumo Manager v380</title>', '<title>見本 scr16</title>', 1)
open('samples/scr16.html', 'w', encoding='utf-8').write(s)
print('ok')
