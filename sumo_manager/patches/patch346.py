# v342 -> v343:①新弟子の絵(開いた候補の左の札を絵に。見本 a)②遅咲き(素質 B 以下にまれに化ける子)③二人相撲の帯に合言葉とコピー。中身は patches/sc346_ui.js
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=342;\nconst SAVE='sumoManager342',SAVE341", "const APPV=343;\nconst SAVE='sumoManager343',SAVE342='sumoManager342',SAVE341")
rep('[SAVE341,SAVE340', '[SAVE342,SAVE341,SAVE340')
rep('<title>Grand Sumo Manager v342', '<title>Grand Sumo Manager v343')
rep("'<div class=\"card\" style=\"cursor:default\"><div class=\"fuda\" style=\"font-size:17px\">'+esc(r.home)+'</div>",
    "'<div class=\"card\" style=\"cursor:default\">'+(typeof scFuda==='function'?scFuda(p):'<div class=\"fuda\" style=\"font-size:17px\">'+esc(r.home)+'</div>')+'")
rep("'<div>取り口:'+(p.v>=2?styleName(r):'?')", "(typeof blHTML==='function'?blHTML(p):'')+'<div>取り口:'+(p.v>=2?styleName(r):'?')")
rep("'<span class=\"mpt\">受け取り '+mpTime(MP.lastRx)+'</span></div>';}",
    "(code&&code!=='作成中'?'<span class=\"mpcode\">合言葉 <b>'+esc(code)+'</b><button class=\"btn sm\" onclick=\"event.stopPropagation();mpCopyC(\\''+esc(code)+'\\')\">コピー</button></span>':'')+'<span class=\"mpt\">受け取り '+mpTime(MP.lastRx)+'</span></div>';}")
js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sc346_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
