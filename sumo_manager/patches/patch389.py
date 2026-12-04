# v385 -> v386:部屋タブの上の「稽古を決める」ボタンを外す(ダルマさん「稽古を決める は必要？」→「実施」12-05)。押すと稽古タブへ移るだけで、上の「稽古」タブと同じだった。帯が細くなるので横いっぱいに広げる。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=385;\nconst SAVE='sumoManager385',SAVE384", "const APPV=386;\nconst SAVE='sumoManager386',SAVE385='sumoManager385',SAVE384")
rep('[SAVE384,SAVE383', '[SAVE385,SAVE384,SAVE383')
rep('<title>Grand Sumo Manager v385', '<title>Grand Sumo Manager v386')
rep('<button class="btn" onclick="go(\\\'keiko\\\')">稽古を決める</button>', '', 2)
# ボタンが 1 つ減って上の帯が細くなるので、帯を横いっぱいに広げる
rep('</body>\n</html>', '<style>/* v386 上の帯を横いっぱいに */.hbout>.hbp{flex:1 1 auto}.hbout>.hbp .hbln{width:100%}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
