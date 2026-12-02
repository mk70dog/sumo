# v320 -> v321:保存データに名前を付けて GitHub に預け、選んで再開する(見本 sg0〜sg3。ダルマさん「実施」)。中身は patches/sg324_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=320;\nconst SAVE='sumoManager320',SAVE319", "const APPV=321;\nconst SAVE='sumoManager321',SAVE320='sumoManager320',SAVE319")
rep('[SAVE319,SAVE318', '[SAVE320,SAVE319,SAVE318')
rep('<title>Grand Sumo Manager v320', '<title>Grand Sumo Manager v321')
rep('</body>\n</html>', open(os.path.join(here, 'sg324_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
