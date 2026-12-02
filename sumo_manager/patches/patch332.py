# v328 -> v329:部屋付き親方の付きっきりを見つけやすく(稽古タブの帯をひらいておく・スタッフのカードにも担当)。中身は patches/co332_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=328;\nconst SAVE='sumoManager328',SAVE327", "const APPV=329;\nconst SAVE='sumoManager329',SAVE328='sumoManager328',SAVE327")
rep('[SAVE327,SAVE326', '[SAVE328,SAVE327,SAVE326')
rep('<title>Grand Sumo Manager v328', '<title>Grand Sumo Manager v329')
rep('</body>\n</html>', open(os.path.join(here, 'co332_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
