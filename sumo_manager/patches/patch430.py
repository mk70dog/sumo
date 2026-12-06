# v427 新弟子の札:「取り合い」の札と名前が細く折れてはみ出るのを直す
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=426;\nconst SAVE='sumoManager426',SAVE425", "const APPV=427;\nconst SAVE='sumoManager427',SAVE426='sumoManager426',SAVE425")
rep('[SAVE425,SAVE424', '[SAVE426,SAVE425,SAVE424')
rep('<title>Grand Sumo Manager v426', '<title>Grand Sumo Manager v427')
css='<style id="trk427">/* v427 札の名前と「取り合い」は折らない(「取り合い」の札は、すもう人生の線の .trk{height:34px} と名前がかぶって高くなっていた)。入らないときは札ごと次の行へ */html body .nr.nc .t{flex-wrap:wrap;row-gap:4px}html body .nr.nc .t b{white-space:nowrap;flex:0 1 auto;min-width:0}html body .nr.nc .t .trk{white-space:nowrap;flex:0 0 auto;margin:0;height:auto;position:static;line-height:1.5;padding:2px 8px}</style>\n'
rep('</body>\n</html>', css+'</body>\n</html>')
open(dst,'w',encoding='utf-8').write(s)
