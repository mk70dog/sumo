# v377 -> v378:力士タブの大部屋の絵を差し替え(ダルマさん 12-04 22:42「画像差し替え」、夜の行灯の大部屋の絵)。元の絵は img/rk/oobeya2_src.jpg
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
rep("const APPV=377;\nconst SAVE='sumoManager377',SAVE376", "const APPV=378;\nconst SAVE='sumoManager378',SAVE377='sumoManager377',SAVE376")
rep('[SAVE376,SAVE375', '[SAVE377,SAVE376,SAVE375')
rep('<title>Grand Sumo Manager v377', '<title>Grand Sumo Manager v378')
im = Image.open(os.path.join(root, 'img/rk/oobeya2_src.jpg')).convert('RGB'); w, h = im.size
im = im.crop((int(w*.03), int(h*.04), int(w*.97), int(h*.96))); im = im.resize((1600, round(1600*im.size[1]/im.size[0])), Image.LANCZOS)
bio = io.BytesIO(); im.save(bio, 'JPEG', quality=74, optimize=True); IMG = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
i = s.index("window.RKBAN='") + len("window.RKBAN='"); j = s.index("'", i)
s = s[:i] + IMG + s[j:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
