# v372 -> v373:場面の絵 4 枚を差し替え(ダルマさん 12-04「弟子入り画像差し替え」「親方実家へ挨拶風景画像差し替え」「優勝風景画像差し替え」「髷 画像差し替え」)
# SCENE.nyumon(弟子入り)・SCENE.scout(親方が実家へあいさつ)・SCENE.yusho(優勝)・SCENE.mage(初めての髷。左右の白い余白は切る)。縦横比は元の絵のまま(幅 960)。元の絵は img/v373/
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
rep("const APPV=372;\nconst SAVE='sumoManager372',SAVE371", "const APPV=373;\nconst SAVE='sumoManager373',SAVE372='sumoManager372',SAVE371")
rep('[SAVE371,SAVE370', '[SAVE372,SAVE371,SAVE370')
rep('<title>Grand Sumo Manager v372', '<title>Grand Sumo Manager v373')
js = []
import numpy as np
for k in ['nyumon', 'scout', 'yusho', 'mage']:
    im = Image.open(os.path.join(root, 'img/v373/%s_src.jpg' % k)).convert('RGB')
    a = np.array(im.convert('L')); cols = np.where((a < 235).mean(0) > .05)[0]; rows = np.where((a < 235).mean(1) > .05)[0]
    if len(cols) and len(rows): im = im.crop((max(0, cols[0] - 6), max(0, rows[0] - 6), min(im.size[0], cols[-1] + 7), min(im.size[1], rows[-1] + 7)))
    w, h = im.size
    im = im.resize((960, round(960 * h / w)), Image.LANCZOS); bio = io.BytesIO(); im.save(bio, 'JPEG', quality=78, optimize=True)
    js.append('SCENE.%s="data:image/jpeg;base64,%s";' % (k, base64.b64encode(bio.getvalue()).decode()))
rep('</body>\n</html>', '<script>/* v373 場面の絵(弟子入り・親方が実家へあいさつ・優勝・初めての髷) */try{' + ''.join(js) + '}catch(e){console.error(e)}</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
