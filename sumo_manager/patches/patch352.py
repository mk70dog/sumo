# v348 -> v349:二人相撲の同期を最小限に(ゲームのデータを別の Gist に分ける・変わっていなければ読まない・読む間隔・いる印)。中身は patches/sy352_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=348;\nconst SAVE='sumoManager348',SAVE347", "const APPV=349;\nconst SAVE='sumoManager349',SAVE348='sumoManager348',SAVE347")
rep('[SAVE347,SAVE346', '[SAVE348,SAVE347,SAVE346')
rep('<title>Grand Sumo Manager v348', '<title>Grand Sumo Manager v349')
# 一覧は「受け渡しの Gist」(host.json がある)だけ。新しい形には world.txt がない
rep("g.description==='Grand Sumo Manager 二人相撲'&&g.files&&g.files['world.txt']", "g.description==='Grand Sumo Manager 二人相撲'&&g.files&&(g.files['host.json']||g.files['world.txt'])", 2)
# いる印 1 分 → 2 分半
rep("if(now-MP.hbAt<60000)return;", "if(now-MP.hbAt<150000)return;")
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sy352_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
