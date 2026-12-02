# v332 -> v333:記録タブの「メディア」の帯が、画面のいちばん上(部屋の名前の帯より上)に出る不具合を直す(ダルマさん iPad の写真「メディアタブ上にタブが出る?」)。
# 原因:v194 の「新しい記事を上にまとめる」(mkK)が、メディアの欄を「いちばん外の箱の先頭」へ動かしていた。v322 で記録タブを分類のタブにしてから、
#       いちばん外の箱が画面全体(#app)になり、部屋の名前の帯より上へ動いていた。分類のタブ(.krt)があるときは動かさない(タブで分けてあるので要らない)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=332;\nconst SAVE='sumoManager332',SAVE331", "const APPV=333;\nconst SAVE='sumoManager333',SAVE332='sumoManager332',SAVE331")
rep('[SAVE331,SAVE330', '[SAVE332,SAVE331,SAVE330')
rep('<title>Grand Sumo Manager v332', '<title>Grand Sumo Manager v333')
rep("const top=dt.parentElement;if(top&&top.parentElement)top.parentElement.insertBefore(top,top.parentElement.querySelector('.pn,details,div'));",
    "const top=dt.parentElement;if(top&&top.parentElement&&!document.querySelector('.krt')&&top.parentElement.id!=='app')top.parentElement.insertBefore(top,top.parentElement.querySelector('.pn,details,div'));")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
