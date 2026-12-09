# v493 取組の動画で手が伸びすぎる → 肩から手までの長さに上限(見本 te493 の A。体の半分の幅 h の 1.6 倍=体の幅の 0.8 倍。推定)。
# 倒れて手足を広げるとき(fx.lie)は前のまま。window.DHARM で変えられる。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=492;","const APPV=493;")
rep("const SAVE='sumoManager492',SAVE491","const SAVE='sumoManager493',SAVE492='sumoManager492',SAVE491")
rep("[SAVE491,SAVE490","[SAVE492,SAVE491,SAVE490")
rep("<title>sumo's world v492</title>","<title>sumo's world v493</title>")
a=" const a1=g.querySelector('.a1'),a2=g.querySelector('.a2');a1.setAttribute('x1',h*.3);"
rep(a," /* v493 腕の長さの上限(肩から手まで。h=体の半分の幅。見本 te493 A、推定)。相手が遠いと手は途中で止まる */if(!((fx&&fx.lie)>0)){const LM=(window.DHARM||1.6)*h;[[h1,-1],[h2,1]].forEach(([v,sg])=>{const sx=h*.3,sy=sg*h*.75,dx=v[0]-sx,dy=v[1]-sy,l=Math.hypot(dx,dy);if(l>LM){v[0]=sx+dx*LM/l;v[1]=sy+dy*LM/l;}});}\n"+a)
open(dst,'w',encoding='utf-8').write(s)
