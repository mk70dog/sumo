# v224 -> v225:外国出身の力士のざんばら版・白いまわし版の絵(ダルマさんが Gemini で作った架空の人物)。絵は data/face225.json、仕組みは patches/fc228_ui.js。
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
rep("const APPV=224;\nconst SAVE='sumoManager224',SAVE223", "const APPV=225;\nconst SAVE='sumoManager225',SAVE224='sumoManager224',SAVE223")
rep('[SAVE223,SAVE222', '[SAVE224,SAVE223,SAVE222')
rep('<title>Grand Sumo Manager v224', '<title>Grand Sumo Manager v225')
ui = open(os.path.join(here, 'fc228_ui.js'), encoding='utf-8').read()
ui = ui.replace('__FACE2__', open(os.path.join(dd, 'face225.json'), encoding='utf-8').read(), 1)
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
