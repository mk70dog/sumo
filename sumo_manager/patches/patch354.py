# v350 -> v351:二人相撲の同期を 2 台で 1 時間 50 回までに。「同期する」ボタン。中身は patches/sn354_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=350;\nconst SAVE='sumoManager350',SAVE349", "const APPV=351;\nconst SAVE='sumoManager351',SAVE350='sumoManager350',SAVE349")
rep('[SAVE349,SAVE348', '[SAVE350,SAVE349,SAVE348')
rep('<title>Grand Sumo Manager v350', '<title>Grand Sumo Manager v351')
rep("g.live=now-g.up<600000", "g.live=now-g.up<3600000")
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sn354_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
