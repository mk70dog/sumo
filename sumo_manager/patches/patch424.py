# v420 -> v421:二人相撲の最初の画面を左の藍の帯に(見本 two424c)・親が独立なら子も独立(ダルマさん 12-06「両方実施」)。中身は patches/two424_ui.js。
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=420;\nconst SAVE='sumoManager420',SAVE419", "const APPV=421;\nconst SAVE='sumoManager421',SAVE420='sumoManager420',SAVE419")
rep('[SAVE419,SAVE418', '[SAVE420,SAVE419,SAVE418')
rep('<title>Grand Sumo Manager v420', '<title>Grand Sumo Manager v421')
js = open(os.path.join(here, 'two424_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
