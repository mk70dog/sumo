# v346 -> v347:二人相撲の部屋タブで、部屋の名前・設定・タブをいちばん上(帯のすぐ下)に戻す。中身は patches/hd350_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=346;\nconst SAVE='sumoManager346',SAVE345", "const APPV=347;\nconst SAVE='sumoManager347',SAVE346='sumoManager346',SAVE345")
rep('[SAVE345,SAVE344', '[SAVE346,SAVE345,SAVE344')
rep('<title>Grand Sumo Manager v346', '<title>Grand Sumo Manager v347')
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hd350_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
