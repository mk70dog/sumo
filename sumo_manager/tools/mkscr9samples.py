# 見本 scr9:力士タブの弟子の札の四股名を大きく(ダルマさん「四股名をもう少し大きく表示 サンプル」12-04)
# scr9a=字 30px・顔 44px / scr9b=字 36px・名札を広く(72px)・顔 52px / scr9c=字 40px・名札 84px・顔 60px・字を太い筆の字体に
# 使い方: python3 tools/mkscr9samples.py → samples/scr9a〜c.html
base = open('sumo_manager_v369.html', encoding='utf-8').read()
V = {
 'scr9a': ('字 30px・顔 44px', '.card .fuda.rk8 .nm span{font-size:30px;letter-spacing:.06em}'),
 'scr9b': ('字 36px・名札を広く・顔 52px', '.card .fuda.rk8{width:72px;min-width:72px}.card .fuda.rk8 .rkf{width:52px;height:52px}.card .fuda.rk8 .nm span{font-size:36px;letter-spacing:.04em}'),
 'scr9c': ('字 40px・名札をもっと広く・顔 60px', '.card .fuda.rk8{width:84px;min-width:84px}.card .fuda.rk8 .rkf{width:60px;height:60px}.card .fuda.rk8 .nm span{font-size:40px;letter-spacing:0;line-height:1}'),
}
JS = r'''<script>
window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='rikishi';render();
 document.querySelectorAll('details.kacc').forEach(d=>d.open=true);rkDeco();const d=document.querySelectorAll('details.kacc')[1];if(d)d.scrollIntoView();window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));
</script>'''
for k, (n, css) in V.items():
    s = base.replace('</body>', '<style>' + css + '@media (max-width:600px){.card .fuda.rk8 .nm span{font-size:26px}}</style>' + JS + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v369</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
