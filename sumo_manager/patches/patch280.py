# v276 -> v277:旭海雄の絵(化粧廻しの漫画のキャラクターを富士山・波・サッカーボールに描き直したもの。tools/restyle_bg.py)。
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
rep("const APPV=276;\nconst SAVE='sumoManager276',SAVE275", "const APPV=277;\nconst SAVE='sumoManager277',SAVE276='sumoManager276',SAVE275")
rep('[SAVE275,SAVE274', '[SAVE276,SAVE275,SAVE274')
rep('<title>Grand Sumo Manager v276', '<title>Grand Sumo Manager v277')
D = {}
for l in open(os.path.join(here, '..', 'data', 'rprof2026.txt'), encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = (l.rstrip('\n').split('|') + [''] * 7)[:7]
    D[p[0]] = p[1:]
m = re.search(r'const RPROF=\{.*?\};\n', s)
if not m: raise SystemExit('RPROF なし')
s = s[:m.start()] + 'const RPROF=' + json.dumps(D, ensure_ascii=False) + ';\n' + s[m.end():]
ui = open(os.path.join(here, 'pi277_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(D))
