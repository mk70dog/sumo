# v247 -> v248:全画面の再生の東西の札で、力士の絵が縦に伸びていたのを直す(ダルマさん「画像が伸びている」・iPad の写真)。
#   v247 で札を縦書きにしたとき、札の中身を上下いっぱいに伸ばす指定(align-items:stretch)にしたため、絵まで縦に伸びた。
#   絵だけは伸ばさず、元の縦横の比のまま上下の真ん中に置く。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=247;\nconst SAVE='sumoManager247',SAVE246", "const APPV=248;\nconst SAVE='sumoManager248',SAVE247='sumoManager247',SAVE246")
rep('[SAVE246,SAVE245', '[SAVE247,SAVE246,SAVE245')
rep('<title>Grand Sumo Manager v247', '<title>Grand Sumo Manager v248')
css = ('<style>/* v248 東西の札の絵を伸ばさない */'
       '#fsov .wcc img{align-self:center;height:auto;object-fit:contain}'
       '#fsov .wcc .noimg{align-self:center}</style>\n')
rep('</body>\n</html>', css + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
