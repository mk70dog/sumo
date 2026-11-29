# v226 -> v227:ちょんまげの顔 39 枚(ダルマさんが Gemini で作った架空の人物)。絵は data/face227.json、仕組みは patches/fc230_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
dd = os.path.join(here, '..', 'data')
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=226;\nconst SAVE='sumoManager226',SAVE225", "const APPV=227;\nconst SAVE='sumoManager227',SAVE226='sumoManager226',SAVE225")
rep('[SAVE225,SAVE224', '[SAVE226,SAVE225,SAVE224')
rep('<title>Grand Sumo Manager v226', '<title>Grand Sumo Manager v227')
ui = open(os.path.join(here, 'fc230_ui.js'), encoding='utf-8').read()
ui = ui.replace('__FACE4__', open(os.path.join(dd, 'face227.json'), encoding='utf-8').read(), 1)
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
