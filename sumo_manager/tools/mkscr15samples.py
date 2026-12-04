# 見本 scr15:新弟子タブの新しい候補に印(ダルマさん「新しい候補には マークをつける サンプル」)
# scr15a=右上に朱の丸「新」 / scr15b=左上に金の帯「NEW」+金のふち / scr15c=名前の前に朱の判子「新」+左に朱の線
base = open('sumo_manager_v379.html', encoding='utf-8').read()
OLD = "window.nwMark=function(){if(UI.view==='scout')mkS();"
assert base.count(OLD) == 1
base = base.replace(OLD, "window.nwMark=function(){/* v380 新弟子タブの分は nw384 で付ける */if(false&&UI.view==='scout')mkS();")
js = open('patches/nw384_ui.js', encoding='utf-8').read()
RUN = r'''<script>window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.pros.forEach((p,i)=>p.seen=i%3===0?0:1);save();go('scout');const h=document.querySelector('.nwh2');if(h)h.scrollIntoView();scrollBy(0,-120);window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));</script>'''
for k, mode, n in [('scr15a', 'a', '右上に朱の丸「新」'), ('scr15b', 'b', '金の帯「NEW」+金のふち'), ('scr15c', 'c', '名前の前に朱の判子「新」')]:
    s = base.replace('</body>', '<script>' + js.replace('__MODE__', mode) + '</script>' + RUN + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v379</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
