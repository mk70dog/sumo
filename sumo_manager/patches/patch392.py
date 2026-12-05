# v388 -> v389:新弟子の札を押しても窓が開かないことがある不具合(ダルマさん 12-05「カードを選択しても開かないことがある」)
# v382 の窓は、札の下の中身(.nopen)を窓へ移して開く。閉じると窓の中身を消すので、画面を作り直す前に同じ札をもう一度押すと、
# 中身が見つからず開かなかった(ほかの札を開いたあとに前の札へ戻ったときも同じ)。移した中身を札に覚えておき、なければそれを使う。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=388;\nconst SAVE='sumoManager388',SAVE387", "const APPV=389;\nconst SAVE='sumoManager389',SAVE388='sumoManager388',SAVE387")
rep('[SAVE387,SAVE386', '[SAVE388,SAVE387,SAVE386')
rep('<title>Grand Sumo Manager v388', '<title>Grand Sumo Manager v389')
rep("const box=r&&r.nextElementSibling&&r.nextElementSibling.classList.contains('nopen')?r.nextElementSibling:null;",
    "const box=r?(r.nextElementSibling&&r.nextElementSibling.classList.contains('nopen')?(r._npBox=r.nextElementSibling):(r._npBox||null)):null;")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
