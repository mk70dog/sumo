# 見本 scr11:力士の札「能力・状態」タブを見やすく(ダルマさん「能力 状態が分かりにくく見づらい」12-04)
# scr11a=上にひと目の札+小さいタブ(いま/能力/育て方/くらし) / scr11b=上にひと目の札+たためる見出し(いまだけ開く)
# 使い方: python3 tools/mkscr11samples.py → samples/scr11a・b.html(#2 で 2 人目)
base = open('sumo_manager_v370.html', encoding='utf-8').read()
js = open('patches/rs374_ui.js', encoding='utf-8').read()
RUN = r'''<script>
window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameDok('大鳴戸',['藤天晴','藤壮大']);UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='rikishi';render();UI.rtab=0;showR(own()[location.hash==='#2'?1:0].id);window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));
</script>'''
for k, mode, n in [('scr11a', 'tab', 'ひと目の札+小さいタブ'), ('scr11b', 'acc', 'ひと目の札+たためる見出し')]:
    s = base.replace('</body>', '<script>' + js.replace('__MODE__', mode) + '</script>' + RUN + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v370</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
