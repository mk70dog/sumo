# 化粧まわし・浴衣を 8 人ずつ頼む見本の束(ダルマさん「8人でやってみる」2026-12-04)。
# 化粧まわしの第 k 回と第 k+1 回(k は偶数 10,12,...,24)の 8 人の「中(若手)」の絵を 2 段×4 列に並べ、上に 1〜8 の番号。
# usage: python3 tools/mkref8.py 10 12 ... → data/src/age368/ref_k8_KK.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
D = 'data/src/age368'
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
except Exception: F = None
for k in [int(x) for x in sys.argv[1:]]:
    ps = [4 * k - 3 + i for i in range(8)]
    ims = [Image.open('%s/p%03d_2.jpg' % (D, p)).convert('RGB') for p in ps]
    h = 460; ims = [i.resize((round(i.width * h / i.height), h)) for i in ims]
    cw = max(i.width for i in ims)
    out = Image.new('RGB', (4 * cw + 50, 2 * (h + 50) + 10), 'white'); d = ImageDraw.Draw(out)
    for n, i in enumerate(ims):
        x = 10 + (n % 4) * (cw + 10); y = 10 + (n // 4) * (h + 50)
        d.text((x + cw // 2 - 8, y), str(n + 1), fill='black', font=F)
        out.paste(i, (x + (cw - i.width) // 2, y + 40))
    out.save('%s/ref_k8_%02d.jpg' % (D, k), quality=90); print('ref_k8_%02d' % k, ps[0], ps[-1])
