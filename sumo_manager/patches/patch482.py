# v479 チェックしていた新弟子がよその部屋に入門したら部屋タブで知らせる(マネージャーか仲の良い記者から)。patches/ck482_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=478;","const APPV=479;")
rep("const SAVE='sumoManager478',SAVE477","const SAVE='sumoManager479',SAVE478='sumoManager478',SAVE477")
rep("[SAVE477,SAVE476","[SAVE478,SAVE477,SAVE476")
rep("<title>sumo's world v478</title>","<title>sumo's world v479</title>")
js=open('patches/ck482_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
