# v334 -> v335:成長の絵の 5 人目の目を細くしたものに差し替え(ダルマさん「目を細くした方がいい」→ 同じチャットで目だけ直してもらった絵)。前の絵は v05_old2.jpg。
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
rep("const APPV=334;\nconst SAVE='sumoManager334',SAVE333", "const APPV=335;\nconst SAVE='sumoManager335',SAVE334='sumoManager334',SAVE333")
rep('[SAVE333,SAVE332', '[SAVE334,SAVE333,SAVE332')
rep('<title>Grand Sumo Manager v334', '<title>Grand Sumo Manager v335')
a = s.index('<script>var VARI='); b = s.index(';\n', a)
if s.count('<script>var VARI=') != 1: raise SystemExit('VARI が 1 つでない')
data = open(os.path.join(root, 'data', 'vari335.json'), encoding='utf-8').read()
s = s[:a] + '<script>var VARI=' + data + s[b:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
