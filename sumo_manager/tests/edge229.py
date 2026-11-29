# 土俵際で向きがどれだけずれるか(相手のほうを向く角度とのずれ、度)。usage: python3 edge229.py 本体.html
import sys, json
from playwright.sync_api import sync_playwright
f = sys.argv[1]
JS = r"""async()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 const o=G.order.map(i=>G.R[i]).filter(r=>r.d<=1);const K=['押し出し','寄り切り','突き出し','寄り倒し','押し倒し','上手投げ','はたき込み','突き落とし','うっちゃり','送り出し'];
 const res={edgeMax:0,edgeWin:0,outMax:0,n:0};
 for(let j=0;j<20;j++){const A=o[j*2],B=o[j*2+1];UI.dhO=[{a:A.id,b:B.id,w:A.id,l:B.id,k:K[j%K.length],ev:[]}];dhOpen('o',0);
  const sv=document.getElementById('dhm');const ang=g=>{const m=/rotate\(([-\d.]+)\)/.exec(g.querySelector('.rot').getAttribute('transform')||'');return m?+m[1]:0;};
  const pos=g=>{const m=/translate\(([-\d.]+),([-\d.]+)\)/.exec(g.getAttribute('transform')||'');return m?[+m[1]/135,+m[2]/135]:[0,0];};
  for(let t=0;t<70;t++){await new Promise(r=>setTimeout(r,80));const ge=sv.querySelector('.ge'),gw=sv.querySelector('.gw');if(!ge)break;
   [[ge,gw],[gw,ge]].forEach(([g,h])=>{const p=pos(g),q=pos(h);const face=Math.atan2(q[1]-p[1],q[0]-p[0])*180/Math.PI;let d=Math.abs(((ang(g)-face)%360+540)%360-180);const rr=Math.hypot(p[0],p[1]);
    const win=(g===ge)===(dhPick(UI.dhO[0]).winE);if(rr>.95&&rr<1.15){res.edgeMax=Math.max(res.edgeMax,d);if(win)res.edgeWin=Math.max(res.edgeWin,d);}if(rr>=1.15)res.outMax=Math.max(res.outMax,d);});}
  closeM();res.n++;}
 return res;}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 390, 'height': 844}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400)
    print(json.dumps({'R': pg.evaluate(JS), 'errors': errs}))
