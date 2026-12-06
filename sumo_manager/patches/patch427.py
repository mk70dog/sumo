# v423 -> v424:二人相撲「独立する(ランダム)」で内弟子を選べるように(ダルマさん 12-06「独立してランダム時は弟子を選べない？」)
# ランダムで決めるのは親方だけにして、そのあと一人用と同じ「連れて行く内弟子を選ぶ」画面(dokSheet)を開く。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=423;\nconst SAVE='sumoManager423',SAVE422", "const APPV=424;\nconst SAVE='sumoManager424',SAVE423='sumoManager423',SAVE422")
rep('[SAVE422,SAVE421', '[SAVE423,SAVE422,SAVE421')
rep('<title>Grand Sumo Manager v423', '<title>Grand Sumo Manager v424')
rep("opt(0,'独立する(ランダム)','親方と内弟子をおまかせで決めて、すぐ始める'", "opt(0,'独立する(ランダム)','親方をおまかせで決めて、連れて行く内弟子を選ぶ'")
rep("const x=L[Math.floor(Math.random()*L.length)];", "const x=L[Math.floor(Math.random()*L.length)];UI.mpNew=1;goStart('dok');setTimeout(()=>{try{dokSheet(x.n);}catch(e){}},60);return;")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
