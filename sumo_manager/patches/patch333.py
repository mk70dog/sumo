# v329 -> v330:はたき込み(引く技)の動画をわかりやすく(ダルマさん「叩き込みの動画がわかりにくい」→ 案 →「勝つ方の力士の腕が前に伸びすぎ 勝つがわが少し横を向いたほうがいい 動画サンプル」)。
# 勝つ側:横へ大きく体を開き、少し横を向く(wspin)。腕は短く(体の 1.5 倍まで)。負ける側:土俵の内側で止まり(半径 0.8 まで)、ほとんど回らず前のめり、両手の跡と「手をついた!」。
# ダルマさん「B 他の引き技は同じようにする」:はたいたあとを 1.5 倍ゆっくり(見本 B。sp .55→.37)。引く技(dhType が hiki:はたき込み・引き落とし・引っ掛け・肩透かし・突き落とし・とったり・素首落とし・巻き落とし・つき手・つきひざ)はみな同じ形。
# 勝つ側の札のことばを決まり手に合わせる(はたいた!/引いた!/肩透かし!/突き落とした!/腕を取った!)。
# usage: python3 patch333.py 前.html 後.html [fast]   fast を付けると見本 A の速さ(.55)
import sys, os
src, dst = sys.argv[1], sys.argv[2]; fast = len(sys.argv) > 3 and sys.argv[3] == 'fast'
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=329;\nconst SAVE='sumoManager329',SAVE328", "const APPV=330;\nconst SAVE='sumoManager330',SAVE329='sumoManager329',SAVE328")
rep('[SAVE328,SAVE327', '[SAVE329,SAVE328,SAVE327')
rep('<title>Grand Sumo Manager v329', '<title>Grand Sumo Manager v330')
# 計画:負ける側の止まる場所を土俵の内側に
rep("out=[ch[0]-dir[0]*.62,ch[1]-dir[1]*.62];how='落ちた';}",
    "{let o=[ch[0]-dir[0]*.42+dir[1]*sd*.1,ch[1]-dir[1]*.42-dir[0]*sd*.1];const r=Math.hypot(o[0],o[1]);if(r>.8)o=[o[0]*.8/r,o[1]*.8/r];out=o;}how='落ちた';}")
# 動き:勝つ側は横へ体を開いて少し横向き、負ける側はほとんど回らない
rep("W=[W[0]+pv[0]*.32*s2+dx*.04*s2,W[1]+pv[1]*.32*s2+dy*.04*s2];", "W=[W[0]+pv[0]*.42*s2+dx*.02*s2,W[1]+pv[1]*.42*s2+dy*.02*s2];const wsp=-pl.sd*38*s2;")
rep("spin=pl.sd*90*sp*sp*(3-2*sp);", "spin=pl.sd*14*sp*sp*(3-2*sp);")
rep("slap:u2>.18&&u2<.5});}", "slap:u2>.18&&u2<.5,wspin:wsp,hand:u2>=.72});}")
# 腕:相手まで伸ばさない
rep("const L=Math.max(h+8,dist*.85);h1=[L,-h*.25];h2=[L,h*.25];ext=[1,1];", "const L=Math.min(h*1.5,Math.max(h+6,dist*.55));h1=[L,-h*.4];h2=[L*.85,h*.5];ext=[1,1];")
# 描く:勝つ側の向き・両手の跡
rep("sv._landed=0;", "sv._landed=0;sv.querySelectorAll('.hkm').forEach(e=>e.remove());")
rep("if(p.spin!==undefined){lf.spin=p.spin;", "wf.spin=p.wspin||0;if(p.hand&&!lf.hand){lf.hand=1;lf.tag='手をついた!';(p.lose==='E'?tagT.E=ts:tagT.W=ts);}if(p.spin!==undefined){lf.spin=p.spin;")
# 負ける側:手を前に出して土につく。手の先に両手の跡(はじめの 1 回だけ置く)
rep("else{h1=[h,-h-10];h2=[h,h+10];}\n /* v285 倒れて", "else if(fx.hand){h1=[h*1.55,-h*.5];h2=[h*1.55,h*.5];if(fx.hand===1){fx.hand=2;try{const A=(a+(fx.spin||0))*Math.PI/180,co=Math.cos(A),si=Math.sin(A);const NS='http://www.w3.org/2000/svg';const gm=document.createElementNS(NS,'g');gm.setAttribute('class','hkm');[h1,h2].forEach(v=>{const px=x+(v[0]+5)*co-v[1]*si,py=y+(v[0]+5)*si+v[1]*co;const c=document.createElementNS(NS,'ellipse');c.setAttribute('cx',px.toFixed(1));c.setAttribute('cy',py.toFixed(1));c.setAttribute('rx',9);c.setAttribute('ry',6);c.setAttribute('fill','#7a5a30');c.setAttribute('opacity','.6');c.setAttribute('transform','rotate('+(A*180/Math.PI).toFixed(0)+' '+px.toFixed(1)+' '+py.toFixed(1)+')');gm.appendChild(c);});g.parentNode.insertBefore(gm,g.parentNode.firstElementChild&&g.parentNode.querySelector('.ge,.gw')||g);}catch(z){}}}\n else{h1=[h,-h-10];h2=[h,h+10];}\n /* v285 倒れて")
rep("else if((pl.T==='nage'||pl.T==='hiki')&&pt>=pl.fin+.01)sp=.55;", "else if((pl.T==='nage'||pl.T==='hiki')&&pt>=pl.fin+.01)sp=pl.T==='hiki'?(window.DHHK||.37):.55;")
rep("wf.tag='はたいた!';", "wf.tag=/はたき|叩き|素首/.test(pl.k)?'はたいた!':/引き落とし|引っ掛け/.test(pl.k)?'引いた!':/肩透かし/.test(pl.k)?'肩透かし!':/突き落とし|巻き落とし/.test(pl.k)?'突き落とした!':/とったり/.test(pl.k)?'腕を取った!':/つき手|つきひざ/.test(pl.k)?'':'はたいた!';")
if fast: rep('</body>\n</html>', '<script>window.DHHK=.55;</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
