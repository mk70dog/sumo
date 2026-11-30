# v245 -> v246:取組の前の札(.ito / .itm)の四股名が、全画面の横長(v244)で 2 列に折り返すのを直す(ダルマさん「四股名は縦書きで折り返さない」・iPad の写真)。
#   字の大きさが札の幅(cqw)だけで決まっていたので、横長になると字が大きすぎて縦に入りきらなかった。高さ(cqh)でも上限をかけ、四股名は折り返さず、長い四股名は字を小さくして 1 列に入れる。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=245;\nconst SAVE='sumoManager245',SAVE244", "const APPV=246;\nconst SAVE='sumoManager246',SAVE245='sumoManager245',SAVE244")
rep('[SAVE244,SAVE243', '[SAVE245,SAVE244,SAVE243')
rep('<title>Grand Sumo Manager v245', '<title>Grand Sumo Manager v246')
rep("""<div class="nm">'+esc(E.n)+'</div>""", """<div class="nm" style="--n:'+Math.max(4,E.n.length)+'">'+esc(E.n)+'</div>""")
rep("""<div class="nm">'+esc(W.n)+'</div>""", """<div class="nm" style="--n:'+Math.max(4,W.n.length)+'">'+esc(W.n)+'</div>""")
css = ('<style>/* v246 取組の前の札:高さでも字の大きさを抑え、四股名は折り返さない */'
       '.ito{container-type:size}'
       '.itm .nm{white-space:nowrap;font-size:min(14cqw,16.5cqh,calc(78cqh / var(--n,4)))}'
       '.itm .rc{white-space:nowrap;font-size:min(5.6cqw,6.6cqh)}'
       '.itm .rk{font-size:min(5.2cqw,6.1cqh)}</style>\n')
rep('</body>\n</html>', css + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
