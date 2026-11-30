# v277 -> v278:絵のない力士の顔を新しい浮世絵風の 88 人に(ダルマさん「実施」)。データ data/face278.json(元 data/src/uk100、対応 data/face278_map.json)、JS patches/fc281_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=277;\nconst SAVE='sumoManager277',SAVE276", "const APPV=278;\nconst SAVE='sumoManager278',SAVE277='sumoManager277',SAVE276")
rep('[SAVE276,SAVE275', '[SAVE277,SAVE276,SAVE275')
rep('<title>Grand Sumo Manager v277', '<title>Grand Sumo Manager v278')
rep('</body>\n</html>', open(os.path.join(here, 'fc281_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
