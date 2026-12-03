# v354 -> v355:力士タブの弟子を全員「入門したばかり」と同じ札の形に(ダルマさん「全員したの力士と同じ表示にする サンプル」→見本 samples/rkcard358_*→「実施」)。
# rkFold は段ごとのたたみ(関取・幕下・三段目・序二段以下)はそのままにして、中身を表(table)から、もとの札(.cards の中の .card)に戻す。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=354;\nconst SAVE='sumoManager354',SAVE353", "const APPV=355;\nconst SAVE='sumoManager355',SAVE354='sumoManager354',SAVE353")
rep('[SAVE353,SAVE352', '[SAVE354,SAVE353,SAVE352')
rep('<title>Grand Sumo Manager v354', '<title>Grand Sumo Manager v355')
rep("w.className='rgw';w.appendChild(table(L));", "w.className='rgw';{const cc2=document.createElement('div');cc2.className='cards';L.forEach(x=>cc2.appendChild(x.c));w.appendChild(cc2);}")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
