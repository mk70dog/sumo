# v390 -> v391:ジェミニの絵を入れ直す(ダルマさん 12-05「ざんばらがない力士をざんばらだけジェミニで作成する」「新弟子からすごく体が大きな力士の画像を10人分追加する」「もう一度巨漢」)
# ・ざんばらの絵がなかった 118 人(p001〜p118)にざんばら(pNNN_z.jpg)を足した → 入門 1 年〜2 年半の弟子はざんばらの絵になる。
# ・巨漢の新弟子 20 人(p199〜p208・p209〜p218、新弟子/ざんばら/ちょんまげ/化粧まわし。人の表 data/gem392_people.json・gem393_people.json)を、
#   顔の表(新弟子の札)と弟子の絵の人に足した。体つきは chokyo/kyokan なので、大きな新弟子に当たりやすい。
# ・絵は縦横の比を保って切りそろえる(巨漢の絵は少し横に広いので、つぶれないように)。
# v387 の gp390_ui.js の埋め込み(<script>/* v387 見本 scr17 … </script>)を、作り直したもので置き換える。
import sys, os, json, base64, io
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, os.path.join(root, 'tools'))
from facecrop import facecrop
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=390;\nconst SAVE='sumoManager390',SAVE389", "const APPV=391;\nconst SAVE='sumoManager391',SAVE390='sumoManager390',SAVE389")
rep('[SAVE389,SAVE388', '[SAVE390,SAVE389,SAVE388')
rep('<title>Grand Sumo Manager v390', '<title>Grand Sumo Manager v391')
NG = {'p016','p048','p051','p079','p082','p084','p086','p087','p088','p089','p090','p091','p094','p097','p098'}
D = os.path.join(root, 'data/src/age368/')
def b64(path, w=160, h=356, q=66):
    im = Image.open(path).convert('RGB'); W, H = im.size
    im = im.crop((int(W*.03), int(H*.02), int(W*.97), int(H*.98))); W, H = im.size
    if W / H > w / h:  # 横に広い絵は左右を切って縦横の比をそろえる
        nw = int(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    im = im.resize((w, h), Image.LANCZOS)
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
P = {}
for f in ['gem368', 'gem374', 'gem375', 'gem376', 'gem377', 'gem392', 'gem393']:
    for x in json.load(open(os.path.join(root, 'data/%s_people.json' % f), encoding='utf-8')): P[x['id']] = x
G, NF, NM = {}, {}, {}
for i in sorted(P):
    if not all(os.path.exists(D + '%s_%s.jpg' % (i, t)) for t in '12k'): continue
    old = int(i[1:]) <= 100 and i not in NG
    G[i] = {t: b64(D + '%s_%s.jpg' % (i, t)) for t in ['1', 'z', '2', '3', 'k', 'y'] if os.path.exists(D + '%s_%s.jpg' % (i, t)) and not (old and t == '1')}
    if int(i[1:]) > 100:
        bio = io.BytesIO(); facecrop(D + '%s_1.jpg' % i, 96).save(bio, 'JPEG', quality=72)
        NF[i] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
        NM[i] = [0 if P[i]['country'] == '日本' else 1, P[i]['build']]
YK = json.load(open(os.path.join(root, 'data/src/yk370/list.json'), encoding='utf-8'))
YKR = {x['name']: b64(os.path.join(root, 'data/src/yk370/%s_y.jpg' % x['id'])) for x in YK if x.get('kind') == 'PIMG'}
js = open(os.path.join(here, 'gp390_ui.js'), encoding='utf-8').read()
js = js.replace('__G__', json.dumps(G)).replace('__YKR__', json.dumps(YKR, ensure_ascii=False)).replace('__NF__', json.dumps(NF)).replace('__NM__', json.dumps(NM, ensure_ascii=False))
a = s.find('<script>/* v387 見本 scr17'); b = s.find('</script>', a) + len('</script>')
if a < 0 or s.count('<script>/* v387 見本 scr17') != 1: raise SystemExit('gp390 の埋め込みが見つからない')
s = s[:a] + '<script>' + js + '</script>' + s[b:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s), len(G), 'people', sum(1 for g in G.values() if 'z' in g), 'with z', len(NF), 'new faces')
