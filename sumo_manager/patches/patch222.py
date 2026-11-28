# v218 -> v219:遊びの手応え(ダルマさん「1〜2 年遊んだが今ひとつ。なぜ?」→ 理由と案 A〜E →「全て実施」)。
#   A 今場所の目標と 1 年の章、B 大きな決断(けがを押して出るか・逸材の取り合い・横綱大関の胸を借りる)、C 小さい部屋の見せ場、
#   D ライバル部屋、E 早送り(次の出来事まで・見せ場の日まで)。仕組み patches/om222_core.js、画面 patches/om222_ui.js。数字はすべて推定。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=218;\nconst SAVE='sumoManager218',SAVE217", "const APPV=219;\nconst SAVE='sumoManager219',SAVE218='sumoManager218',SAVE217")
rep('[SAVE217,SAVE216', '[SAVE218,SAVE217,SAVE216')
rep('<title>Grand Sumo Manager v218', '<title>Grand Sumo Manager v219')
core = open(os.path.join(here, 'om222_core.js'), encoding='utf-8').read()
rep('/* ========== 画面 ========== */', core + '\n/* ========== 画面 ========== */')
rep("+rvTag(a,o)+kenH(a,o)+", "+rvTag(a,o)+(typeof omTag==='function'?omTag(a,o):'')+kenH(a,o)+")
rep("+esc(x.m.rkS)+'</span><br><span class=\"rsv\">'", "+esc(x.m.rkS)+'</span>'+(x.b.mb?'<span class=\"mbt\">'+esc(x.b.mb)+'</span>':'')+'<br><span class=\"rsv\">'")
ui = open(os.path.join(here, 'om222_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
