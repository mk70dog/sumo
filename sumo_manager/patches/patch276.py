# v272 -> v273:狼雅・生田目・三田の絵(tools/restyle_bg.py)と、生田目 竜也・三田 大生の下の名前。
#   RPROF は data/rprof2026.txt を読み直して差し替える。
import sys, os, json, re
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=272;\nconst SAVE='sumoManager272',SAVE271", "const APPV=273;\nconst SAVE='sumoManager273',SAVE272='sumoManager272',SAVE271")
rep('[SAVE271,SAVE270', '[SAVE272,SAVE271,SAVE270')
rep('<title>Grand Sumo Manager v272', '<title>Grand Sumo Manager v273')
D = {}
for l in open(os.path.join(here, '..', 'data', 'rprof2026.txt'), encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = (l.rstrip('\n').split('|') + [''] * 7)[:7]
    D[p[0]] = p[1:]
m = re.search(r'const RPROF=\{.*?\};\n', s)
if not m: raise SystemExit('RPROF なし')
s = s[:m.start()] + 'const RPROF=' + json.dumps(D, ensure_ascii=False) + ';\n' + s[m.end():]
ui = open(os.path.join(here, 'pi273_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(D))
