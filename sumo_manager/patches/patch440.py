# v437 スタッフタブのたたむ欄(部屋の人の図・おかみさん・こんな親方に来てほしい・雇える人)を最初からひらく(ダルマさん「デフォルトをヒラクにする」)。自分でたたんだ欄はたたんだまま。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=436;\nconst SAVE='sumoManager436',SAVE435", "const APPV=437;\nconst SAVE='sumoManager437',SAVE436='sumoManager436',SAVE435")
rep('[SAVE435,SAVE434', '[SAVE436,SAVE435,SAVE434')
rep('<title>Grand Sumo Manager v436', '<title>Grand Sumo Manager v437')
rep("d.className='kacc';if(UI.stA[t])d.open=true;", "d.className='kacc';if(UI.stA[t]||UI.stA[t]==null)d.open=true;/* v437 */")
open(dst,'w',encoding='utf-8').write(s)
