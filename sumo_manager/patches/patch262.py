# v258 -> v259:千代翔馬の絵をほかの関取に合わせて紺の背景・古紙の枠に(tools/restyle_bg.py)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=258;\nconst SAVE='sumoManager258',SAVE257", "const APPV=259;\nconst SAVE='sumoManager259',SAVE258='sumoManager258',SAVE257")
rep('[SAVE257,SAVE256', '[SAVE258,SAVE257,SAVE256')
rep('<title>Grand Sumo Manager v258', '<title>Grand Sumo Manager v259')
ui = open(os.path.join(here, 'pi259_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
