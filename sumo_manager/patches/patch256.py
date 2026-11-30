# v252 -> v253:玉鷲・玉正鳳の絵(化粧廻しに名がある絵 2 枚)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=252;\nconst SAVE='sumoManager252',SAVE251", "const APPV=253;\nconst SAVE='sumoManager253',SAVE252='sumoManager252',SAVE251")
rep('[SAVE251,SAVE250', '[SAVE252,SAVE251,SAVE250')
rep('<title>Grand Sumo Manager v252', '<title>Grand Sumo Manager v253')
ui = open(os.path.join(here, 'pi253_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
