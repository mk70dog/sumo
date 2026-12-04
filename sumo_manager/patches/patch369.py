# v365 -> v366:新弟子集め 第2弾(担当・手がかり・学校とのつながり・話し合いの同席・体験入門)。中身は patches/sc369_core.js(画面の前)、画面は patches/sc369_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=365;\nconst SAVE='sumoManager365',SAVE364", "const APPV=366;\nconst SAVE='sumoManager366',SAVE365='sumoManager365',SAVE364")
rep('[SAVE364,SAVE363', '[SAVE365,SAVE364,SAVE363')
rep('<title>Grand Sumo Manager v365', '<title>Grand Sumo Manager v366')
# 気になる子は手がかりから(でたらめには出さない)
rep("if(G.mimiOf.length<3&&Math.random()<.35)G.mimiOf.push(mmNew());","")
core = open(os.path.join(here,'sc369_core.js'),encoding='utf-8').read()
rep('/* ========== 画面', core + '\n/* ========== 画面')
js = open(os.path.join(here,'sc369_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
