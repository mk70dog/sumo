# v225 -> v226:幕下以下の力士の顔 76 枚(ダルマさんが Gemini で作った架空の人物)。絵は data/face226.json、仕組みは patches/fc229_ui.js。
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
rep("const APPV=225;\nconst SAVE='sumoManager225',SAVE224", "const APPV=226;\nconst SAVE='sumoManager226',SAVE225='sumoManager225',SAVE224")
rep('[SAVE224,SAVE223', '[SAVE225,SAVE224,SAVE223')
rep('<title>Grand Sumo Manager v225', '<title>Grand Sumo Manager v226')
ui = open(os.path.join(here, 'fc229_ui.js'), encoding='utf-8').read()
ui = ui.replace('__FACE3__', open(os.path.join(dd, 'face226.json'), encoding='utf-8').read(), 1)
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
