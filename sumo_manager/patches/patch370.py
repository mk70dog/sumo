# v366 -> v367:新弟子の札に小さな顔の絵、素質は名前の右(ダルマさん「新弟子のパネルにも小さな画像を表示 素質は名前の右に表示」→ 見本 scr5・scr6 →「5」)
# 絵はジェミニで描いた架空の 100 人の「入門のころ」(data/src/age368/pNNN_1.jpg)から、まげ・長い髪・年かさに見える 15 人を除いた 85 人。顔は tools/facecrop.py で切り出す。
# 日本の子か海外の子か、背と体重から見た体つきで当てる(r.gp に入れる。ほかの候補・名簿・部屋の弟子と同じ人は使わない)。札を開いたときの全身の絵も同じ人にする(scPic を包む)。画面は patches/sc370_ui.js(このパッチで絵を埋め込む)。
import sys, os, json, base64, io
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, os.path.join(root, 'tools'))
from facecrop import facecrop
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=366;\nconst SAVE='sumoManager366',SAVE365", "const APPV=367;\nconst SAVE='sumoManager367',SAVE366='sumoManager366',SAVE365")
rep('[SAVE365,SAVE364', '[SAVE366,SAVE365,SAVE364')
rep('<title>Grand Sumo Manager v366', '<title>Grand Sumo Manager v367')
NG = {'p016','p048','p051','p079','p082','p084','p086','p087','p088','p089','p090','p091','p094','p097','p098'}  # まげ・長い髪・年かさ・切り出しが合わない
P = json.load(open(os.path.join(root, 'data/gem368_people.json'), encoding='utf-8'))
F, B, M = {}, {}, {}
from PIL import Image
for x in P:
    if x['id'] in NG: continue
    bio = io.BytesIO(); facecrop(os.path.join(root, 'data/src/age368/%s_1.jpg' % x['id']), 96).save(bio, 'JPEG', quality=72)
    F[x['id']] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
    im = Image.open(os.path.join(root, 'data/src/age368/%s_1.jpg' % x['id'])).convert('RGB'); w, h = im.size
    im = im.crop((int(w*.03), int(h*.02), int(w*.97), int(h*.98))).resize((176, 392), Image.LANCZOS)
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=70); B[x['id']] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
    M[x['id']] = [0 if x['country'] == '日本' else 1, x['build']]
js = open(os.path.join(here, 'sc370_ui.js'), encoding='utf-8').read().replace('__FACE__', json.dumps(F)).replace('__BODY__', json.dumps(B)).replace('__META__', json.dumps(M, ensure_ascii=False))
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s), len(F), 'faces')
