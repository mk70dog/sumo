# v228 -> v229:取組の動きで、土俵際で横を向く(ダルマさん「土俵際で横を向くのは変」)。
#   原因:体の中心が俵の線(半径 1.02)を越えると最大 90 度回していた。勝った側にもかかっていた。
#   直し:回すのは負けた側だけ、体がはっきり俵の外に出てから(半径 1.12〜1.32)、回すのは最大 25 度(落ちる向きに少し傾く程度)。影は今まで通り。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=228;\nconst SAVE='sumoManager228',SAVE227", "const APPV=229;\nconst SAVE='sumoManager229',SAVE228='sumoManager228',SAVE227")
rep('[SAVE227,SAVE226', '[SAVE228,SAVE227,SAVE226')
rep('<title>Grand Sumo Manager v228', '<title>Grand Sumo Manager v229')
rep("const dsp=drop*90*(fx.sd||1);", "const dsp=fx.sd?Math.max(0,Math.min(1,(rr0-1.12)/.2))*25*fx.sd:0;")
# 立ち合いを激しく(ダルマさん「立ち合いをもっと激しく」)
#   1) にらみ合い(手をついて止まる)→ 一気に加速してぶつかる(終わりが遅くならない)。ぶつかった直後に少し跳ね返る。
#   2) ぶつかった瞬間:画面を大きく揺らす、白い衝撃の輪と線、両者に「ぶちかまし!」。
rep("if(pt<.1)sp=.8;", "if(pt<.055)sp=.45;else if(pt<.1)sp=1.35;")
rep("sv._landed=0;", "sv._landed=0;sv._tc=0;")
rep("const ppt=pt;pt=Math.min(1,pt+dt/dur*sp);", "const ppt=pt;pt=Math.min(1,pt+dt/dur*sp);if(ppt<.1&&pt>=.1&&!sv._tc){sv._tc=1;try{tcCrash(sv,wr,pl);}catch(z){}fxE.tag=fxW.tag='ぶちかまし!';tagT.E=tagT.W=ts;}")
TC = r"""<script>/* v229:立ち合いのぶちかまし(加速・跳ね返り・衝撃) */
(function(){const a0=dhAt;dhAt=function(pl,t){const r=a0(pl,t);try{const P=pl.P;if(!P||P.length<2||P[0][4]!=='tachi'||t<=0)return r;const t1=P[1][0];const d0=P[0][3],d1=P[1][3];
 let want=null;if(t<t1){const u=t/t1;const sm=u*u*(3-2*u);const dOld=d0+(d1-d0)*sm;const dNew=d0+(d1-d0)*(u<.45?0:Math.pow((u-.45)/.55,2.2));want=dNew-dOld;}
 else if(t<t1+.05){want=.04*Math.sin(Math.PI*(t-t1)/.05);}
 if(want){const dx=r.W[0]-r.E[0],dy=r.W[1]-r.E[1],L=Math.hypot(dx,dy)||1;const ux=dx/L,uy=dy/L;r.E=[r.E[0]-ux*want,r.E[1]-uy*want];r.W=[r.W[0]+ux*want,r.W[1]+uy*want];}}catch(e){}return r;};})();
function tcCrash(sv,wr,pl){wr.classList.remove('shake','tcr');void wr.offsetWidth;wr.classList.add('tcr');setTimeout(()=>wr.classList.remove('tcr'),460);
 const ge=sv.querySelector('.ge');if(!ge)return;const c=dhAt(pl,pl.P[1][0]);const x=(c.E[0]+c.W[0])/2*135,y=(c.E[1]+c.W[1])/2*135;
 const L=[];for(let k=0;k<10;k++){const a=k/10*Math.PI*2+.3;L.push('<line x1="'+(Math.cos(a)*14).toFixed(1)+'" y1="'+(Math.sin(a)*14).toFixed(1)+'" x2="'+(Math.cos(a)*(k%2?30:40)).toFixed(1)+'" y2="'+(Math.sin(a)*(k%2?30:40)).toFixed(1)+'"/>');}
 ge.parentNode.insertAdjacentHTML('beforeend','<g class="tcf" transform="translate('+x.toFixed(1)+','+y.toFixed(1)+')"><g class="tcg"><circle r="16" fill="none" stroke="#fff" stroke-width="4"/><g stroke="#fff" stroke-width="3" stroke-linecap="round">'+L.join('')+'</g></g></g>');
 const f=ge.parentNode.querySelector('.tcf:last-of-type');setTimeout(()=>{try{f.remove();}catch(e){}},520);}
</script><style>.dhw.tcr .dhy{animation:tcs .42s}@keyframes tcs{0%{transform:none}10%{transform:translate(-9px,4px) scale(1.03)}25%{transform:translate(8px,-5px) scale(1.02)}40%{transform:translate(-6px,3px)}60%{transform:translate(4px,-2px)}80%{transform:translate(-2px,1px)}100%{transform:none}}
.tcg{animation:tcb .5s ease-out forwards;transform-box:fill-box;transform-origin:center}@keyframes tcb{0%{transform:scale(.3);opacity:1}60%{opacity:.9}100%{transform:scale(1.8);opacity:0}}</style>"""
rep('</body>\n</html>', TC + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
