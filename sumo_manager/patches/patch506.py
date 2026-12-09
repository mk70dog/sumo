# v503「こんな親方に来てほしい」を見本 coq1 に、アマチュア大会を見本 ama2 に(patches/cq506_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=502;","const APPV=503;")
rep("const SAVE='sumoManager502',SAVE501","const SAVE='sumoManager503',SAVE502='sumoManager502',SAVE501")
rep("[SAVE501,SAVE500","[SAVE502,SAVE501,SAVE500")
rep("<title>sumo's world v502</title>","<title>sumo's world v503</title>")
js=open('patches/cq506_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
