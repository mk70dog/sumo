# v508 システムログ → Claude(画像・コメントつきで mk70dog/sumo の reports 枝へ。Claude に送る設定)(patches/cl511_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=507;","const APPV=508;")
rep("const SAVE='sumoManager507',SAVE506","const SAVE='sumoManager508',SAVE507='sumoManager507',SAVE506")
rep("[SAVE506,SAVE505","[SAVE507,SAVE506,SAVE505")
rep("<title>sumo's world v507</title>","<title>sumo's world v508</title>")
js=open('patches/cl511_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
