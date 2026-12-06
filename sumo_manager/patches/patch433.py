# v430 v428 の直し(細い絵の左右を紙の色でうめた)で、浴衣など背景に町や建物がある絵の左右がにじんでおかしく見えた(ダルマさん「浴衣姿がおかしい」)。
# → 細い絵はうめずに元の縦横比のまま入れる(幅 160、縦が長い)。画面の .pim1 img は幅だけ決めて高さは自動なので、縦に少し長い枠になる。patches/fit433.py
import sys, os, io, json, base64
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, here)
from fit433 import fit
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s = s.replace(a, b)
rep("const APPV=429;\nconst SAVE='sumoManager429',SAVE428", "const APPV=430;\nconst SAVE='sumoManager430',SAVE429='sumoManager429',SAVE428")
rep('[SAVE428,SAVE427', '[SAVE429,SAVE428,SAVE427')
rep('<title>Grand Sumo Manager v429', '<title>Grand Sumo Manager v430')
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
