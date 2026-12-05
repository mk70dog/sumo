# v416 -> v417:上の稽古の帯(「稽古 第○週」と「1 週間を過ごす」の帯 .hbp.hbt.line)を濃いダークグレーに(ダルマさん 12-06「グレーの帯をダークグレーに変える」→ 見本 dg420 の 2)。
# 灰 rgb(74,72,69) → #26241f。帯の中の週の四角(.daybar i)が見えなくなるので、四角の地を少し明るく(#3a372f)して枠を付けた。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=416;\nconst SAVE='sumoManager416',SAVE415", "const APPV=417;\nconst SAVE='sumoManager417',SAVE416='sumoManager416',SAVE415")
rep('[SAVE415,SAVE414', '[SAVE416,SAVE415,SAVE414')
rep('<title>Grand Sumo Manager v416', '<title>Grand Sumo Manager v417')
rep('</body>\n</html>', '<style id="dg420">/* v417 上の稽古の帯をダークグレーに */html body .hbp.hbt.line{background-color:#26241f!important}html body .hbp.hbt.line .daybar i:not(.now){background:#3a372f!important;border-color:#5e5546!important}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
