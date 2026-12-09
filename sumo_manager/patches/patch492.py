# v489 ①記録タブの新着を分かりやすく(見本 krnew_C)②場所中は新弟子に会いに行けない。patches/krn492_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=488;","const APPV=489;")
rep("const SAVE='sumoManager488',SAVE487","const SAVE='sumoManager489',SAVE488='sumoManager488',SAVE487")
rep("[SAVE487,SAVE486","[SAVE488,SAVE487,SAVE486")
rep("<title>sumo's world v488</title>","<title>sumo's world v489</title>")
js=open('patches/krn492_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
