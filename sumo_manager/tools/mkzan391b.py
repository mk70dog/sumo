# ざんばらの残り(ダルマさん 12-05「まとめて10人づつ」)を 1 回 10 人に組み直す。
# 見本の束:上の組=1〜5 番(新弟子/ちょんまげ の 2 段)、下の組=6〜10 番(同じ)。描いてもらう絵は 2 段×5 列。
# usage: python3 tools/mkzan391b.py → data/src/zan391/ref_t01〜.jpg、list10.json、docs/gemini_zan391b.txt
import os, json
from PIL import Image, ImageDraw, ImageFont
D = 'data/src/age368/'; O = 'data/src/zan391/'
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: F = None
R5 = json.load(open(O + 'list.json'))
ids = [p for g in R5 for p in g if not os.path.exists(D + p + '_z.jpg')]
R = [ids[k:k + 10] for k in range(0, len(ids), 10)]
json.dump(R, open(O + 'list10.json', 'w'))
h = 360; cw = 170
for k, g in enumerate(R, 1):
    out = Image.new('RGB', (5 * (cw + 10) + 10, 2 * (2 * h + 14 + 50) + 20), 'white'); d = ImageDraw.Draw(out)
    for n, p in enumerate(g):
        blk, col = divmod(n, 5); x = 10 + col * (cw + 10); y0 = 10 + blk * (2 * h + 14 + 60)
        d.text((x + cw // 2 - 12, y0), str(n + 1), fill='black', font=F)
        for row, s in enumerate('12'):
            im = Image.open(D + '%s_%s.jpg' % (p, s)).convert('RGB'); im = im.resize((round(im.width * h / im.height), h))
            if im.width > cw: im = im.crop(((im.width - cw) // 2, 0, (im.width - cw) // 2 + cw, h))
            out.paste(im, (x + (cw - im.width) // 2, y0 + 42 + row * (h + 14)))
    out.save(O + 'ref_t%02d.jpg' % k, quality=88)
def txt(n):
    top = '上の組に1〜5番、下の組に6〜%d番' % n if n > 5 else '1〜%d番' % n
    lay = '縦2段×横5列にカードを並べ、上の段に左から1〜5番、下の段に左から6〜%d番を置いてください' % n if n > 5 else '横1列に%d枚のカードを並べてください' % n
    return ('添付の見本の束には、%d人の力士が番号つきで並んでいます(%s)。どの組も、同じ列が同じ人で、上が入門したばかりの姿、下がちょんまげを結った数年後の姿です。この%d人の「その間の時期」(入門して1〜2年・19歳くらい)の姿を、見本とまったく同じ描き方で1人1枚ずつ描いてください。\n' % (n, top, n) +
     '・1枚の画像に、%s。カードの間は白いすき間をはっきりあけてください。カードの上や下や中に、数字や字を書かないでください。\n' % lay +
     '・顔(目・鼻・口・眉・ほくろ)、肌の色、髪の色、背の高さは、見本の束の同じ番号の人とそろえてください。%d人とも別の人のまま、ほかの人の顔と混ぜないでください。\n' % n +
     '・髪:のばしている途中で、まだまげは結えない。肩にかからないくらいの長さの髪を、結ばずにそのまま下ろしている(ざんばら髪)。頭の上に結び目・お団子・ちょんまげは描かない。\n'
     '・体:同じ番号の人の、入門したばかりの姿とちょんまげの姿の間くらいの太さ。\n'
     '・描き方は見本と同じ浮世絵・木版画風の黒い輪郭線と平らな塗り、古い紙の枠と細い線、上の紺の帯、背景は砂の土俵とうしろの俵。顔の描き方も見本と同じにし、漫画・アニメのようにしない。\n'
     '・正面を向いて立つ全身。頭から足の先まで枠の中に入れる。カードは見本と同じ縦長で、大きさと足もとの位置はそろえる。\n'
     '・まわしは見本と同じ紺色の木綿の稽古まわし。字、名前、絵柄、ロゴは入れない。')
T = ['ジェミニへの依頼書:ざんばらの残り %d 人(1 回 10 人 × %d 回)。2026-12-05。ダルマさん「まとめて10人づつ」。添付 data/src/zan391/ref_tNN.jpg。切り分け:python3 tools/cutzan391.py 絵 t回(10 人用の表 list10.json)。' % (len(ids), len(R)), '']
for k, g in enumerate(R, 1):
    T += ['=' * 30, '第T%d回(%s〜%s。見本の束 ref_t%02d.jpg)' % (k, g[0], g[-1], k), '=' * 30, txt(len(g)), '']
open('docs/gemini_zan391b.txt', 'w', encoding='utf-8').write('\n'.join(T))
print(len(ids), [len(g) for g in R])
