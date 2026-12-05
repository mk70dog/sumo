# v411 -> v412:実在の部屋で新しく始めると 2027 年初場所の稽古 第 1 週から(ダルマさん 12-05「2027 初場所からスタートにする」→「実施」)
# 中身は patches/hz415_core.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=411;\nconst SAVE='sumoManager411',SAVE410", "const APPV=412;\nconst SAVE='sumoManager412',SAVE411='sumoManager411',SAVE410")
rep('[SAVE410,SAVE409', '[SAVE411,SAVE410,SAVE409')
rep('<title>Grand Sumo Manager v411', '<title>Grand Sumo Manager v412')
js = open(os.path.join(here, 'hz415_core.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
