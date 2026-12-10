# v505 二人相撲でも「▶▶ 次の場所まで進める」(見本 ab2p。patches/ab508_ui.js)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=504;","const APPV=505;")
rep("const SAVE='sumoManager504',SAVE503","const SAVE='sumoManager505',SAVE504='sumoManager504',SAVE503")
rep("[SAVE503,SAVE502","[SAVE504,SAVE503,SAVE502")
rep("<title>sumo's world v504</title>","<title>sumo's world v505</title>")
# v504 の一人相撲の欄も #nav より後ろに置く(二人相撲の帯の上に出ないように)
rep("if(want&&!document.querySelector('.abgo')){const a=document.querySelector('#app');const f=a&&[...a.children].find(c=>c.id!=='hdr'&&c.id!=='nav'&&c.tagName!=='IMG'&&!c.matches('.ktabs,#mdl'));",
    "if(want&&!document.querySelector('.abgo')){const a=document.querySelector('#app');const L=a?[...a.children]:[];const ni=L.findIndex(c=>c.id==='nav');const f=L.slice(ni+1).find(c=>c.tagName!=='IMG'&&!c.matches('.ktabs,#mdl'));")
js=open('patches/ab508_ui.js',encoding='utf-8').read()
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,'<script>'+js+'</script>\n'+end)
open(dst,'w',encoding='utf-8').write(s)
