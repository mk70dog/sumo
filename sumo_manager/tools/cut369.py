# 化粧まわし・浴衣の絵を切り分ける(横に 4 枚の 1 段、または 2 段×4 列の 8 人)。
# 使い方: python3 tools/cut369.py 元の絵 最初の番号 k|y
# → data/src/age368/pNNN_k.jpg(化粧まわし)または pNNN_y.jpg(浴衣)。左上から右へ、段ごとに番号を振る
import sys
from PIL import Image
import numpy as np
src, first, kind = sys.argv[1], int(sys.argv[2]), sys.argv[3]
im = Image.open(src).convert('RGB'); a = np.array(im.convert('L'))
def segs(v, th, mn):
    out = []; s = None
    for i, x in enumerate(list(v) + [0]):
        if x > th and s is None: s = i
        if x <= th and s is not None:
            if i - s > mn: out.append((s, i))
            s = None
    return out
bands = segs((a < 235).mean(1), 0.3, 150); print('段', bands)
n = 0
for (b0, b1) in bands:
    cols = segs((a[b0:b1] < 225).mean(0), 0.5, 80); print(' 列', cols)
    for (x0, x1) in cols:
        rows = segs((a[b0:b1, x0:x1] < 242).mean(1), 0.6, 150)
        y0, y1 = max(rows, key=lambda r: r[1] - r[0])
        im.crop((x0, b0 + y0, x1, b0 + y1)).save('data/src/age368/p%03d_%s.jpg' % (first + n, kind), quality=92); n += 1
print(n, '枚')
