# v222 -> v223:育てる手応え(ダルマさん「ダビスタ・FM にはハマったが sumo は何かが違う」→ 案 A 育て方の設計・B 愛弟子・C 発見できる法則 →「全部 全てがハマった時は突き抜ける状態にする」)。
#   仕組み patches/ik226_core.js(核の部分)、画面 patches/ik226_ui.js。数字はすべて推定。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=222;\nconst SAVE='sumoManager222',SAVE221", "const APPV=223;\nconst SAVE='sumoManager223',SAVE222='sumoManager222',SAVE221")
rep('[SAVE221,SAVE220', '[SAVE222,SAVE221,SAVE220')
rep('<title>Grand Sumo Manager v222', '<title>Grand Sumo Manager v223')
core = open(os.path.join(here, 'ik226_core.js'), encoding='utf-8').read()
rep('/* ========== 画面 ========== */', core + '\n/* ========== 画面 ========== */')
rep("if(isOwn)gm*=coMul(r)*mshF(r,mk)*kyoF(r);", "if(isOwn)gm*=coMul(r)*mshF(r,mk)*kyoF(r)*dsF(r);")
rep("*((r.bf||0)>.33?1.15:1)*H.injMul*injProne(r);", "*((r.bf||0)>.33?1.15:1)*H.injMul*injProne(r)*(isOwn?dsInj(r):1);")
rep("for(const r of L){let p=0.00080*(1+(50-r.tr)/40)*pf*", "for(const r of L){let p=0.00080*(1+(50-r.tr)/40)*pf*dsSc(r)*")
ui = open(os.path.join(here, 'ik226_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + ui + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
