# v497 注目の選手の札に「おすすめ作戦」のスイッチ(見本 osrec の B)。patches/osr500_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=496;","const APPV=497;")
rep("const SAVE='sumoManager496',SAVE495","const SAVE='sumoManager497',SAVE496='sumoManager496',SAVE495")
rep("[SAVE495,SAVE494","[SAVE496,SAVE495,SAVE494")
rep("<title>sumo's world v496</title>","<title>sumo's world v497</title>")
rep("window.adRecAll=function(){","window.adSim=adSim;window.adCur=adCur;window.adRecAll=function(){")
rep("""'</div></div></div><div class="osbs">'+t+n+'</div>'+(bt?""","""'</div></div>'+(window.osRecSw?osRecSw(id):'')+'</div><div class="osbs">'+t+n+'</div>'+(window.osRecNote?osRecNote(id):'')+(bt?""")
rep("</body>",open('patches/osr500_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
