# v483 新弟子タブ「今週の親方の予定」に部屋付き親方も出す。patches/sd486_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=482;","const APPV=483;")
rep("const SAVE='sumoManager482',SAVE481","const SAVE='sumoManager483',SAVE482='sumoManager482',SAVE481")
rep("[SAVE481,SAVE480","[SAVE482,SAVE481,SAVE480")
rep("<title>sumo's world v482</title>","<title>sumo's world v483</title>")

js=open('patches/sd486_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)

