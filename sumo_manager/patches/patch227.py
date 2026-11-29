# v223 -> v224:顔の絵 20 枚(ざんばら・ちょんまげ・関取・外国出身・親方)と場面の絵 6 枚。
#   ダルマさんが Gemini で作った架空の人物の絵(実在の人ではない)。絵は data/face224.json・data/scene224.json、仕組みは patches/fc227_ui.js。
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
dd = os.path.join(here, '..', 'data')
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=223;\nconst SAVE='sumoManager223',SAVE222", "const APPV=224;\nconst SAVE='sumoManager224',SAVE223='sumoManager223',SAVE222")
rep('[SAVE222,SAVE221', '[SAVE223,SAVE222,SAVE221')
rep('<title>Grand Sumo Manager v223', '<title>Grand Sumo Manager v224')
ui = open(os.path.join(here, 'fc227_ui.js'), encoding='utf-8').read()
ui = ui.replace('__FACE__', open(os.path.join(dd, 'face224.json'), encoding='utf-8').read(), 1)
ui = ui.replace('__SCENE__', open(os.path.join(dd, 'scene224.json'), encoding='utf-8').read(), 1)
css = '<style>.scx .scimg{display:block;width:100%;max-width:560px;margin:0 auto 10px;border-radius:6px;box-shadow:0 2px 10px rgba(0,0,0,.4)}.memx .scimg{display:block;width:100%;max-width:560px;margin:0 auto 10px;border-radius:6px}</style>'
rep('</body>\n</html>', css + '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
