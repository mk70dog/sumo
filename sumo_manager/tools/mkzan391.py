# ざんばらの絵がない力士(p001〜p118 の 118 人)に、ざんばらだけをジェミニで描いてもらう(ダルマさん 12-05「ざんばらがない力士をざんばらだけジェミニで作成する」)。
# 1 回 5 人(10 人だと顔が変わるため)。見本の束:上の段=新弟子(pNNN_1)、下の段=ちょんまげ(pNNN_2)、同じ列が同じ人。番号 1〜5。
# usage: python3 tools/mkzan391.py → data/src/zan391/ref_zNN.jpg(24 枚)と docs/gemini_zan391.txt、data/src/zan391/list.json
import os, json
from PIL import Image, ImageDraw, ImageFont
D = 'data/src/age368/'; O = 'data/src/zan391/'
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: F = None
ids = sorted({f.split('_')[0] for f in os.listdir(D) if f.startswith('p') and f[1:4].isdigit()})
ids = [i for i in ids if not os.path.exists(D + i + '_z.jpg') and os.path.exists(D + i + '_1.jpg') and os.path.exists(D + i + '_2.jpg')]
R = [ids[k:k + 5] for k in range(0, len(ids), 5)]
json.dump(R, open(O + 'list.json', 'w'), ensure_ascii=False)
for k, g in enumerate(R, 1):
    h = 420; cw = 200
    out = Image.new('RGB', (len(g) * (cw + 10) + 10, 2 * h + 110), 'white'); d = ImageDraw.Draw(out)
    for n, p in enumerate(g):
        x = 10 + n * (cw + 10)
        d.text((x + cw // 2 - 9, 6), str(n + 1), fill='black', font=F)
        for row, s in enumerate('12'):
            im = Image.open(D + '%s_%s.jpg' % (p, s)).convert('RGB'); im = im.resize((round(im.width * h / im.height), h))
            if im.width > cw: im = im.crop(((im.width - cw) // 2, 0, (im.width - cw) // 2 + cw, h))
            out.paste(im, (x + (cw - im.width) // 2, 46 + row * (h + 14)))
    out.save(O + 'ref_z%02d.jpg' % k, quality=88)
T = ['ジェミニへの依頼書:ざんばらの絵がない力士 %d 人のざんばら姿(1 回 5 人 × %d 回)。2026-12-05 Claude 作成。ダルマさん「ざんばらがない力士をざんばらだけジェミニで作成する」。' % (len(ids), len(R)),
     '・毎回、新しいチャットで見本の束 data/src/zan391/ref_zNN.jpg を 1 枚だけ添付し、「第○回」の文を貼る。',
     '・字が入ったら「絵の中にも外にも字を入れないでください。ほかは変えないで」、顔が違ったら「○番の人の顔を見本の束の○番の人にそろえてください。ほかは変えないで」、まげを結っていたら「○番の人はまげを結わず、髪を下ろしたままにしてください。ほかは変えないで」。',
     '・届いた絵は python3 tools/cutzan391.py 絵 回の番号 で切り分ける(data/src/age368/pNNN_z.jpg)。', '']
for k, g in enumerate(R, 1):
    T += ['=' * 30, '第%d回(%s〜%s。見本の束 ref_z%02d.jpg)' % (k, g[0], g[-1], k), '=' * 30,
          '添付の見本の束には、%d人の力士が番号つきで並んでいます。同じ列が同じ人で、上の段が入門したばかりの姿、下の段がちょんまげを結った数年後の姿です。この%d人の「その間の時期」(入門して1〜2年・19歳くらい)の姿を、見本とまったく同じ描き方で1人1枚ずつ描いてください。' % (len(g), len(g)),
          '・1枚の画像に、横1列に%d枚のカードを並べ、見本の束と同じ番号の順(左から1〜%d番)にしてください。カードの間は白いすき間をはっきりあけてください。カードの上や下や中に、数字や字を書かないでください。' % (len(g), len(g)),
          '・顔(目・鼻・口・眉・ほくろ)、肌の色、髪の色、背の高さは、見本の束の同じ番号の人とそろえてください。別の人にしないでください。',
          '・髪:のばしている途中で、まだまげは結えない。肩にかからないくらいの長さの髪を、結ばずにそのまま下ろしている(ざんばら髪)。頭の上に結び目・お団子・ちょんまげは描かない。',
          '・体:上の段と下の段の間くらいの太さ。',
          '・描き方は見本と同じ浮世絵・木版画風の黒い輪郭線と平らな塗り、古い紙の枠と細い線、背景は砂の土俵とうしろの俵。顔の描き方も見本と同じにし、漫画・アニメのようにしない。',
          '・正面を向いて立つ全身。頭から足の先まで枠の中に入れる。%d枚ともカードの大きさと足もとの位置は同じにする。' % len(g),
          '・まわしは見本と同じ紺色の木綿の稽古まわし。字、名前、絵柄、ロゴは入れない。', '']
open('docs/gemini_zan391.txt', 'w', encoding='utf-8').write('\n'.join(T))
print(len(ids), 'people', len(R), 'rounds')
