# v257 -> v258:千代翔馬の絵(ダルマさん「千代翔馬」)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=257;\nconst SAVE='sumoManager257',SAVE256", "const APPV=258;\nconst SAVE='sumoManager258',SAVE257='sumoManager257',SAVE256")
rep('[SAVE256,SAVE255', '[SAVE257,SAVE256,SAVE255')
rep('<title>Grand Sumo Manager v257', '<title>Grand Sumo Manager v258')
ui = open(os.path.join(here, 'pi258_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
