# v278 -> v279:週の予定の窓を細かく・分かりやすく(見本 wp3。この週のねらい+細かく決める+一人ずつ)。JS は patches/wp282_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=278;\nconst SAVE='sumoManager278',SAVE277", "const APPV=279;\nconst SAVE='sumoManager279',SAVE278='sumoManager278',SAVE277")
rep('[SAVE277,SAVE276', '[SAVE278,SAVE277,SAVE276')
rep('<title>Grand Sumo Manager v278', '<title>Grand Sumo Manager v279')
# 予定の窓は v204 の (function(){ … })() の中の calM・calEv・wkD を使うので、その中の最後に足す
js = open(os.path.join(here, 'wp282_ui.js'), encoding='utf-8').read()
js = js.replace('<script>', '', 1).replace('(function(){', '{', 1)
js = js[:js.rindex('})();')] + '}\n'
A = "body.sk-yoru .cwk,body.sk-yoru .cyr td{background:#2c2620;border-color:#5a5040}body.sk-yoru .cyr th{background:#3a332a}</style>');\n})();"
rep(A, A[:-5] + js + '})();')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
