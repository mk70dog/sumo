# v386 -> v387:見本 scr17(ジェミニの絵を弟子に)と見本 ktab5 の 4(稽古タブの上の 4 つの選び中を「下の欄とつながるタブ」に)を入れる
# ダルマさん 12-04「実施」→ 12-05「あゆみ画像は記録タブで表示」「あゆみはまだ来てない時期は非表示にする 実施」/ ktab5「4」
# 絵:data/src/age368/pNNN_{1,z,2,3,k,y}.jpg(架空の 188 人)。部屋の架空の弟子に 1 人ずつ(r.gp。v367 の新弟子の顔と同じ番号)。
# 本物の力士の浴衣:data/src/yk370/rNNN_y.jpg(list.json の PIMG 86 人)。画面は patches/gp390_ui.js。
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
rep("const APPV=386;\nconst SAVE='sumoManager386',SAVE385", "const APPV=387;\nconst SAVE='sumoManager387',SAVE386='sumoManager386',SAVE385")
rep('[SAVE385,SAVE384', '[SAVE386,SAVE385,SAVE384')
rep('<title>Grand Sumo Manager v386', '<title>Grand Sumo Manager v387')
# v367 の新弟子の顔・全身・体つきの表を、あとから人を足せるように外から見えるようにする
rep('(function(){const FACE={"p001"', '(function(){const FACE=window.__GPF={"p001"')
rep(',BODY={"p001"', ',BODY=window.__GPB={"p001"')
rep(',META={"p001"', ',META=window.__GPM={"p001"')
# 力士タブの札の小さな顔:いまの時期の絵から顔を切り出す
rep("function face(r){try{if(r&&r.gp&&typeof pzFace==='function'){", "function face(r){try{if(window.gpPic){const g=gpPic(r);if(g)return [g,0];}}catch(e){}try{if(r&&r.gp&&typeof pzFace==='function'){")
NG = {'p016','p048','p051','p079','p082','p084','p086','p087','p088','p089','p090','p091','p094','p097','p098'}  # v367 で新弟子の顔に使わない人(入門の絵にまげなど)
D = os.path.join(root, 'data/src/age368/')
def b64(path, w=160, h=356, q=66):
    im = Image.open(path).convert('RGB'); W, H = im.size
    im = im.crop((int(W*.03), int(H*.02), int(W*.97), int(H*.98))).resize((w, h), Image.LANCZOS)
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
P = {}
for f in ['gem368', 'gem374', 'gem375', 'gem376', 'gem377']:
    for x in json.load(open(os.path.join(root, 'data/%s_people.json' % f), encoding='utf-8')): P[x['id']] = x
G, NF, NM = {}, {}, {}
for i in sorted(P):
    if not all(os.path.exists(D + '%s_%s.jpg' % (i, t)) for t in '12k'): continue
    old = int(i[1:]) <= 100 and i not in NG   # v367 で全身の絵(入門)をもう入れてある人は「1」をそれで使う
    G[i] = {t: b64(D + '%s_%s.jpg' % (i, t)) for t in ['1', 'z', '2', '3', 'k', 'y'] if os.path.exists(D + '%s_%s.jpg' % (i, t)) and not (old and t == '1')}
    if int(i[1:]) > 100:
        bio = io.BytesIO(); facecrop(D + '%s_1.jpg' % i, 96).save(bio, 'JPEG', quality=72)
        NF[i] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
        NM[i] = [0 if P[i]['country'] == '日本' else 1, P[i]['build']]
YK = json.load(open(os.path.join(root, 'data/src/yk370/list.json'), encoding='utf-8'))
YKR = {x['name']: b64(os.path.join(root, 'data/src/yk370/%s_y.jpg' % x['id'])) for x in YK if x.get('kind') == 'PIMG'}
js = open(os.path.join(here, 'gp390_ui.js'), encoding='utf-8').read()
js = js.replace('__G__', json.dumps(G)).replace('__YKR__', json.dumps(YKR, ensure_ascii=False)).replace('__NF__', json.dumps(NF)).replace('__NM__', json.dumps(NM, ensure_ascii=False))
CSS = ('/* v387 見本 ktab5 の 4:選んだタブが下の欄とつながる。ほかはうすく */'
 '.ktabs{margin-bottom:0!important;border-bottom:2px solid #c9a24a;gap:4px}.ktabs button{border-radius:10px 10px 0 0;border-bottom:0;opacity:.6;background:#1e1810}'
 '.ktabs button.on{opacity:1;background:#3a2d1a;border:2px solid #c9a24a;border-bottom:0;color:#ffd76a;margin-bottom:-2px;padding-bottom:12px}')
rep('</body>\n</html>', '<style>' + CSS + '</style>\n<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s), len(G), 'people', len(NF), 'new faces', len(YKR), 'yukata')
