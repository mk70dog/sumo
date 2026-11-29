# 取組の向き:押す方向からのずれ(度)を 30 番で測る。usage: python3 face230.py 本体.html
import sys, json
from playwright.sync_api import sync_playwright
f = sys.argv[1]
JS = r"""async()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train')doWeek();let AL=[];for(let d=0;d<10;d++){const x=advanceDay();if(Array.isArray(x))AL=AL.concat(x);}UI.bouts=AL;
 const BB=(UI.bouts||[]).filter(b=>b.ev&&b.ev.length&&G.R[b.w]&&G.R[b.l]&&G.R[b.w].d<=1&&!/投げ|はたき|叩き|引き|突き落とし|肩透かし|うっちゃり|とったり/.test(b.k)).slice(0,40);let mx=0,mxIn=0;window._n=BB.length;
 for(const bb of BB){UI.dhO=[bb];dhOpen('o',0);await new Promise(r=>setTimeout(r,100));dhRun('dhm',bb);
  const b=bb;const pk=dhPick(b);const pl=dhPlanEv(b,pk)||dhPlan(b.k,pk.winE,dhSeed(b),pk.E.n,pk.Wt.n);const aD=Math.atan2(pl.dir[1],pl.dir[0])*180/Math.PI;
  const sv=document.getElementById('dhm');const ang=g=>{const m=/rotate\(([-\d.]+)\)/.exec(g.querySelector('.rot').getAttribute('transform')||'');return m?+m[1]:0;};
  const pos=g=>{const m=/translate\(([-\d.]+),([-\d.]+)\)/.exec(g.getAttribute('transform')||'');return m?[+m[1]/135,+m[2]/135]:[0,0];};
  for(let t=0;t<75;t++){await new Promise(r=>setTimeout(r,80));const ge=sv.querySelector('.ge'),gw=sv.querySelector('.gw');if(!ge)break;
   [[ge,pk.winE?aD:aD+180],[gw,pk.winE?aD+180:aD]].forEach(([g,fa])=>{const d=t<3?0:Math.abs(((ang(g)-fa)%360+540)%360-180);mx=Math.max(mx,d);if(d>40){window._L=window._L||{};const kk=b.k+(b.ev||[]).map(e=>e.e).filter(x=>x).join('+');window._L[kk]=Math.max(window._L[kk]||0,Math.round(d));}if(Math.hypot(...pos(g))<1.1)mxIn=Math.max(mxIn,d);});}
  closeM();}
 const ov=document.createElement('div');return {n:window._n,L:window._L,maxDev:Math.round(mx),maxDevInRing:Math.round(mxIn)};}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400)
    print(json.dumps({'R': pg.evaluate(JS), 'errors': errs}))
