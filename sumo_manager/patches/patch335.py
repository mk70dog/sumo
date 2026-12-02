# v331 -> v332:同じ力士が育つ「成長の 6 枚」を入れる(ダルマさん「実施」)。中身は patches/vp335_ui.js、絵は data/vari335.json(tools/mkvari335.py で作る)。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=331;\nconst SAVE='sumoManager331',SAVE330", "const APPV=332;\nconst SAVE='sumoManager332',SAVE331='sumoManager331',SAVE330")
rep('[SAVE330,SAVE329', '[SAVE331,SAVE330,SAVE329')
rep('<title>Grand Sumo Manager v331', '<title>Grand Sumo Manager v332')
data = open(os.path.join(root, 'data', 'vari335.json'), encoding='utf-8').read()
js = open(os.path.join(here, 'vp335_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>var VARI=' + data + ';\n' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
