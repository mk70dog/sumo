# v364 -> v365:新弟子集めの作り直し 第1弾(見守りの名簿・話し合いと約束・入門会見)。中身は patches/sc368_core.js(画面の前)、画面は patches/sc368_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=364;\nconst SAVE='sumoManager364',SAVE363", "const APPV=365;\nconst SAVE='sumoManager365',SAVE364='sumoManager364',SAVE363")
rep('[SAVE363,SAVE362', '[SAVE364,SAVE363,SAVE362')
rep('<title>Grand Sumo Manager v364', '<title>Grand Sumo Manager v365')
core = open(os.path.join(here,'sc368_core.js'),encoding='utf-8').read()
rep('/* ========== 画面', core + '\n/* ========== 画面')
js = open(os.path.join(here,'sc368_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
