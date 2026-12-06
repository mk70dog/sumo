# v436 「部屋付き親方」タブの札も絵と今の名(patches/co439_ui.js)
import sys,os
here=os.path.dirname(os.path.abspath(__file__))
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=435;\nconst SAVE='sumoManager435',SAVE434", "const APPV=436;\nconst SAVE='sumoManager436',SAVE435='sumoManager435',SAVE434")
rep('[SAVE434,SAVE433', '[SAVE435,SAVE434,SAVE433')
rep('<title>Grand Sumo Manager v435', '<title>Grand Sumo Manager v436')
js=open(os.path.join(here,'co439_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', js+'</body>\n</html>')
open(dst,'w',encoding='utf-8').write(s)
