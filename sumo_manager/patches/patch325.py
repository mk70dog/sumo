# v321 -> v322:記録タブを見やすく(見本 kr2。ダルマさん「kr2 で実施」)。中身は patches/kr325_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=321;\nconst SAVE='sumoManager321',SAVE320", "const APPV=322;\nconst SAVE='sumoManager322',SAVE321='sumoManager321',SAVE320")
rep('[SAVE320,SAVE319', '[SAVE321,SAVE320,SAVE319')
rep('<title>Grand Sumo Manager v321', '<title>Grand Sumo Manager v322')
rep('</body>\n</html>', open(os.path.join(here, 'kr325_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
