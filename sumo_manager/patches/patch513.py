# v510 おまかせ二人相撲・第 2 歩:大事な出来事と新弟子の動きだけ聞き、ほかは親方が決める・スカウト比べに「次の場所まで進める」。patches/omk513_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=509;","const APPV=510;")
rep("const SAVE='sumoManager509',SAVE508","const SAVE='sumoManager510',SAVE509='sumoManager509',SAVE508")
rep("[SAVE508,SAVE507","[SAVE509,SAVE508,SAVE507")
rep("<title>sumo's world v509</title>","<title>sumo's world v510</title>")
rep('<span class="nx">週の予定・外出(次の版)</span><span class="nx">お金・後援会・スタッフ(次の版)</span><span class="nx">週の出来事(大事なものだけ聞く・次の版)</span><span class="nx">場所ごとに進める(次の版)</span>',
    '<span>週の出来事(大事なものと新弟子の動きだけ聞く)</span><span>相談・面談・後援会やタニマチのつきあい</span><span>場所ごとに進める(▶▶ 次の場所まで)</span><span>部屋日誌に親方の決めたことを残す</span>')
rep("</body>",open('patches/omk513_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
