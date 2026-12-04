# v374 -> v375:トップページの背景の絵を差し替え(ダルマさん 12-04 22:07「トップページ画像差し替え」。v372 の錦絵を、端を切りつめた絵に)
import sys, os, io, base64
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=374;\nconst SAVE='sumoManager374',SAVE373", "const APPV=375;\nconst SAVE='sumoManager375',SAVE374='sumoManager374',SAVE373")
rep('[SAVE373,SAVE372', '[SAVE374,SAVE373,SAVE372')
rep('<title>Grand Sumo Manager v374', '<title>Grand Sumo Manager v375')
im = Image.open(os.path.join(root, 'img/v375/top_src.jpg')).convert('RGB'); w, h = im.size
im = im.resize((1800, round(1800 * h / w)), Image.LANCZOS); bio = io.BytesIO(); im.save(bio, 'JPEG', quality=74, optimize=True)
# v372 の上書き(.st-bg1 の !important)を置きかえる
i = s.index('<style>/* v372 背景の絵の差し替え */.st-bg1{background-image:url('); a = i + len('<style>/* v372 背景の絵の差し替え */.st-bg1{background-image:url('); b = s.index(')!important', a)
s = s[:a] + 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode() + s[b:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
