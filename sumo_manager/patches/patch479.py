# v476 年齢の札(伸び盛り・円熟・下り坂+下り坂まであと何年)。patches/ag479_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=475;","const APPV=476;")
rep("const SAVE='sumoManager475',SAVE474","const SAVE='sumoManager476',SAVE475='sumoManager475',SAVE474")
rep("[SAVE474,SAVE473","[SAVE475,SAVE474,SAVE473")
rep("<title>sumo's world v475</title>","<title>sumo's world v476</title>")
js=open('patches/ag479_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
