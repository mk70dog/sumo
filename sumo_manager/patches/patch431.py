# v428 部屋の架空の力士の絵(GI)が横に引きのばされて、ずんぐり潰れて見えるのを直す(ダルマさん「画像が潰れている？」)
# 元の絵は縦横比 0.35〜0.56 とばらばら。v391 の b64() は 160×356(0.449)にそろえるとき、横に広い絵は左右を切るが、
# 細い絵(0.35〜0.42、約半分)はそのまま横に引きのばしていた。→ 細い絵は引きのばさず、左右のすき間を紙・土俵の色でうめる(patches/fit431.py)。
import sys, os, io, json, base64
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, here)
from fit431 import fit
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s = s.replace(a, b)
rep("const APPV=427;\nconst SAVE='sumoManager427',SAVE426", "const APPV=428;\nconst SAVE='sumoManager428',SAVE427='sumoManager427',SAVE426")
rep('[SAVE426,SAVE425', '[SAVE427,SAVE426,SAVE425')
rep('<title>Grand Sumo Manager v427', '<title>Grand Sumo Manager v428')
key = '(function(){const GI='
i = s.index(key) + len(key); GI, end = json.JSONDecoder().raw_decode(s, i)
D = os.path.join(root, 'data/src/age368/'); n = 0
for k, v in GI.items():
    for t in list(v):
        im = fit(D + '%s_%s.jpg' % (k, t))
        bio = io.BytesIO(); im.save(bio, 'JPEG', quality=66)
        v[t] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode(); n += 1
s = s[:i] + json.dumps(GI) + s[end:]
open(dst, 'w', encoding='utf-8').write(s)
print('images', n)
