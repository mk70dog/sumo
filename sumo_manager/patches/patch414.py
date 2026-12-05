# v410 -> v411:独立して始めたとき、ついて来なかった弟子の相談・悩みごとが残らないように(ダルマさん 12-05「独立して元の部屋でついてきていない力士の相談がきている」)
# 中身は patches/dk414_core.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=410;\nconst SAVE='sumoManager410',SAVE409", "const APPV=411;\nconst SAVE='sumoManager411',SAVE410='sumoManager410',SAVE409")
rep('[SAVE409,SAVE408', '[SAVE410,SAVE409,SAVE408')
rep('<title>Grand Sumo Manager v410', '<title>Grand Sumo Manager v411')
js = open(os.path.join(here, 'dk414_core.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
