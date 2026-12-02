# v333 -> v334:成長の絵の 5 人目を頼み直したものに差し替え(ダルマさん「目がクリッとしすぎ?」→ docs/gemini_redo_r05.txt → 新しい絵)。
# data/src/vari/v05.jpg を替えて tools/mkvari335.py で data/vari335.json を作り直し、本体の VARI をそっくり入れ替える。前の絵は v05_old.jpg。
import sys, os, re
src, dst = sys.argv[1], sys.argv[2]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=333;\nconst SAVE='sumoManager333',SAVE332", "const APPV=334;\nconst SAVE='sumoManager334',SAVE333='sumoManager333',SAVE332")
rep('[SAVE332,SAVE331', '[SAVE333,SAVE332,SAVE331')
rep('<title>Grand Sumo Manager v333', '<title>Grand Sumo Manager v334')
a = s.index('<script>var VARI='); b = s.index(';\n', a)
if s.count('<script>var VARI=') != 1: raise SystemExit('VARI が 1 つでない')
data = open(os.path.join(root, 'data', 'vari335.json'), encoding='utf-8').read()
s = s[:a] + '<script>var VARI=' + data + s[b:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
