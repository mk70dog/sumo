# v495 ジェミニの絵を足す:新弟子 20 人 p219〜p238(ダルマさんの浮世絵 2 枚の描き方。依頼書 docs/gemini_uk497.txt)。
# 新弟子(_1)・ちょんまげ(_2)・化粧まわし(_k)。元の絵 data/src/uk497/gem*.jpg を tools/cutgrid392.py で切った。
# 作り方は patch433(fit433 で縦横比そのまま幅 160)と patch408(顔の切り抜き NF・体つき NM)と同じ。人の一覧 data/gem497_people.json。
import sys, os, io, json, base64
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, here); sys.path.insert(0, os.path.join(root, 'tools'))
from fit433 import fit
from facecrop import facecrop
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s = s.replace(a, b)
rep("const APPV=494;","const APPV=495;")
rep("const SAVE='sumoManager494',SAVE493","const SAVE='sumoManager495',SAVE494='sumoManager494',SAVE493")
rep("[SAVE493,SAVE492","[SAVE494,SAVE493,SAVE492")
rep("<title>sumo's world v494</title>","<title>sumo's world v495</title>")
D = os.path.join(root, 'data/src/age368/')
P = json.load(open(os.path.join(root, 'data/gem497_people.json'), encoding='utf-8'))
def enc(im, q):
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
def load(key):
    i = s.index(key) + len(key); v, end = json.JSONDecoder().raw_decode(s, i); return v, i, end
GI, a, b = load('(function(){const GI=')
add = 0
for q in P:
    k = q['id']
    if k in GI: raise SystemExit('もうある ' + k)
    GI[k] = {t: enc(fit(D + '%s_%s.jpg' % (k, t)), 66) for t in '12k'}; add += 1
s = s[:a] + json.dumps(GI) + s[b:]
NF, a, b = load(',NF=')
for q in P: NF[q['id']] = enc(facecrop(D + '%s_1.jpg' % q['id'], 96), 72)
s = s[:a] + json.dumps(NF) + s[b:]
NM, a, b = load(',NM=')
for q in P: NM[q['id']] = [0, q['build']]
s = s[:a] + json.dumps(NM, ensure_ascii=False) + s[b:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok people', add, 'GI', len(GI), 'NF', len(NF), 'NM', len(NM))
