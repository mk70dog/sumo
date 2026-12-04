# 見本 scr14:稽古タブと予定タブを 1 つに(ダルマさん「稽古タブ 予定タブ の使い分け?」→「見本」)
# scr14a=稽古タブの小さいタブに「予定」/ scr14b=「今週の稽古」の上に 6 週の帯(1 年は窓)
base = open('sumo_manager_v379.html', encoding='utf-8').read()
js = open('patches/kc383_ui.js', encoding='utf-8').read()
RUN = r'''<script>window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.kTab=location.hash==='#cal'?'cal':'week';go('keiko');window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));</script>'''
for k, mode, n in [('scr14a', 'tab', '稽古タブの小さいタブに「予定」'), ('scr14b', 'strip', '今週の稽古の上に 6 週の帯')]:
    s = base.replace('</body>', '<script>' + js.replace('__MODE__', mode) + '</script>' + RUN + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v379</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
