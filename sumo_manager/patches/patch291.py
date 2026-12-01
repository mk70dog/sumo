# v287 -> v288:縦長の全身の絵を小さな四角で見せるところで、頭が切れていたのを直す(ダルマさん iPad の写真「注目の力士の顔が切れている」→「実施」)。
# 注目選手の札(.osq img)・部屋の会話の吹き出し(.cvb img)・会話の窓(.cvbox .dpsay img)・外部との契約のボタン(.trb)の切り抜きを絵の上の端にそろえる。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=287;\nconst SAVE='sumoManager287',SAVE286", "const APPV=288;\nconst SAVE='sumoManager288',SAVE287='sumoManager287',SAVE286")
rep('[SAVE286,SAVE285', '[SAVE287,SAVE286,SAVE285')
rep('<title>Grand Sumo Manager v287', '<title>Grand Sumo Manager v288')
rep('</body>\n</html>', '<style>/* v288 全身の絵は上の端から切り抜く(頭が切れないように) */.osq img,.cvb img,.cvbox .dpsay img,.trb{object-position:center top}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
