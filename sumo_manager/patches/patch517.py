# v514 おまかせ二人相撲の親方を「独立する親方を選ぶ」と同じ画面で選ぶ。patches/oy517_omk.js・oy517_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=513;","const APPV=514;")
rep("const SAVE='sumoManager513',SAVE512","const SAVE='sumoManager514',SAVE513='sumoManager513',SAVE512")
rep("[SAVE512,SAVE511","[SAVE513,SAVE512,SAVE511")
rep("<title>sumo's world v513</title>","<title>sumo's world v514</title>")
rep("/* --- 親の窓 --- */",open('patches/oy517_omk.js',encoding='utf-8').read()+"\n/* --- 親の窓 --- */")
# 親:窓ではなく画面へ
rep("UI.omk={P:'',T:'四'};hostWin();};","UI.omk={P:'',T:'四'};UI.start='omk';UI.title=true;render();window.scrollTo(0,0);};\nwindow.omkListHTML=omkListHTML;")
# 子:部屋の選択の代わりに同じ画面
rep("   if(o.plan&&o.det)return mpBar()+'<div class=\"pn\">'+oyaDetHTML(o.plan,o.det,'g')+'</div>';\n","   return mpBar()+'<div class=\"omkl\">'+omkListHTML('g')+'</div>';\n")
rep("</body>",open('patches/oy517_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
