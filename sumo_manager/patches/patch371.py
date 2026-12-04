# v367 -> v368:力士タブの弟子の札に小さな顔の絵(ダルマさん「弟子のパネルにも小さな画像を表示」→ 見本 scr7・scr8 →「scr8(縦の名札の上)」12-04)
# 顔は、新弟子の札から入った弟子(r.gp)はその顔の絵、ほかは札を開いたときの全身の絵(piOfR)の顔のあたり。画面は patches/rk371_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=367;\nconst SAVE='sumoManager367',SAVE366", "const APPV=368;\nconst SAVE='sumoManager368',SAVE367='sumoManager367',SAVE366")
rep('[SAVE366,SAVE365', '[SAVE367,SAVE366,SAVE365')
rep('<title>Grand Sumo Manager v367', '<title>Grand Sumo Manager v368')
js = open(os.path.join(here, 'rk371_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
