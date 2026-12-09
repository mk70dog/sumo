import sys,json
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2]
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820})
  pg.goto('file://'+f);pg.wait_for_timeout(1000)
  pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}")
  bt=json.load(open('/tmp/te/b_突き出し.json'))
  pg.evaluate("(b)=>{UI.dhO=[b];fsOpen('o',0);}",bt);pg.wait_for_timeout(21000)
  # 名札・行司などを消す
  rows=[('oshi','tsu',2.3),('oshi','tsu',3.5),('oshi','hari',3.5),('oshi','hazu',4.0),('yotsu','',3.0),('yotsu','',4.5)]
  R=pg.evaluate("""(rows)=>{const ge=[...document.querySelectorAll('g[data-h]')].filter(g=>g.querySelector('.a1'));window._G=ge;const h=+ge[0].dataset.h;
    /* 姿を決める ph を探す(いまの作りでいちばん長く伸びるところ) */
    const res=[];rows.forEach(([st,mv,dh])=>{const d=dh*h/135;const P=[-d/2,0],Q=[d/2,0];let best=null;
      for(let ph=0;ph<12;ph+=.02){const fx={heat:0};window.DHARM=99;dhPose(ge[0],P,Q,st,ph,true,0,fx);if(mv&&fx.mv!==mv)continue;const a=ge[0].querySelector('.a1'),c=ge[0].querySelector('.a2');const L=Math.max(Math.hypot(+a.getAttribute('x2'),+a.getAttribute('y2')),Math.hypot(+c.getAttribute('x2'),+c.getAttribute('y2')));if(!best||L>best[1])best=[ph,L];}
      res.push([st,mv,dh,best?best[0]:0,best?+(best[1]/h).toFixed(2):0]);});return res;}""",rows)
  print(R)
  json.dump(R,open('/tmp/te/rows.json','w'))
  for i,(st,mv,dh,ph,L) in enumerate(R):
    for m in [99,1.6,1.3]:
      pg.evaluate("""([st,dh,ph,m])=>{const ge=window._G;const h=+ge[0].dataset.h;const d=dh*h/135;const P=[-d/2,0],Q=[d/2,0];window.DHARM=m;
        dhPose(ge[0],P,Q,st,ph,true,0,{heat:0});dhPose(ge[1],Q,P,st==='oshi'?'free':st,0,false,0,{heat:0});
        document.querySelectorAll('.bst').forEach(x=>x.innerHTML='');document.querySelectorAll('.hkm').forEach(x=>x.remove());}""",[st,dh,ph,m])
      pg.wait_for_timeout(80)
      bx=pg.evaluate("()=>{const r=window._G[0].getBoundingClientRect(),q=window._G[1].getBoundingClientRect();return [Math.min(r.left,q.left),Math.min(r.top,q.top),Math.max(r.right,q.right),Math.max(r.bottom,q.bottom)]}")
      cx=(bx[0]+bx[2])/2;cy=(bx[1]+bx[3])/2
      pg.screenshot(path='%s/st_%d_%s.png'%(out,i,m),clip={'x':cx-130,'y':cy-75,'width':260,'height':150})
