# v322 -> v323:経営タブの見直し・マネージャーの助言・借り入れ・新しい施設と設定・施設の絵(見本 ks1〜ks4。ダルマさん「実施」「お任せで実施」)。中身は patches/ke326_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=322;\nconst SAVE='sumoManager322',SAVE321", "const APPV=323;\nconst SAVE='sumoManager323',SAVE322='sumoManager322',SAVE321")
rep('[SAVE321,SAVE320', '[SAVE322,SAVE321,SAVE320')
rep('<title>Grand Sumo Manager v322', '<title>Grand Sumo Manager v323')
rep('</body>\n</html>', open(os.path.join(here, 'ke326_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
