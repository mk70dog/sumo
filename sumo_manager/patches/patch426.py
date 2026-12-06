# v422 -> v423:埋め込みの字(使う字だけに減らしたフォント)にない字が細く出るのを直す(ダルマさん 12-06「他でもたまにある 自分でつけた四股名など 改善できる？」)
# 同じ名前のフォントの「前」に、端末の太い字(local)を同じ名前で置く。ブラウザは後ろ(埋め込み)から先に字をさがし、ない字だけ前(端末)の字で出す。
#   Dela(太い見出し)→ ヒラギノ角ゴ W8/W7・Noto Sans CJK Black、ZMG(丸ゴシック)→ ヒラギノ丸ゴ W4・角ゴ W6、SMin(明朝)・YSk(筆)→ ヒラギノ明朝 W6・Noto Serif CJK Bold。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=422;\nconst SAVE='sumoManager422',SAVE421", "const APPV=423;\nconst SAVE='sumoManager423',SAVE422='sumoManager422',SAVE421")
rep('[SAVE421,SAVE420', '[SAVE422,SAVE421,SAVE420')
rep('<title>Grand Sumo Manager v422', '<title>Grand Sumo Manager v423')
L = lambda *n: ','.join('local("%s")' % x for x in n)
GOTH_H = L('HiraginoSans-W8','Hiragino Sans W8','HiraginoSans-W7','Hiragino Sans W7','HiraKakuStdN-W8','NotoSansCJKjp-Black','Noto Sans CJK JP Black')
MARU4 = L('HiraMaruProN-W4','Hiragino Maru Gothic ProN W4','HiraginoSans-W4','NotoSansCJKjp-Regular','Noto Sans CJK JP Regular')
MARU7 = L('HiraginoSans-W6','Hiragino Sans W6','HiraMaruProN-W4','NotoSansCJKjp-Bold','Noto Sans CJK JP Bold')
MIN4 = L('HiraMinProN-W3','Hiragino Mincho ProN W3','NotoSerifCJKjp-Regular','Noto Serif CJK JP Regular')
MIN7 = L('HiraMinProN-W6','Hiragino Mincho ProN W6','NotoSerifCJKjp-Bold','Noto Serif CJK JP Bold')
fb = ("@font-face{font-family:'SMin';src:%s;font-weight:400}@font-face{font-family:'SMin';src:%s;font-weight:700}"
      "@font-face{font-family:'ZMG';src:%s;font-weight:400}@font-face{font-family:'ZMG';src:%s;font-weight:700}"
      "@font-face{font-family:'YSk';src:%s;font-weight:400}@font-face{font-family:'YSk';src:%s;font-weight:700}") % (MIN4, MIN7, MARU4, MARU7, MIN7, MIN7)
rep('<style id="fonts">', '<style id="fonts">/* v423 埋め込みにない字だけ端末の字で */' + fb)
rep('<style id="fontDela">', '<style id="fontDela">@font-face{font-family:Dela;src:%s}' % GOTH_H)
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
