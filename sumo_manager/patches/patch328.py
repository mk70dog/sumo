# v324 -> v325:同じ部屋の中で同じ顔の絵の力士を出さない(ダルマさん「同じ部屋で同じ力士画像は使用しない」)。中身は patches/pk328_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=324;\nconst SAVE='sumoManager324',SAVE323", "const APPV=325;\nconst SAVE='sumoManager325',SAVE324='sumoManager324',SAVE323")
rep('[SAVE323,SAVE322', '[SAVE324,SAVE323,SAVE322')
rep('<title>Grand Sumo Manager v324', '<title>Grand Sumo Manager v325')
rep('</body>\n</html>', open(os.path.join(here, 'pk328_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
