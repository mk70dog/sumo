# v326 -> v327:タブは画面ごとの切り替えだけにする(ダルマさん「タブ 画面ごとの切り替えだけにする」)。中身は patches/pv330_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=326;\nconst SAVE='sumoManager326',SAVE325", "const APPV=327;\nconst SAVE='sumoManager327',SAVE326='sumoManager326',SAVE325")
rep('[SAVE325,SAVE324', '[SAVE326,SAVE325,SAVE324')
rep('<title>Grand Sumo Manager v326', '<title>Grand Sumo Manager v327')
rep('</body>\n</html>', open(os.path.join(here, 'pv330_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
