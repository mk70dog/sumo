# v262 -> v263:東白龍の絵(ジェミニの絵を tools/restyle_bg.py で加工。NOENC=1 DT=150 DI=8)と、東白龍 雅士の下の名前など(data/rprof2026.txt)。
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
rep("const APPV=262;\nconst SAVE='sumoManager262',SAVE261", "const APPV=263;\nconst SAVE='sumoManager263',SAVE262='sumoManager262',SAVE261")
rep('[SAVE261,SAVE260', '[SAVE262,SAVE261,SAVE260')
rep('<title>Grand Sumo Manager v262', '<title>Grand Sumo Manager v263')
D = {}
for l in open(os.path.join(here, '..', 'data', 'rprof2026.txt'), encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = (l.rstrip('\n').split('|') + [''] * 7)[:7]
    D[p[0]] = p[1:]
m = re.search(r'const RPROF=\{.*?\};\n', s)
if not m: raise SystemExit('RPROF なし')
s = s[:m.start()] + 'const RPROF=' + json.dumps(D, ensure_ascii=False) + ';\n' + s[m.end():]
ui = open(os.path.join(here, 'pi263_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(D))
