# v338 -> v339:週の予定の窓の上の絵(SCENE.asageiko)を、ダルマさんの絵に替える(ダルマさん 週の予定の写真と新しい絵「挿絵を変更」)。
# 新しい絵:data/src/scene/asageiko_342.jpg(2261×695 の横長)。幅 1200 に縮めて入れる。
import sys, os, io, base64
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=338;\nconst SAVE='sumoManager338',SAVE337", "const APPV=339;\nconst SAVE='sumoManager339',SAVE338='sumoManager338',SAVE337")
rep('[SAVE337,SAVE336', '[SAVE338,SAVE337,SAVE336')
rep('<title>Grand Sumo Manager v338', '<title>Grand Sumo Manager v339')
im = Image.open(os.path.join(root, 'data/src/scene/asageiko_342.jpg')).convert('RGB')
w = 1200; im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
bio = io.BytesIO(); im.save(bio, 'JPEG', quality=80, optimize=True)
u = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
rep('</body>\n</html>', '<script>/* v339 週の予定の窓の絵を替える(ダルマさん「挿絵を変更」) */try{SCENE.asageiko="' + u + '";}catch(e){}</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s), len(u))
