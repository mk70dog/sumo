# v229 -> v230:取組の動画(ダルマさんのスクリーンショット 2 枚)
#  1) 懸賞・物言いの表示が土俵の真ん中で力士に重なる →「土俵の上の方に表示」:上寄せにする。
#  2)「まだ横を向いている」:向きを毎フレーム「相手のほう」にしていたので、横にずれながら押す・押し出されたあと横へ流れると
#     2 人を結ぶ線が斜めになり、体ごと横を向いていた。→ 向きは押す方向(取組ごとに決まる)を基準にし、相手のほうへは最大 20 度だけ寄せる。
#     投げ・はたきで回る動き(spin)と、俵の外で倒れる傾き(負けた側、最大 25 度)はそのまま。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=229;\nconst SAVE='sumoManager229',SAVE228", "const APPV=230;\nconst SAVE='sumoManager230',SAVE229='sumoManager229',SAVE228")
rep('[SAVE228,SAVE227', '[SAVE229,SAVE228,SAVE227')
rep('<title>Grand Sumo Manager v229', '<title>Grand Sumo Manager v230')
rep(".cmov{position:absolute;left:0;right:0;top:0;bottom:0;pointer-events:none;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:5}",
    ".cmov{position:absolute;left:0;right:0;top:0;bottom:0;pointer-events:none;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding-top:15%;z-index:5}")
rep("const fxE={heat:0,burst:1,grip:0,tag:''},fxW={heat:0,burst:1,grip:0,tag:''};",
    "const fxE={heat:0,burst:1,grip:0,tag:''},fxW={heat:0,burst:1,grip:0,tag:''};{const aD=Math.atan2(pl.dir[1],pl.dir[0])*180/Math.PI;fxE.fa=pl.winE?aD:aD+180;fxW.fa=pl.winE?aD+180:aD;}")
rep("let a=Math.atan2(q[1]-p[1],q[0]-p[0])*180/Math.PI;",
    "let a=Math.atan2(q[1]-p[1],q[0]-p[0])*180/Math.PI;if(fx&&fx.fa!=null){const dd=((a-fx.fa)%360+540)%360-180;a=fx.fa+Math.max(-20,Math.min(20,dd));}")
# 3) 「保存療法が選択できない」(ダルマさん):けがの治療方針(ope)などの相談が番号(id)なしで作られ、ボタンが doEv('undefined',…) になって何も起きなかった
#    (手術するも同じ)。画面を描く前に、番号のない相談に番号を付ける。保存してある分にも効く。
FIX = "<script>/* v230:番号(id)のない相談に番号を付ける(けがの治療方針のボタンが効かなかった) */(function(){const r0=render;render=function(){try{if(typeof G!=='undefined'&&G&&G.ev)G.ev.forEach(e=>{if(e&&!e.id)e.id=Math.random().toString(36).slice(2,8);});}catch(z){}return r0.apply(this,arguments);};})();</script>"
rep('</body>\n</html>', FIX + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
