# v361 -> v362:稽古タブの小さいタブで同じ欄がダブって見えるのを直す。中身は patches/kt365_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=361;\nconst SAVE='sumoManager361',SAVE360", "const APPV=362;\nconst SAVE='sumoManager362',SAVE361='sumoManager361',SAVE360")
rep('[SAVE360,SAVE359', '[SAVE361,SAVE360,SAVE359')
rep('<title>Grand Sumo Manager v361', '<title>Grand Sumo Manager v362')
js = open(os.path.join(here,'kt365_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
