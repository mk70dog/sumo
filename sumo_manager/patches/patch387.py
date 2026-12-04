# v383 -> v384:場面の絵の差し替え(ダルマさん 12-05、絵はダルマさんがくれたもの)
# 新弟子検査=data/src/scene_kensa387.jpg。けが「肩 足」=scene_kega_ashi387.jpg(足・膝・腰・足首)と scene_kega_kata387.jpg(肩・肘・腕)を、けがの場所で使い分ける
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
rep("const APPV=383;\nconst SAVE='sumoManager383',SAVE382", "const APPV=384;\nconst SAVE='sumoManager384',SAVE383='sumoManager383',SAVE382")
rep('[SAVE382,SAVE381', '[SAVE383,SAVE382,SAVE381')
rep('<title>Grand Sumo Manager v383', '<title>Grand Sumo Manager v384')
def du(f):
    im = Image.open(os.path.join(root, 'data/src/' + f)).convert('RGB'); im.thumbnail((960, 960), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=80); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
js = ''.join('SCENE.%s="%s";' % (k, du(f)) for k, f in [('kensa', 'scene_kensa387.jpg'), ('kega', 'scene_kega_ashi387.jpg'), ('kegakata', 'scene_kega_kata387.jpg'), ('kaiken', 'scene_kaiken387.jpg'), ('danpatsu', 'scene_danpatsu387.jpg'), ('zabuton', 'scene_zabuton387.jpg'), ('goshugi', 'scene_goshugi387.jpg'), ('uchiage', 'scene_uchiage387.jpg'), ('dentatsu', 'scene_dentatsu387.jpg'), ('seki', 'scene_seki387.jpg'), ('kegakoshi', 'scene_kega_koshi387.jpg')])
rep('</body>\n</html>', '<script>/* v384 スカウトと優勝の絵が入れちがっていた(ダルマさん「登録が間違っている」):入れかえる */try{const _s=SCENE.scout;SCENE.scout=SCENE.yusho;SCENE.yusho=_s;}catch(e){}</script><script>/* v384 場面の絵を替える(ダルマさん「新弟子検査」「怪我 肩 足」「謝罪会見」「断髪式」「座布団」「ご祝儀」「打ち上げ」「伝達式」「関取昇進」) */try{' + js + '}catch(e){}</script>\n</body>\n</html>')
rep("const eh=evHead;evHead=function(e){let h=eh.apply(this,arguments);try{const k=e&&EVSC[e.k];",
    "const eh=evHead;evHead=function(e){let h=eh.apply(this,arguments);try{let k=e&&EVSC[e.k];if(k==='kega')k=kegaK(h);")
rep("else if(h.classList.contains('kgh'))addTop(mb,'kega','scban');",
    "else if(h.classList.contains('kgh'))addTop(mb,kegaK(mb.textContent),'scban');")
rep("const EVSC={party:'uchiage',", "function kegaK(t){t=t||'';return /肩|肘|腕|手首|指/.test(t)?'kegakata':/腰|背中|首/.test(t)?'kegakoshi':'kega';}/* v384 けがの場所で絵を選ぶ */\nconst EVSC={party:'uchiage',")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
