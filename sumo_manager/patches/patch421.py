# v417 -> v418:選んでいるボタンを「藍の地+金の字」で全部そろえる(ダルマさん 12-06「赤を蒼に変更」→ 見本 ao422 →「藍の地+金の字で全て揃える」)
# 藍 rgb(18,32,58)=トップ画面の左帯・力士の窓のタブと同じ。金の字 #f6d77a、枠は蒼 #3f6fb8。
# そろえたもの:本場所タブの切りかえ(.bsw)・取組板/星取表と幕内/十両(.hstab)・日にち(.hsdays)=赤だった、
#   稽古の切りかえ(.kseg)・新弟子の並べ方の帯(.sxbar)=白い字だった、番付の段(.divbtn)=黒い地だった、設定の切りかえ(.seg)=金の地だった。
#   いちばん上のタブ(部屋・力士…)は金の枠の形なのでそのまま。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=417;\nconst SAVE='sumoManager417',SAVE416", "const APPV=418;\nconst SAVE='sumoManager418',SAVE417='sumoManager417',SAVE416")
rep('[SAVE416,SAVE415', '[SAVE417,SAVE416,SAVE415')
rep('<title>Grand Sumo Manager v417', '<title>Grand Sumo Manager v418')
sel = ','.join('html body #app .%s %s.on,html body .%s %s.on' % (c, t, c, t) for c in ['bsw','hstab','hsdays','kseg','sxbar','ckbar','divbtn','seg','ktabs','srt','krt'] for t in ['button','b'])
rep('</body>\n</html>', '<style id="ai421">/* v418 選んでいるボタンを藍の地+金の字に */' + sel + '{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#3f6fb8!important}</style>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
