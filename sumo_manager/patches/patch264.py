# v260 -> v261:天空海・大花竜・對馬洋の絵(ジェミニの絵を tools/restyle_bg.py で紺の背景・古紙の枠に。NOENC=1 DT=150 DI=8)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=260;\nconst SAVE='sumoManager260',SAVE259", "const APPV=261;\nconst SAVE='sumoManager261',SAVE260='sumoManager260',SAVE259")
rep('[SAVE259,SAVE258', '[SAVE260,SAVE259,SAVE258')
rep('<title>Grand Sumo Manager v260', '<title>Grand Sumo Manager v261')
ui = open(os.path.join(here, 'pi261_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
