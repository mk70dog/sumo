# 化粧まわし・浴衣の絵(横に 4 枚のカード)を切り分ける。
# 使い方: python3 tools/cut369.py 元の絵 最初の番号 k|y
# → data/src/age368/pNNN_k.jpg(化粧まわし)または pNNN_y.jpg(浴衣)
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
cols = segs((a < 225).mean(0), 0.5, 80); print(cols)
for j, (x0, x1) in enumerate(cols[:4]):
    rows = segs((a[:, x0:x1] < 242).mean(1), 0.6, 200); print(j, rows)
    y0, y1 = max(rows, key=lambda r: r[1] - r[0])
    im.crop((x0, y0, x1, y1)).save('data/src/age368/p%03d_%s.jpg' % (first + j, kind), quality=92)
