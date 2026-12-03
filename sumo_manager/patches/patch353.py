# v349 -> v350:二人相撲でつながりの知らせが出ているときも上に部屋の名前・設定・タブを並べる。知らせの時刻の言い方の間違いを直す。中身は patches/hd353_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=349;\nconst SAVE='sumoManager349',SAVE348", "const APPV=350;\nconst SAVE='sumoManager350',SAVE349='sumoManager349',SAVE348")
rep('[SAVE348,SAVE347', '[SAVE349,SAVE348,SAVE347')
rep('<title>Grand Sumo Manager v349', '<title>Grand Sumo Manager v350')
rep("function mpAgo(t){if(!t)return '—';", "function mpAgoL(t){if(!t)return '—';")
rep("mpAgo(g.up)", "mpAgoL(g.up)", 2)
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hd353_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
