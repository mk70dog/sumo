# v316 -> v317:施設を広げた手ごたえを出す(ダルマさん「施設を拡張しても手ごたえがない」→ 案 B「実施」)。
# ①効き目を強める(推定):稽古場 1 段 +4%(1 段目を基準に 5 段で +16%。前は 1 段 +2.5%)、医務室 1 段の手当て +2→+3、食堂 1 段の栄養 +1→+1.5。
# ②表の効果の欄に「いま → 広げると」を数字で出す。③広げたら知らせの窓(何が良くなったか・弟子のひとこと)。④場所明けのニュースに稽古場の効いた分。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=316;\nconst SAVE='sumoManager316',SAVE315", "const APPV=317;\nconst SAVE='sumoManager317',SAVE316='sumoManager316',SAVE315")
rep('[SAVE315,SAVE314', '[SAVE316,SAVE315,SAVE314')
rep('<title>Grand Sumo Manager v316', '<title>Grand Sumo Manager v317')
rep("kf:.96+.025*G.fac.keiko", "kf:.945+.04*G.fac.keiko")
rep("+G.fac.iryo*2+", "+G.fac.iryo*3+")
rep("chkEiy()+G.fac.shoku+", "chkEiy()+G.fac.shoku*1.5+")
rep("FAC[k].d+(k==='shuku'?'(今 '+cap()+' 人まで)':'')", "FAC[k].d+(k==='shuku'?'(今 '+cap()+' 人まで)':'')+facNum(k)")
rep('</body>\n</html>', open(os.path.join(here, 'fac320_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
