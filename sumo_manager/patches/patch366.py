# v362 -> v363:新弟子タブの候補を札の形に(見本 samples/scout366_b_*)。中身は patches/sc366_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=362;\nconst SAVE='sumoManager362',SAVE361", "const APPV=363;\nconst SAVE='sumoManager363',SAVE362='sumoManager362',SAVE361")
rep('[SAVE361,SAVE360', '[SAVE362,SAVE361,SAVE360')
rep('<title>Grand Sumo Manager v362', '<title>Grand Sumo Manager v363')
js = open(os.path.join(here,'sc366_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
