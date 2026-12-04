# 見本 scr13:番付表を本物の紙の番付の形に(ダルマさん「番付表をこのスタイルにする サンプル」12-04)
# scr13a=1 枚にぜんぶ(下の段ほど小さい字) / scr13b=段ごとのタブ・読める大きさで折り返す
base = open('sumo_manager_v377.html', encoding='utf-8').read()
js = open('patches/bz381_ui.js', encoding='utf-8').read()
RUN = r'''<script>window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.div=+(location.hash.slice(1)||0);go('banzuke');window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));</script>'''
for k, mode, n in [('scr13a', 'all', '1 枚にぜんぶ'), ('scr13b', 'div', '段ごとのタブ・読める大きさ')]:
    s = base.replace('</body>', '<script>' + js.replace('__MODE__', mode) + '</script>' + RUN + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v377</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
