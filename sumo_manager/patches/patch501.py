# v498 目利きは経験で上がる:部屋付き親方の会いに行く・海外視察にも(patches/mk501_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=497;","const APPV=498;")
rep("const SAVE='sumoManager497',SAVE496","const SAVE='sumoManager498',SAVE497='sumoManager497',SAVE496")
rep("[SAVE496,SAVE495","[SAVE497,SAVE496,SAVE495")
rep("<title>sumo's world v497</title>","<title>sumo's world v498</title>")
js=open('patches/mk501_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
