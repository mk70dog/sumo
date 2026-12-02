# v325 -> v326:稽古の「部屋付き親方の担当」で名前が見えないのを直す(ダルマさん iPad の写真「部屋付き親方の表示がない」)。中身は patches/cot329.css.html。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=325;\nconst SAVE='sumoManager325',SAVE324", "const APPV=326;\nconst SAVE='sumoManager326',SAVE325='sumoManager325',SAVE324")
rep('[SAVE324,SAVE323', '[SAVE325,SAVE324,SAVE323')
rep('<title>Grand Sumo Manager v325', '<title>Grand Sumo Manager v326')
rep('</body>\n</html>', open(os.path.join(here, 'cot329.css.html'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
