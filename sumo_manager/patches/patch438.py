# v435 雇う画面の部屋付き親方の札に絵と今の名(patches/co438_ui.js)
import sys,os
here=os.path.dirname(os.path.abspath(__file__))
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=434;\nconst SAVE='sumoManager434',SAVE433", "const APPV=435;\nconst SAVE='sumoManager435',SAVE434='sumoManager434',SAVE433")
rep('[SAVE433,SAVE432', '[SAVE434,SAVE433,SAVE432')
rep('<title>Grand Sumo Manager v434', '<title>Grand Sumo Manager v435')
js=open(os.path.join(here,'co438_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', js+'</body>\n</html>')
open(dst,'w',encoding='utf-8').write(s)
