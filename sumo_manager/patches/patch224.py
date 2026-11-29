# v220 -> v221:土俵の場面(懸賞・物言い・座布団・実況のひとこと)と番付編成会議の日(ダルマさん「1 2 3 5」→ 設計案 →「実施」。1 と 2 をこの版で)。
#   仕組み patches/cm224_core.js(核の部分)、画面 patches/cm224_ui.js。数字は推定(出典は部品の頭に)。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=220;\nconst SAVE='sumoManager220',SAVE219", "const APPV=221;\nconst SAVE='sumoManager221',SAVE220='sumoManager220',SAVE219")
rep('[SAVE219,SAVE218', '[SAVE220,SAVE219,SAVE218')
rep('<title>Grand Sumo Manager v220', '<title>Grand Sumo Manager v221')
core = open(os.path.join(here, 'cm224_core.js'), encoding='utf-8').read()
rep('/* ========== 画面 ========== */', core + '\n/* ========== 画面 ========== */')
# 懸賞の収入:取組ごとの本数(幕内)、1 本 6 万円
rep("const kn=Math.round((r.d===0?rc.w*", "const kn=(r.d===0&&r.ksnB!=null)?r.ksnB:Math.round((r.d===0?rc.w*")
rep("const inc=sal+hos+te+kn*3;", "const inc=sal+hos+te+kn*6;")
rep("'懸賞 '+r.inc.kn+' 本(手取り '+man(r.inc.kn*3)+')・'", "'懸賞 '+r.inc.kn+' 本('+man(r.inc.kn*6)+'、1 本 6 万円)・'")
# 結果の札・次の取組の札
rep("(x.win?' に':' の'+esc(x.b.k)+'に')+'</span><span class=\"fz\">対 '", "(x.win?' に':' の'+esc(x.b.k)+'に')+(typeof cmTag==='function'?cmTag(x.b,x.win):'')+'</span><span class=\"fz\">対 '")
rep("+rvTag(a,o)+(typeof omTag==='function'?omTag(a,o):'')+kenH(a,o)+", "+rvTag(a,o)+(typeof omTag==='function'?omTag(a,o):'')+(typeof cmPre==='function'?cmPre(a,o):'')+kenH(a,o)+")
# 部屋の画面の中で流れる一番にも実況のひとこと
rep("dhHTML('dhi',x.b,0)", "dhHTML('dhi',x.b,1)")
# 物言いのある一番は、結果を伏せるのを場面のあとまで
rep("setTimeout(()=>{if(G)seen(k);},5400);", "setTimeout(()=>{if(G)seen(k);},b&&b.mono?9200:5400);")
ui = open(os.path.join(here, 'cm224_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
