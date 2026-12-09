# 新弟子 20 人(gemini_uk497)の第 k 回の 10 人(pNNN_1)を 2 段×5 列に並べ、上に 1〜10 の番号を付けた見本の束。ちょんまげ姿を頼むときに添付する。
# usage: python3 tools/mkrefuk497.py 1 2 → data/src/uk497/ref_uk1.jpg・ref_uk2.jpg
import sys
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30)
for k in [int(x) for x in sys.argv[1:]]:
    ps = [219 + 10 * (k - 1) + i for i in range(10)]
    ims = [Image.open('data/src/age368/p%03d_1.jpg' % p).convert('RGB') for p in ps]
    h = 480; ims = [i.resize((round(i.width * h / i.height), h)) for i in ims]
    cw = max(i.width for i in ims); nc = 5
    out = Image.new('RGB', (nc * cw + 10 * (nc + 1), 2 * (h + 50) + 10), 'white'); d = ImageDraw.Draw(out)
    for n, i in enumerate(ims):
        x = 10 + (n % nc) * (cw + 10); y = 10 + (n // nc) * (h + 50)
        d.text((x + cw // 2 - 9, y), str(n + 1), fill='black', font=F)
        out.paste(i, (x + (cw - i.width) // 2, y + 42))
    out.save('data/src/uk497/ref_uk%d.jpg' % k, quality=90); print('ref_uk%d' % k, ps[0], ps[-1])
