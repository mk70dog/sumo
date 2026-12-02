# v330 -> v331:①行司が倒れた・手をついた力士に近づきすぎない(ダルマさん「実施」)②投げ技のとき、投げる側が投げに合わせて横を向く(ダルマさん「投技の時に投げる側が合わせて横を向くようにする サンプル」)。
# ①取組中の行司の位置は、どちらの力士からも 0.55 以上はなす(土俵の半径 1)。近いときは早めに動く。
# ②投げのとき、負ける側が投げる側のまわりを回る角度の NG 倍だけ、投げる側も体を回す(最大 NGM 度)。
# 見本 A(.5・最大 55 度)と B(.85・最大 95 度)を「両方とも使用する」(ダルマさん):大きく振る投げ(上手・下手・掬い・出し投げ・首投げ・一本背負い・網打ち・掛け投げ・櫓・つかみ投げ など、小手投げ以外の「投げ」)は B、ひねる技・小手投げ・掛け・足の技などは A。
# usage: python3 patch334.py 前.html 後.html [NG NGM]   数字を渡すと全部その値(見本用)
import sys, os
src, dst = sys.argv[1], sys.argv[2]
BIG="(/投げ|背負い|網打ち/.test(pl.k)&&!/小手投げ/.test(pl.k))"
NG = sys.argv[3] if len(sys.argv) > 3 else '('+BIG+'?.85:.5)'; NGM = sys.argv[4] if len(sys.argv) > 4 else '('+BIG+'?95:55)'
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=330;\nconst SAVE='sumoManager330',SAVE329", "const APPV=331;\nconst SAVE='sumoManager331',SAVE330='sumoManager330',SAVE329")
rep('[SAVE329,SAVE328', '[SAVE330,SAVE329,SAVE328')
rep('<title>Grand Sumo Manager v330', '<title>Grand Sumo Manager v331')
# ① 行司
rep("gp=[gp[0]+(tx-gp[0])*.06,gp[1]+(ty-gp[1])*.06];",
    "{const dn=Math.min(Math.hypot(gp[0]-p.E[0],gp[1]-p.E[1]),Math.hypot(gp[0]-p.W[0],gp[1]-p.W[1]));const kk=dn<.65?.16:.06;gp=[gp[0]+(tx-gp[0])*kk,gp[1]+(ty-gp[1])*kk];}"
    "for(let it=0;it<2;it++)[p.E,p.W].forEach(v=>{const ddx=gp[0]-v[0],ddy=gp[1]-v[1],dd=Math.hypot(ddx,ddy)||1e-3;if(dd<.55)gp=[v[0]+ddx/dd*.55,v[1]+ddy/dd*.55];});{const rg=Math.hypot(gp[0],gp[1]);if(rg>1.02)gp=[gp[0]*1.02/rg,gp[1]*1.02/rg];}")
# ② 投げる側の向き
rep("const aa=a0+da*ee;Lo=[piv[0]+Math.cos(aa)*rr,piv[1]+Math.sin(aa)*rr];",
    "const aa=a0+da*ee;Lo=[piv[0]+Math.cos(aa)*rr,piv[1]+Math.sin(aa)*rr];const NGk=window.DHNG!=null?window.DHNG:%s,NGm=window.DHNGM||%s;const wsp=Math.max(-NGm,Math.min(NGm,da*ee*180/Math.PI*NGk));" % (NG, NGM))
rep("return Object.assign(r0,{stance,push:0,fall:0,lose:pl.winE?'W':'E',spin,flip,air,land:u2>=.75,lie:LIE,lp:FP});}",
    "return Object.assign(r0,{stance,push:0,fall:0,lose:pl.winE?'W':'E',spin,flip,air,land:u2>=.75,lie:LIE,lp:FP,wspin:wsp});}")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
