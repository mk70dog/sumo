# v513 部屋付き親方 58 人の実際の取り口(data/oytori2026.txt)。patches/oy516_ui.js
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=512;","const APPV=513;")
rep("const SAVE='sumoManager512',SAVE511","const SAVE='sumoManager513',SAVE512='sumoManager512',SAVE511")
rep("[SAVE511,SAVE510","[SAVE512,SAVE511,SAVE510")
rep("<title>sumo's world v512</title>","<title>sumo's world v513</title>")
# おまかせの窓:始めるときの取り口・札・詳細
rep("function oyTR(x){const c=","function oyTR(x){if(window.OYTORI&&OYTORI[x.sh])return OYTORI[x.sh];const c=")
rep("<div class=\"s\">得意:'+bestTk(sk)+'の指導'","<div class=\"s\">'+(window.OYTORI&&OYTORI[c.sh]?'現役は'+OYTRN[OYTORI[c.sh]]+'・':'')+'得意:'+bestTk(sk)+'の指導'")
rep("<dt>現役の最高位</dt><dd>'+E(c.top)+'</dd>'+(rec?","<dt>現役の最高位</dt><dd>'+E(c.top)+'</dd>'+(window.OYTORI&&OYTORI[c.sh]?'<dt>現役の取り口</dt><dd>'+OYTRN[OYTORI[c.sh]]+'</dd>':'')+(rec?")
rep("稽古の得意分野は、この能力のいちばん高い指導になります。","稽古の得意分野は、現役時代の取り口(分かる親方)か、この能力のいちばん高い指導になります。")
# 独立の窓の隠しの取り口:本人の取り口を先に
rep("const sk=dokSk(n)||{};hide(","const sk=dokSk(n)||{};const _x=dokList().find(y=>y.n===n);const _r=_x&&window.OYTORI&&OYTORI[_x.sh];if(_r){hide(_r);return r;}hide(")
rep("</body>",open('patches/oy516_ui.js',encoding='utf-8').read()+"</body>")
open(dst,'w',encoding='utf-8').write(s)
