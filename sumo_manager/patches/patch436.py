# v433 新弟子タブの札を錦絵札に(patches/sc436_ui.js)+力士タブの番付ごとの欄を最初からひらく
import sys,os
here=os.path.dirname(os.path.abspath(__file__))
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=432;\nconst SAVE='sumoManager432',SAVE431", "const APPV=433;\nconst SAVE='sumoManager433',SAVE432='sumoManager432',SAVE431")
rep('[SAVE431,SAVE430', '[SAVE432,SAVE431,SAVE430')
rep('<title>Grand Sumo Manager v432', '<title>Grand Sumo Manager v433')
# 力士タブ:関取・幕下・三段目・序二段など は、たたんだことがなければひらいておく(ダルマさん「力士タブ デフォルトをヒラクにする」)
rep("d.className='kacc';if(UI.rkA[key])d.open=true;", "d.className='kacc';if(UI.rkA[key]||(UI.rkA[key]==null&&/^(sk|ms|sd|lo)$/.test(key)))d.open=true;/* v433 */")
js=open(os.path.join(here,'sc436_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', js+'</body>\n</html>')
open(dst,'w',encoding='utf-8').write(s)
