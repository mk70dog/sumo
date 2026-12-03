# v344 -> v345:二人相撲の子の画面に「終了(トップへ)」「ほかのゲームを選び直す」、参加の一覧に「親が開いていません」。中身は patches/mq348_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=344;\nconst SAVE='sumoManager344',SAVE343", "const APPV=345;\nconst SAVE='sumoManager345',SAVE344='sumoManager344',SAVE343")
rep('[SAVE343,SAVE342', '[SAVE344,SAVE343,SAVE342')
rep('<title>Grand Sumo Manager v344', '<title>Grand Sumo Manager v345')
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mq348_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
