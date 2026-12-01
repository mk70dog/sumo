# v279 -> v280:窓を開いている間、後ろの部屋のページが動かないように(iPad)。JS は patches/sl283_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=279;\nconst SAVE='sumoManager279',SAVE278", "const APPV=280;\nconst SAVE='sumoManager280',SAVE279='sumoManager279',SAVE278")
rep('[SAVE278,SAVE277', '[SAVE279,SAVE278,SAVE277')
rep('<title>Grand Sumo Manager v279', '<title>Grand Sumo Manager v280')
rep('</body>\n</html>', open(os.path.join(here, 'sl283_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
