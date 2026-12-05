# ざんばらの絵を切り分ける。usage: python3 tools/cutzan391.py 元の絵 回の番号 → data/src/age368/pNNN_z.jpg
import sys, json
from PIL import Image
import numpy as np
src, ks = sys.argv[1], sys.argv[2]
G = json.load(open('data/src/zan391/list10.json'))[int(ks[1:]) - 1] if ks.startswith('t') else json.load(open('data/src/zan391/list.json'))[int(ks) - 1]  # t1〜 は 10 人ずつの回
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
    want = min(5, len(G) - n) if len(R) > 1 else len(G)
    if len(C) != want:  # すき間が細くて分かれないときは、横幅を人数で等分する
        a0, a1 = C[0][0], C[-1][1]; w = (a1 - a0) / want; C = [(round(a0 + i * w) + 4, round(a0 + (i + 1) * w) - 4) for i in range(want)]
    for (x0, x1) in C:
        if n < len(G): im.crop((x0, y0, x1, y1)).save('data/src/age368/%s_z.jpg' % G[n], quality=90)
        n += 1
print('cards', n, 'expected', len(G), G)
