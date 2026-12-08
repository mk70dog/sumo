# v486 チェックしていた子に、よその部屋が声をかけ始めたら、部屋タブの札でも知らせる(ダルマさん「1 実施」)。声をかける部屋が途中で増える仕組みも足す(「実施」)。patches/ckr489_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=485;","const APPV=486;")
rep("const SAVE='sumoManager485',SAVE484","const SAVE='sumoManager486',SAVE485='sumoManager485',SAVE484")
rep("[SAVE484,SAVE483","[SAVE485,SAVE484,SAVE483")
rep("よその部屋が動いたら部屋日誌で知らせます","よその部屋が声をかけたり入門させたりしたら、部屋タブの札と部屋日誌で知らせます")
rep("<title>sumo's world v485</title>","<title>sumo's world v486</title>")
js=open('patches/ckr489_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
