# v363 -> v364:親方の徳と弟子の心(見本 tk1+tk2)。中身は patches/tk367_core.js(画面の前)、画面は patches/tk367_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=363;\nconst SAVE='sumoManager363',SAVE362", "const APPV=364;\nconst SAVE='sumoManager364',SAVE363='sumoManager363',SAVE362")
rep('[SAVE362,SAVE361', '[SAVE363,SAVE362,SAVE361')
rep('<title>Grand Sumo Manager v363', '<title>Grand Sumo Manager v364')
# 不満が高いと稽古の伸びが落ちる
rep("const KD=isOwn?(KDAY[G.kDays||6]||KDAY[6]):KDAY[6];if(isOwn&&mk!=='休'&&mk!=='巡')gm*=KD.g;",
    "const KD=isOwn?(KDAY[G.kDays||6]||KDAY[6]):KDAY[6];if(isOwn&&mk!=='休'&&mk!=='巡')gm*=KD.g;if(isOwn&&typeof fuGrow==='function')gm*=fuGrow(r);")
core = open(os.path.join(here,'tk367_core.js'),encoding='utf-8').read()
rep('/* ========== 画面', core + '\n/* ========== 画面')
js = open(os.path.join(here,'tk367_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
