# v353 -> v354:①「今週のようす」を 1 行の帯に(見本 samples/wk357_*)②不具合の報告を GitHub に送る(見本 samples/logsend356_*)。中身は patches/wk357_ui.js・patches/lg357_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=353;\nconst SAVE='sumoManager353',SAVE352", "const APPV=354;\nconst SAVE='sumoManager354',SAVE353='sumoManager353',SAVE352")
rep('[SAVE352,SAVE351', '[SAVE353,SAVE352,SAVE351')
rep('<title>Grand Sumo Manager v353', '<title>Grand Sumo Manager v354')
js = open(os.path.join(here,'wk357_ui.js'),encoding='utf-8').read()+'\n'+open(os.path.join(here,'lg357_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
