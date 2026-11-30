# v264 -> v265:出羽ノ龍・御嶽海・時疾風・正代の絵(tools/restyle_bg.py)と、出羽ノ龍 和希の下の名前、時疾風・御嶽海の新十両・新入幕・しこ名履歴。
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
rep("const APPV=264;\nconst SAVE='sumoManager264',SAVE263", "const APPV=265;\nconst SAVE='sumoManager265',SAVE264='sumoManager264',SAVE263")
rep('[SAVE263,SAVE262', '[SAVE264,SAVE263,SAVE262')
rep('<title>Grand Sumo Manager v264', '<title>Grand Sumo Manager v265')
D = {}
for l in open(os.path.join(here, '..', 'data', 'rprof2026.txt'), encoding='utf-8'):
    if not l.strip() or l.startswith('#'): continue
    p = (l.rstrip('\n').split('|') + [''] * 7)[:7]
    D[p[0]] = p[1:]
m = re.search(r'const RPROF=\{.*?\};\n', s)
if not m: raise SystemExit('RPROF なし')
s = s[:m.start()] + 'const RPROF=' + json.dumps(D, ensure_ascii=False) + ';\n' + s[m.end():]
ui = open(os.path.join(here, 'pi265_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(D))
