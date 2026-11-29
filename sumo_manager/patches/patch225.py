# v221 -> v222:挑戦シナリオ(5 つ)と、部屋の中の人間関係(兄弟子・弟弟子、関取と付け人)(ダルマさん「1 2 3 5」の 3 と 5)。
#   仕組み patches/kd225_core.js(核の部分)、画面 patches/ch225_ui.js・kd225_ui.js。数字は推定。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=221;\nconst SAVE='sumoManager221',SAVE220", "const APPV=222;\nconst SAVE='sumoManager222',SAVE221='sumoManager221',SAVE220")
rep('[SAVE220,SAVE219', '[SAVE221,SAVE220,SAVE219')
rep('<title>Grand Sumo Manager v221', '<title>Grand Sumo Manager v222')
core = open(os.path.join(here, 'kd225_core.js'), encoding='utf-8').read()
rep('/* ========== 画面 ========== */', core + '\n/* ========== 画面 ========== */')
rep("if(isOwn)gm*=coMul(r)*mshF(r,mk);", "if(isOwn)gm*=coMul(r)*mshF(r,mk)*kyoF(r);")
ui = open(os.path.join(here, 'ch225_ui.js'), encoding='utf-8').read() + open(os.path.join(here, 'kd225_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
