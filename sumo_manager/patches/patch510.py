# v507 使っていないときは画面の動きを止める(patches/zz510_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=506;","const APPV=507;")
rep("const SAVE='sumoManager506',SAVE505","const SAVE='sumoManager507',SAVE506='sumoManager506',SAVE505")
rep("[SAVE505,SAVE504","[SAVE506,SAVE505,SAVE504")
rep("<title>sumo's world v506</title>","<title>sumo's world v507</title>")
js=open('patches/zz510_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
