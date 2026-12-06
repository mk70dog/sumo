# v431 浴衣姿の絵は関取(十両以上)だけ。幕下以下は「まわし/浴衣」の切りかえを出さず、まわし姿だけ(ダルマさん「関取以外は浴衣姿を表示しない」)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=430;\nconst SAVE='sumoManager430',SAVE429", "const APPV=431;\nconst SAVE='sumoManager431',SAVE430='sumoManager430',SAVE429")
rep('[SAVE429,SAVE428', '[SAVE430,SAVE429,SAVE428')
rep('<title>Grand Sumo Manager v430', '<title>Grand Sumo Manager v431')
rep("if(!gpOK(r)){if(YKR[r.n]&&im){if(YK)im.src=YKR[r.n];f.insertAdjacentHTML('beforeend',btn(id));}return x;}\n   const g=GI[r.gp],s=stg(r);if(im)im.src=YK&&g.y?g.y:gpPic(r);if(g.y)f.insertAdjacentHTML('beforeend',btn(id));",
    "const sk=r.d<=1;/* v431 浴衣は関取だけ */\n   if(!gpOK(r)){if(sk&&YKR[r.n]&&im){if(YK)im.src=YKR[r.n];f.insertAdjacentHTML('beforeend',btn(id));}return x;}\n   const g=GI[r.gp],s=stg(r);if(im)im.src=sk&&YK&&g.y?g.y:gpPic(r);if(sk&&g.y)f.insertAdjacentHTML('beforeend',btn(id));")
open(dst,'w',encoding='utf-8').write(s)
