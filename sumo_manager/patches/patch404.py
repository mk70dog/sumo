# v400 -> v401:本場所タブを見やすく(見本 bs404b、ダルマさん「b」12-05)。中身は patches/bs404_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=400;\nconst SAVE='sumoManager400',SAVE399", "const APPV=401;\nconst SAVE='sumoManager401',SAVE400='sumoManager400',SAVE399")
rep('[SAVE399,SAVE398', '[SAVE400,SAVE399,SAVE398')
rep('<title>Grand Sumo Manager v400', '<title>Grand Sumo Manager v401')
js = open(os.path.join(here, 'bs404_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
