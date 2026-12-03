# v356 -> v357:二人相撲(Firebase)の同期をゲームとして最良に(知らせの中身をそのまま使う・子の決定を 1 秒で送る・念のための読み 15 秒・45 秒でつなぎ直す・いる印 30 秒・子が閉じていたら 3 分で進める)。中身は patches/fb360_ui.js
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=356;\nconst SAVE='sumoManager356',SAVE355", "const APPV=357;\nconst SAVE='sumoManager357',SAVE356='sumoManager356',SAVE355")
rep('[SAVE355,SAVE354', '[SAVE356,SAVE355,SAVE354')
rep('<title>Grand Sumo Manager v356', '<title>Grand Sumo Manager v357')
js = open(os.path.join(here,'fb360_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
