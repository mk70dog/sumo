# v253 -> v254:美ノ海・宇良・金峰山・一意・日向丸の絵(化粧廻しに名がある絵 5 枚)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=253;\nconst SAVE='sumoManager253',SAVE252", "const APPV=254;\nconst SAVE='sumoManager254',SAVE253='sumoManager253',SAVE252")
rep('[SAVE252,SAVE251', '[SAVE253,SAVE252,SAVE251')
rep('<title>Grand Sumo Manager v253', '<title>Grand Sumo Manager v254')
ui = open(os.path.join(here, 'pi254_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
