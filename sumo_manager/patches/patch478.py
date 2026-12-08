# v475 場所ごとの伸び(案 A:「この週|この場所」の切りかえ、先場所との比べ)。週の伸びを丸めずに。patches/kb478_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=474;","const APPV=475;")
rep("const SAVE='sumoManager474',SAVE473","const SAVE='sumoManager475',SAVE474='sumoManager474',SAVE473")
rep("[SAVE473,SAVE472","[SAVE474,SAVE473,SAVE472")
rep("<title>sumo's world v474</title>","<title>sumo's world v475</title>")
js=open('patches/kb478_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
