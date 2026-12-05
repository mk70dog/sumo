# v397 -> v398:弟子の取り合い(見本 tr401、ダルマさん「2人相撲の際に弟子の取り合いを面白くしたい」→ 設計案 →「実施」→ 見本 →「実施」12-05)。中身は patches/tr401_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=397;\nconst SAVE='sumoManager397',SAVE396", "const APPV=398;\nconst SAVE='sumoManager398',SAVE397='sumoManager397',SAVE396")
rep('[SAVE396,SAVE395', '[SAVE397,SAVE396,SAVE395')
rep('<title>Grand Sumo Manager v397', '<title>Grand Sumo Manager v398')
js = open(os.path.join(here, 'tr401_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
