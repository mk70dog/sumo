# v358 -> v359:二人相撲の「参加する」の一覧は最新だけ(見本 samples/mplist362_*)。中身は patches/ml362_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=358;\nconst SAVE='sumoManager358',SAVE357", "const APPV=359;\nconst SAVE='sumoManager359',SAVE358='sumoManager358',SAVE357")
rep('[SAVE357,SAVE356', '[SAVE358,SAVE357,SAVE356')
rep('<title>Grand Sumo Manager v358', '<title>Grand Sumo Manager v359')
js = open(os.path.join(here,'ml362_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
