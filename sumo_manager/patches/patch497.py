# v494 メディアの学生の記事の札に、その学校とのつきあい(関係の帯・挨拶・出稽古)。見本 ms497 の B。patches/msi497_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=493;","const APPV=494;")
rep("const SAVE='sumoManager493',SAVE492","const SAVE='sumoManager494',SAVE493='sumoManager493',SAVE492")
rep("[SAVE492,SAVE491","[SAVE493,SAVE492,SAVE491")
rep("<title>sumo's world v493</title>","<title>sumo's world v494</title>")
rep("(x.rd?':'+esc(x.rd):'')+'</div></div>';}).join('')+'</div>'+",
    "(x.rd?':'+esc(x.rd):'')+'</div>'+(window.mSchHTML?mSchHTML(x):'')+'</div>';}).join('')+'</div>'+")
rep("function schoolPanel(){const L=SCH.map(x=>x[0]).sort((a,b)=>(G.rel[b]||0)-(G.rel[a]||0)).slice(0,12);",
    "function schoolPanel(){const L=SCH.map(x=>x[0]).sort((a,b)=>(G.rel[b]||0)-(G.rel[a]||0)).slice(0,12);/* v494 メディアの記事から手を打った学校も出す */if(G.relPin)Object.keys(G.relPin).forEach(n=>{if(schOf(n)&&!L.includes(n))L.push(n);});")
rep("</body>",open('patches/msi497_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
