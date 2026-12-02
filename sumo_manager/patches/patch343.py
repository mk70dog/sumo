# v339 -> v340:親方の能力の決め方を、最高位・型・現役の年数・三賞・優勝(技術と体作り)と、親方の年数(目利き・心の指導・人柄・教え方)に分ける。中身は patches/oy343_ui.js、記録は data/oyrec2026.txt。
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=339;\nconst SAVE='sumoManager339',SAVE338", "const APPV=340;\nconst SAVE='sumoManager340',SAVE339='sumoManager339',SAVE338")
rep('[SAVE338,SAVE337', '[SAVE339,SAVE338,SAVE337')
rep('<title>Grand Sumo Manager v339', '<title>Grand Sumo Manager v340')
# 実在の部屋を継いで始めたとき(1 人で遊ぶ・2 人相撲)
rep("if(H[4]){const b=H[4]==='Y'?1.5:.8;me0.oy=Object.assign({},me0.oy);for(const k in me0.oy)me0.oy[k]=Math.round(me0.oy[k]+b);}",
    "{const sk=typeof oySkByMyo==='function'?oySkByMyo(H[0],me0.oyT):null;if(sk)me0.oy=sk;else if(H[4]){const b=H[4]==='Y'?1.5:.8;me0.oy=Object.assign({},me0.oy);for(const k in me0.oy)me0.oy[k]=Math.round(me0.oy[k]+b);}}")
rep("if(RH&&RH[4]){const b=RH[4]==='Y'?1.5:.8;for(const k in H.oy)H.oy[k]=Math.round(H.oy[k]+b);}",
    "{const sk=RH&&typeof oySkByMyo==='function'?oySkByMyo(RH[0],oyT):null;if(sk)H.oy=sk;else if(RH&&RH[4]){const b=RH[4]==='Y'?1.5:.8;for(const k in H.oy)H.oy[k]=Math.round(H.oy[k]+b);}}")
D = {}
for l in open(os.path.join(root, 'data', 'oyrec2026.txt'), encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.strip().split('|'); D[p[0]] = p[1:]
js = open(os.path.join(here, 'oy343_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>var OYREC=' + json.dumps(D, ensure_ascii=False) + ';\n' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s), len(D))
