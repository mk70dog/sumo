# v511 本場所の見せ方(見本 bs1〜bs3):スカウト組の土俵・大一番の予告と結果の大きな札・来場所の番付予想。patches/sk514_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=510;","const APPV=511;")
rep("const SAVE='sumoManager510',SAVE509","const SAVE='sumoManager511',SAVE510='sumoManager510',SAVE509")
rep("[SAVE509,SAVE508","[SAVE510,SAVE509,SAVE508")
rep("<title>sumo's world v510</title>","<title>sumo's world v511</title>")
rep("</body>",open('patches/sk514_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
