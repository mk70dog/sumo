# 日本の新しい力士(gemini_jp374)の第 k 回の 8 人(入門したて pNNN_1)を 2 段×4 列に並べ、上に 1〜8 の番号を付けた見本の束。
# ちょんまげ姿を頼むときに添付する(ダルマさん「この8人で髷を結ったら？」2026-12-04)。
# usage: python3 tools/mkrefj.py 1 → data/src/jp374/ref_j01.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
except Exception: F = None
for k in [int(x) for x in sys.argv[1:]]:
    ps = [101 + 8 * (k - 1) + i for i in range(8)]
    ims = [Image.open('data/src/age368/p%03d_1.jpg' % p).convert('RGB') for p in ps]
    h = 480; ims = [i.resize((round(i.width * h / i.height), h)) for i in ims]
    cw = max(i.width for i in ims)
    out = Image.new('RGB', (4 * cw + 50, 2 * (h + 50) + 10), 'white'); d = ImageDraw.Draw(out)
    for n, i in enumerate(ims):
        x = 10 + (n % 4) * (cw + 10); y = 10 + (n // 4) * (h + 50)
        d.text((x + cw // 2 - 9, y), str(n + 1), fill='black', font=F)
        out.paste(i, (x + (cw - i.width) // 2, y + 42))
    out.save('data/src/jp374/ref_j%02d.jpg' % k, quality=90); print('ref_j%02d' % k, ps[0], ps[-1])
