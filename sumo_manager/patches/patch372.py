# v368 -> v369:独立して始めたとき、最初の「場所を終えて」に元の部屋の弟子が出ていたのを直す(ダルマさん「藤凌駕は弟子にいない」12-04、大鳴戸部屋で独立して開始)
# 原因:newGameDok は、いったん元の部屋(藤島)で始めて前の場所のまとめ(G.last)を作ってから、ついて来ない弟子を元の部屋へ移す。
# まとめは移す前のままなので、元の部屋の 12 人・関取 2 人・収支が新しい部屋のものとして出ていた。
# 直し方:独立のあと、まとめの弟子を新しい部屋に残った人だけにし、優勝・三賞の部屋を今の部屋に合わせ、収支は「まだ場所を終えていません」にする。
# 保存データ:すでに始めている人は、次の場所が終わればまとめが作り直されるので、読み込みのときに同じ直しをする(G.dok があり、場所後で、まとめに他の部屋の人がいるとき)。
import sys, os, io, json, base64
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=368;\nconst SAVE='sumoManager368',SAVE367", "const APPV=369;\nconst SAVE='sumoManager369',SAVE368='sumoManager368',SAVE367")
rep('[SAVE367,SAVE366', '[SAVE368,SAVE367,SAVE366')
rep('<title>Grand Sumo Manager v368', '<title>Grand Sumo Manager v369')
# まとめを今の部屋に合わせる関数(コアに置く:自動テストからも使える)
rep("function newGameDok(en,wsN,oyT){", """/* v369 独立して始めたとき、前の場所のまとめ(G.last)を新しい部屋の分だけにする */
function dokLastFix(){const L=G&&G.last;if(!L||!L.own)return false;const m=ME();const bad=L.own.some(o=>{const r=G.R[o.id];return !r||r.h!==m;});if(!bad)return false;
 L.own=L.own.filter(o=>{const r=G.R[o.id];return r&&r.h===m;});(L.yu||[]).forEach(y=>{const r=G.R[y.id];if(r)y.h=r.h;});(L.sansho||[]).forEach(x=>{const r=G.R[x.id];if(r)x.h=r.h;});L.fin=null;if(L.finP)delete L.finP[m];return true;}
function newGameDok(en,wsN,oyT){""")
# 場所のまとめを見るとき(独立したその場所のあとだけ)に直す。dpFin(説得のあと)・前の版の保存データもこれで直る
rep("function lastMine(){const L=G.last;", "function lastMine(){if(G&&G.dok&&G.dok.b===G.bnum&&G.phase==='post')dokLastFix();const L=G.last;")
# ② 新弟子の札を開いたときの全身の絵がつぶれて見えた(ダルマさん「大きな画像 潰れている?」12-04)
# v367(patch370)で、もとの絵(縦横比 0.36〜0.44)を 176×392(0.45)に引きのばし、さらに 132×236(0.56)の枠に cover で入れていたため、横に太く見えた。
# 絵を縦横比のまま作り直し(幅 176)、枠は絵の縦横比に合わせて高さを自動にする(.fpic img.gb)。
P = json.load(open(os.path.join(root, 'data/gem368_people.json'), encoding='utf-8'))
NG = {'p016','p048','p051','p079','p082','p084','p086','p087','p088','p089','p090','p091','p094','p097','p098'}
nb = 0
k0 = s.index('/* v367 新弟子の札に小さな顔の絵'); kb = s.index(',BODY=', k0) + 6
B, end = json.JSONDecoder().raw_decode(s[kb:]); old = s[kb:kb+end]
for x in P:
    if x['id'] not in B: continue
    im = Image.open(os.path.join(root, 'data/src/age368/%s_1.jpg' % x['id'])).convert('RGB'); w, h = im.size
    im = im.crop((int(w*.03), int(h*.02), int(w*.97), int(h*.98))); cw, ch = im.size
    bio = io.BytesIO(); im.resize((176, round(176 * ch / cw)), Image.LANCZOS).save(bio, 'JPEG', quality=70); B[x['id']] = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode(); nb += 1
s = s[:kb] + json.dumps(B) + s[kb+end:]
print('body', nb)
rep("""return '<div class="fuda fpic"><img src="'+src+'" alt=""><span>'+esc(home)+'</span></div>';};""",
    """const gb=(p.r&&p.r.gp)?' class="gb"':'';return '<div class="fuda fpic"><img'+gb+' src="'+src+'" alt=""><span>'+esc(home)+'</span></div>';};""")
rep('</body>\n</html>', '<style>/* v369 ジェミニの全身の絵は縦横比のまま */.fpic img.gb{height:auto!important;max-height:none!important;min-height:0!important;flex:none!important;object-fit:contain}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
