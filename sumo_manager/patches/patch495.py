# v492 部屋付き親方は話が決まってから「雇う(迎える)」が出る(見本 cohire A)。patches/coh495_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=491;","const APPV=492;")
rep("const SAVE='sumoManager491',SAVE490","const SAVE='sumoManager492',SAVE491='sumoManager491',SAVE490")
rep("[SAVE490,SAVE489","[SAVE491,SAVE490,SAVE489")
rep("<title>sumo's world v491</title>","<title>sumo's world v492</title>")
rep("""'<div class="btns" style="margin-top:10px"><button class="btn main" onclick="closeM();doHire('+sid+')">'+(R.length?'声をかける':'雇う')+'</button>""",
"""'<div class="btns" style="margin-top:10px">'+(window.coMainBtn?coMainBtn(s,sid,R):'<button class="btn main" onclick="closeM();doHire('+sid+')">'+(R.length?'声をかける':'雇う')+'</button>')+'""")
rep("</body>",open('patches/coh495_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
