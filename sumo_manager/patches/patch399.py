# v395 -> v396:不具合直し(ダルマさん 12-05 の iPad mini の写真 2 枚)
# ① 上の帯(部屋名・日付・ボタン・資金など)が iPad の字だと画面より広くなり、全部のタブで横にずれて右に黒い所が出た → 部屋名を縮めて(…で切る)、それでも入らなければ 2 行に折り返す。
# ② 会話で、トレーナーの「西上尾の肘は、あと 5 週ほどみてください」に親方が「数字で見られるのは助かる」と答えていた → けがの話の見分けに 肘・膝・腰・肩・足首などと「〜週ほどみて」を足す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=395;\nconst SAVE='sumoManager395',SAVE394", "const APPV=396;\nconst SAVE='sumoManager396',SAVE395='sumoManager395',SAVE394")
rep('[SAVE394,SAVE393', '[SAVE395,SAVE394,SAVE393')
rep('<title>Grand Sumo Manager v395', '<title>Grand Sumo Manager v396')
rep("else if(/痛|けが|治療|治し|土俵に立てない|戻りたい/.test(ln)){", "else if(/痛|けが|治療|治し|土俵に立てない|戻りたい|肘|膝|腰|肩|足首|手首|首|指|週ほどみて|休ませ/.test(ln)){")
rep('</body>\n</html>', '<style id="hdrfix396">#hdr .row{flex-wrap:wrap;row-gap:4px}#hdr .row>.title{min-width:0;overflow:hidden;text-overflow:ellipsis}#hdr .row>.title small{white-space:nowrap}html,body{max-width:100%}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
