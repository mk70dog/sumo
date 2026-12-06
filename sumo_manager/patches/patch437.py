# v434 力士タブ・新弟子タブとも iPad 横は 1 列に 3 人、札の大きさを同じに(ダルマさん「新弟子タブも3人並びにする サイズは力士タブと同じサイズにする」)
# 力士タブは minmax(250px) の自動で、画面の幅しだいで 3 人にも 4 人にもなっていた(1133px でぎりぎり 4 人)。→ 両方とも決まった列の数にする。
# 新弟子の並びは力士タブ(欄の中)より左右が 11px ずつ広いので、そのぶん内側に寄せて同じ幅にする。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=433;\nconst SAVE='sumoManager433',SAVE432", "const APPV=434;\nconst SAVE='sumoManager434',SAVE433='sumoManager433',SAVE432")
rep('[SAVE432,SAVE431', '[SAVE433,SAVE432,SAVE431')
rep('<title>Grand Sumo Manager v433', '<title>Grand Sumo Manager v434')
css=('<style id="col437">/* v434 力士タブ・新弟子タブ:iPad 横 3 列・900px 以下 2 列・500px 以下 1 列。札の大きさをそろえる */'
 'html body #app .rgw .cards,html body #app .nl.ncg{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:12px!important}'
 'html body #app .nl.ncg{padding:0 11px}html body #app .nr.nc.xs{min-height:283px}'
 '@media(max-width:900px){html body #app .rgw .cards,html body #app .nl.ncg{grid-template-columns:repeat(2,minmax(0,1fr))!important}}'
 '@media(max-width:500px){html body #app .rgw .cards,html body #app .nl.ncg{grid-template-columns:1fr!important}html body #app .nl.ncg{padding:0}}'
 '</style>\n')
rep('</body>\n</html>', css+'</body>\n</html>')
open(dst,'w',encoding='utf-8').write(s)
