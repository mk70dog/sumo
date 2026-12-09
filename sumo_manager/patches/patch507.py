# v504 育つまでが長い:A「次の場所まで進める」+ B「場所の通信簿」(見本 ab1+ab3。patches/ab507_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=503;","const APPV=504;")
rep("const SAVE='sumoManager503',SAVE502","const SAVE='sumoManager504',SAVE503='sumoManager503',SAVE502")
rep("[SAVE502,SAVE501","[SAVE503,SAVE502,SAVE501")
rep("<title>sumo's world v503</title>","<title>sumo's world v504</title>")
js=open('patches/ab507_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
