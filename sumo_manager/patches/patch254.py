# v250 -> v251:全画面の再生の東西の札から力士の絵を消し、上から下までの細長い黒い帯にする(ダルマさん「札の画像を消去 サンプル3」→ 見本 nc1〜nc3 →「3」)。
#   あわせて霧島・竜鳳・栃大海の絵(ダルマさん「霧島」と、化粧廻しに名がある絵 2 枚。data/portraits251.json・pi251_ui.js)。
#   四股名は大きな金の字の縦書き。帯は土俵の絵の上 11% から下 24% まで。決まり手の札が出ている間に薄くなるのは v247 のまま。
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=250;\nconst SAVE='sumoManager250',SAVE249", "const APPV=251;\nconst SAVE='sumoManager251',SAVE250='sumoManager250',SAVE249")
rep('[SAVE249,SAVE248', '[SAVE250,SAVE249,SAVE248')
rep('<title>Grand Sumo Manager v250', '<title>Grand Sumo Manager v251')
css = ('<style>/* v251 東西の札:絵を消して細長い黒い帯(見本 nc3) */'
       '#fsov .wcc img,#fsov .wcc .noimg{display:none!important}'
       '#fsov .wcc{width:auto!important;top:11%!important;bottom:24%!important;padding:10px 7px!important;background:linear-gradient(180deg,rgba(10,6,3,.88),rgba(30,18,8,.88))!important;border:1px solid #c9a24a!important;outline:1px solid rgba(201,162,74,.4);outline-offset:3px}'
       '#fsov .wcc .tx{height:100%;align-items:center}'
       '#fsov .wcc .nm{font-size:clamp(20px,2.8vw,36px)!important;color:#f3d98a!important;letter-spacing:6px!important}</style>\n')
rep('</body>\n</html>', css + open(os.path.join(here, 'pi251_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
