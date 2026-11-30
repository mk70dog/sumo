# v249 -> v250:大の里・王鵬・夢道鵬・風賢央の絵(ダルマさん「おおのさと」と、化粧廻しに名がある絵 3 枚)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=249;\nconst SAVE='sumoManager249',SAVE248", "const APPV=250;\nconst SAVE='sumoManager250',SAVE249='sumoManager249',SAVE248")
rep('[SAVE248,SAVE247', '[SAVE249,SAVE248,SAVE247')
rep('<title>Grand Sumo Manager v249', '<title>Grand Sumo Manager v250')
ui = open(os.path.join(here, 'pi250_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
