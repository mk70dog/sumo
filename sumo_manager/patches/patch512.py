# v509 おまかせ二人相撲・第 1 歩(見本 omk1〜omk4)。patches/omk512_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=508;","const APPV=509;")
import re
m=re.search(r"const SAVE='sumoManager508',SAVE507",s)
if not m: raise SystemExit('save key')
rep("const SAVE='sumoManager508',SAVE507","const SAVE='sumoManager509',SAVE508='sumoManager508',SAVE507")
rep("[SAVE507,SAVE506","[SAVE508,SAVE507,SAVE506")
rep("<title>sumo's world v508</title>","<title>sumo's world v509</title>")
rep("</body>",open('patches/omk512_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
