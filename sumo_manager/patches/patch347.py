# v343 -> v344:二人相撲で、同じ GitHub の鍵ならゲームを一覧から選んで参加できる(合言葉なし)。中身は patches/mj347_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=343;\nconst SAVE='sumoManager343',SAVE342", "const APPV=344;\nconst SAVE='sumoManager344',SAVE343='sumoManager343',SAVE342")
rep('[SAVE342,SAVE341', '[SAVE343,SAVE342,SAVE341')
rep('<title>Grand Sumo Manager v343', '<title>Grand Sumo Manager v344')
rep("""'<button class="st-dok" onclick="UI.mpJoin=1;render()"><b>合言葉で参加</b><small>子になる</small></button>'+
  (UI.mpJoin?'<div class="mpkey">""", """'<button class="st-dok" onclick="UI.mpJoin=1;MPL.st=\\'idle\\';render()"><b>参加する</b><small>子になる</small></button>'+
  (UI.mpJoin&&typeof mpListHTML==='function'?mpListHTML():'')+(UI.mpJoin?'<div class="mpkey">""")
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mj347_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
