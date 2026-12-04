# 見本 scr10:新弟子タブの札を横 1 列に 3 人(ダルマさん「横1列3人表示 サンプル」12-04)
# scr10a=いまの札のまま 3 列(顔 52px・字を少し小さく) / scr10b=3 列で縦長の札(上に顔と名前、下に横いっぱいの棒)
# iPad 縦・スマホは 2 列・1 列のまま。使い方: python3 tools/mkscr10samples.py → samples/scr10a・b.html
base = open('sumo_manager_v369.html', encoding='utf-8').read()
A = '@media (min-width:900px){.nl.ncg{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:10px}.nc{padding:10px;gap:10px}.nc .pzf{width:52px;height:52px;margin-right:2px}.nc .t b{font-size:17px}.nc .meta{font-size:11.5px}.nc .row{grid-template-columns:6em 1fr 4.6em;font-size:11.5px}}'
B = A + '@media (min-width:900px){.nr.nc{display:grid!important;grid-template-columns:60px minmax(0,1fr);gap:0 12px!important;align-items:center;align-content:start;min-height:0!important;height:auto!important}.nc .pzf{width:60px;height:60px;margin:0}.nc .bd{display:contents}.nc .t{grid-column:2}.nc .t b{font-size:19px}.nc .meta{grid-column:1/-1;margin:6px 0 2px}.nc .row{grid-column:1/-1;grid-template-columns:6em 1fr 4.6em;margin:3px 0}}'
V = {'scr10a': ('3 列・今の札のまま', A), 'scr10b': ('3 列・縦長の札(棒を横いっぱい)', B)}
JS = r'''<script>
window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='scout';render();window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));
</script>'''
for k, (n, css) in V.items():
    s = base.replace('</body>', '<style>' + css + '</style>' + JS + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v369</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
