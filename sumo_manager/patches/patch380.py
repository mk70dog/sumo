# v376 -> v377:力士タブに相撲部屋の宿舎(大部屋)の絵(ダルマさん「力士タブ 殺風景なので相撲部屋宿舎のような雰囲気を出したい」→ ジェミニの絵 → 見本 scr12a〜c →「A」)
# 「弟子たち」の見出しのすぐ下に、大部屋の絵を横長の帯で置く(高さは画面の幅に合わせて 150〜260px)。元の絵は img/rk/oobeya_src.jpg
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
rep("const APPV=376;\nconst SAVE='sumoManager376',SAVE375", "const APPV=377;\nconst SAVE='sumoManager377',SAVE376='sumoManager376',SAVE375")
rep('[SAVE375,SAVE374', '[SAVE376,SAVE375,SAVE374')
rep('<title>Grand Sumo Manager v376', '<title>Grand Sumo Manager v377')
im = Image.open(os.path.join(root, 'img/rk/oobeya_src.jpg')).convert('RGB'); w, h = im.size
im = im.crop((int(w*.03), int(h*.04), int(w*.97), int(h*.96))); im = im.resize((1600, round(1600*im.size[1]/im.size[0])), Image.LANCZOS)
bio = io.BytesIO(); im.save(bio, 'JPEG', quality=74, optimize=True); IMG = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
JS = ("<style>/* v377 力士タブの大部屋の絵 */.rkban{display:block;width:100%;height:clamp(150px,24vw,260px);object-fit:cover;object-position:center 58%;border-radius:10px;margin:0 0 12px;border:1px solid #6b5432;box-shadow:0 4px 14px #0008}</style>"
      "<script>/* v377 力士タブの大部屋の絵 */(function(){window.RKBAN='" + IMG + "';const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='rikishi'){"
      "const h=[...document.querySelectorAll('.pn>h2')].find(e=>e.textContent.trim().startsWith('弟子たち'));if(h&&!h.parentElement.querySelector('.rkban'))h.insertAdjacentHTML('afterend','<img class=\"rkban\" src=\"'+window.RKBAN+'\" alt=\"\">');}}catch(e){console.error(e)}return x;};})();</script>")
rep('</body>\n</html>', JS + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
