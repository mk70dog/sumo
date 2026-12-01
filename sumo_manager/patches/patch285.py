# v281 -> v282:部屋の画面の注目選手の札を見本 os2 に(顔の絵・調子・やる気・疲れ・けがの色の札・今週の稽古・次の目標)。JS は patches/os285_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=281;\nconst SAVE='sumoManager281',SAVE280", "const APPV=282;\nconst SAVE='sumoManager282',SAVE281='sumoManager281',SAVE280")
rep('[SAVE280,SAVE279', '[SAVE281,SAVE280,SAVE279')
rep('<title>Grand Sumo Manager v281', '<title>Grand Sumo Manager v282')
rep('</body>\n</html>', open(os.path.join(here, 'os285_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
