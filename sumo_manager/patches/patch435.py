# v432 力士タブの札を「錦絵札」(見本 A)に。画面は patches/rk435_ui.js
import sys,os
here=os.path.dirname(os.path.abspath(__file__))
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=431;\nconst SAVE='sumoManager431',SAVE430", "const APPV=432;\nconst SAVE='sumoManager432',SAVE431='sumoManager431',SAVE430")
rep('[SAVE430,SAVE429', '[SAVE431,SAVE430,SAVE429')
rep('<title>Grand Sumo Manager v431', '<title>Grand Sumo Manager v432')
js=open(os.path.join(here,'rk435_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', js+'</body>\n</html>')
open(dst,'w',encoding='utf-8').write(s)
