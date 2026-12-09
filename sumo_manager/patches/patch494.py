# v491 海外スカウトで会った子にも見立ての記録と「親方が会った回数」を残す。patches/fsl494_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=490;","const APPV=491;")
rep("const SAVE='sumoManager490',SAVE489","const SAVE='sumoManager491',SAVE490='sumoManager490',SAVE489")
rep("[SAVE489,SAVE488","[SAVE490,SAVE489,SAVE488")
rep("<title>sumo's world v490</title>","<title>sumo's world v491</title>")
rep("viewPros(p,T.mk);G.pros.push(p);","viewPros(p,T.mk);if(window.fsLog)fsLog(p,T);G.pros.push(p);")
rep("</body>",open('patches/fsl494_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
