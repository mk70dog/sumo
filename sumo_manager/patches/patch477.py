# v474 稽古の見える化(メニューの効き目の棒・今週の伸び・疲れの帯と注意)。patches/kv477_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=473;","const APPV=474;")
rep("const SAVE='sumoManager473',SAVE472","const SAVE='sumoManager474',SAVE473='sumoManager473',SAVE472")
rep("[SAVE472,SAVE471","[SAVE473,SAVE472,SAVE471")
rep("<title>sumo's world v473</title>","<title>sumo's world v474</title>")
js=open('patches/kv477_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
