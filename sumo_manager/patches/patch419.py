# v415 -> v416:経営タブのお金の帯とグラフの色を和風に(ダルマさん 12-06「色を和風にする」→ 見本 wa419 の「3 渋め(わび)」)
# 帯:黄土 #b8913f・納戸 #3b6378・松葉 #4f6b3a・蘇芳 #8e3b4a・弁柄 #9a4a2e・灰汁 #6e6a5c。資金の移り変わりの「閉じる線」を朱 → 弁柄(明るめ #c0603e)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=415;\nconst SAVE='sumoManager415',SAVE414", "const APPV=416;\nconst SAVE='sumoManager416',SAVE415='sumoManager415',SAVE414")
rep('[SAVE414,SAVE413', '[SAVE415,SAVE414,SAVE413')
rep('<title>Grand Sumo Manager v415', '<title>Grand Sumo Manager v416')
rep("const pal=['#c9a24a','#7fa8d8','#8fd08f','#d88fb8','#e8a86a','#9a8f7a'];", "const pal=['#b8913f','#3b6378','#4f6b3a','#8e3b4a','#9a4a2e','#6e6a5c'];")
i = s.find('function chart(){'); j = i + 2500
seg = s[i:j].replace('stroke="#e8806a"', 'stroke="#c0603e"').replace('fill="#e8806a"', 'fill="#c0603e"')
if seg == s[i:j]: raise SystemExit('chart の色が見つからない')
s = s[:i] + seg + s[j:]
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
