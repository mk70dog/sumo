# v384 -> v385:①親方の悩みごとがあっても iPad 横の部屋は 1 画面のまま、上の帯を押すと窓で答える(見本 ev1、patches/ev388_ui.js)
#              ②上のタブ 9 個を横いっぱいに均等に(見本 nav1、patches/nav388.css)。ダルマさん「実施」12-05
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=384;\nconst SAVE='sumoManager384',SAVE383", "const APPV=385;\nconst SAVE='sumoManager385',SAVE384='sumoManager384',SAVE383")
rep('[SAVE383,SAVE382', '[SAVE384,SAVE383,SAVE382')
rep('<title>Grand Sumo Manager v384', '<title>Grand Sumo Manager v385')
css = open(os.path.join(here, 'nav388.css'), encoding='utf-8').read()
js = open(os.path.join(here, 'ev388_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<style>' + css + '</style><script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
