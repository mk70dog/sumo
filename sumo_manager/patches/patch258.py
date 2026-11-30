# v254 -> v255:今場所の目標のごほうびを大きくし、続けて果たすと上乗せする(ダルマさん「ごほうびを大きくする案や、続けて果たすと上乗せする案」→ 案 1〜3 →「実施」)。
#   案 1:やさしい 評判+1・後援会+10・10 万円/ふつう +2・+25・40 万円/むずかしい +4・+50・100 万円(前は +0.5/+5/0、+1/+10/20、+2/+20/50)。数字は推定。
#   案 2:続けて果たした回数(omH().mokS)。2 場所 1.2 倍・3〜4 場所 1.4 倍・5 場所以上 1.6 倍。やさしい目標は回数は数えるが倍率は 1。届かなければ 0 に戻る。5 場所目に知らせ。
#   案 3(目標のボタンにごほうびを出す)は見本を選んでもらってから入れる。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=254;\nconst SAVE='sumoManager254',SAVE253", "const APPV=255;\nconst SAVE='sumoManager255',SAVE254='sumoManager254',SAVE253")
rep('[SAVE253,SAVE252', '[SAVE254,SAVE253,SAVE252')
rep('<title>Grand Sumo Manager v254', '<title>Grand Sumo Manager v255')
rep("const OMRW={e:{rep:.5,sup:5,m:0},n:{rep:1,sup:10,m:20},h:{rep:2,sup:20,m:50}};",
    "const OMRW={e:{rep:1,sup:10,m:10},n:{rep:2,sup:25,m:40},h:{rep:4,sup:50,m:100}};/* v255 */\n"
    "function omMul(lv,sk){if(lv==='e')return 1;return sk>=5?1.6:sk>=3?1.4:sk>=2?1.2:1;}")
rep("M.done=ok?1:-1;const W=OMRW[g.lv]||OMRW.n;",
    "M.done=ok?1:-1;const W0=OMRW[g.lv]||OMRW.n;const sk=ok?(h.mokS||0)+1:0;h.mokS=sk;const mul=omMul(g.lv,sk);"
    "const W={rep:Math.round(W0.rep*mul*10)/10,sup:Math.round(W0.sup*mul),m:Math.round(W0.m*mul)};")
rep("+(W.m?'・ご祝儀 '+W.m+' 万円':'')+'。');}",
    "+(W.m?'・ご祝儀 '+W.m+' 万円':'')+'。'+(sk>=2?'('+sk+' 場所続けて達成'+(mul>1?'・'+mul+' 倍':'')+')':''));"
    "if(sk===5)addNews('親方「5 場所続けて目標を果たした。部屋の評判が上がっているぞ。この調子でいこう。」');}")
rep("else addNews('今場所の目標「'+g.t+'」は届きませんでした。');}",
    "else addNews('今場所の目標「'+g.t+'」は届きませんでした。'+(h.mokS0>=2?'続けて果たした回数は 0 に戻ります。':''));}")
# 届かなかった時の前の回数を残すため、sk を計算する前に保存
rep("M.done=ok?1:-1;const W0=", "M.done=ok?1:-1;h.mokS0=h.mokS||0;const W0=")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
