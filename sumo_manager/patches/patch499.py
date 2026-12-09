# v496 今回の絵(p219〜p238、横に広いカード)の左右の切り方を、真ん中 65%(fit433)→ 85% に(腕が切れないように。見本 v496_fitB、ダルマさん「B」)。
# tools/fitb499.py。縦横比はそのまま幅 160(枠は少し低くなる)。前の絵は今のまま。
import sys, os, io, json, base64
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, os.path.join(root, 'tools'))
from fitb499 import fitb
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s = s.replace(a, b)
rep("const APPV=495;","const APPV=496;")
rep("const SAVE='sumoManager495',SAVE494","const SAVE='sumoManager496',SAVE495='sumoManager495',SAVE494")
rep("[SAVE494,SAVE493","[SAVE495,SAVE494,SAVE493")
rep("<title>sumo's world v495</title>","<title>sumo's world v496</title>")
key = '(function(){const GI='
i = s.index(key) + len(key); GI, end = json.JSONDecoder().raw_decode(s, i); n = 0
for p in range(219, 239):
    k = 'p%d' % p
    for t in list(GI[k]):
        bio = io.BytesIO(); fitb(os.path.join(root, 'data/src/age368/%s_%s.jpg' % (k, t))).save(bio, 'JPEG', quality=66)
        GI[k][t] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode(); n += 1
s = s[:i] + json.dumps(GI) + s[end:]
open(dst, 'w', encoding='utf-8').write(s)
print('images', n)
