# v241 -> v242:本場所の「取組板・星取表」の真ん中の欄(トップの力士名など)の字が、暗い色の組(漆黒など)で白っぽくなって読めないのを直す(ダルマさん「真ん中の文字が見えない」)。
#   真ん中の欄は地が明るい色(#fbf6ea)なのに字の色を決めていなかったため、組の字の色(白っぽい・緑)がそのまま出ていた。字の色を濃い色に決める。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=241;\nconst SAVE='sumoManager241',SAVE240", "const APPV=242;\nconst SAVE='sumoManager242',SAVE241='sumoManager241',SAVE240")
rep('[SAVE240,SAVE239', '[SAVE241,SAVE240,SAVE239')
rep('<title>Grand Sumo Manager v241', '<title>Grand Sumo Manager v242')
css = '<style>/* v242 取組板・星取表の真ん中の欄の字の色(明るい地に濃い字) */.hsn .mid{color:#1a140c!important}.hsn .mid .big{color:#1a140c!important}.hsn .mid .mn{color:#2a2116!important}.hsn .mid .s{color:#4a3f30!important}.hsn .mid .t{color:#6b4e16!important;border-color:#a8823c!important}</style>\n'
rep('</body>\n</html>', css + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
