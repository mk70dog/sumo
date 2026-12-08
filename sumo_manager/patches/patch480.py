# v477 海外へスカウトに行く(外国出身の枠が空いているとき・5 日)。patches/fs480_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=476;","const APPV=477;")
rep("const SAVE='sumoManager476',SAVE475","const SAVE='sumoManager477',SAVE476='sumoManager476',SAVE475")
rep("[SAVE475,SAVE474","[SAVE476,SAVE475,SAVE474")
rep("<title>sumo's world v476</title>","<title>sumo's world v477</title>")
js=open('patches/fs480_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
