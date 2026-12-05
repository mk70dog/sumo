# ジェミニの 2 段×5 列(または 1 段)のカードを切り分ける。すき間が細いときは横幅を等分する。
# usage: python3 tools/cutgrid392.py 元の絵 最初の番号 1|z|2|k|y [列の数=5] → data/src/age368/pNNN_<s>.jpg
import sys
from PIL import Image
import numpy as np
src, first, suf = sys.argv[1], int(sys.argv[2]), sys.argv[3]; nc = int(sys.argv[4]) if len(sys.argv) > 4 else 5
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(int); light = (a.min(axis=2) > 225)
def runs(v, th, mn):
    r = []; s = None
    for i, x in enumerate(v):
        if x < th and s is None: s = i
        if x >= th and s is not None: r.append((s, i)); s = None
    if s is not None: r.append((s, len(v)))
    return [x for x in r if x[1] - x[0] > mn]
R = runs(light.mean(axis=1), 0.5, 200); n = 0
if len(R) == 1 and (len(G) > 5 if 'G' in globals() else True) and (R[0][1] - R[0][0]) > 1.2 * (light.shape[1] / 5) * 2:  # 2 段がくっついているときは、真ん中のいちばん白い行で分ける
    y0, y1 = R[0]; m = light.mean(axis=1); a_ = y0 + int((y1 - y0) * .4); b_ = y0 + int((y1 - y0) * .6); cut = a_ + int(m[a_:b_].argmax()); R = [(y0, cut), (cut + 1, y1)]
for (y0, y1) in R:
    C = runs(light[y0:y1].mean(axis=0), 0.7, 60)
    if len(C) != nc:
        a0, a1 = C[0][0], C[-1][1]; w = (a1 - a0) / nc; C = [(round(a0 + i * w) + 4, round(a0 + (i + 1) * w) - 4) for i in range(nc)]
    for (x0, x1) in C:
        im.crop((x0, y0, x1, y1)).save('data/src/age368/p%03d_%s.jpg' % (first + n, suf), quality=90); n += 1
print('cards', n, 'rows', len(R))
