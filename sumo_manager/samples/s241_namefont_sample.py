import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];src=open('s.py').read()
SET=src.split('SET=r"""')[1].split('"""')[0];OPEN=src.split('OPEN=r"""')[1].split('"""')[0]
FN=r"""(v)=>{const S={1:{ff:'Dela,sans-serif',fs:13,fill:null,tc:'#fff',st:'#fff8ea',sw:1.5,cw:14,rx:9},2:{ff:'YSk,serif',fs:15,fill:'#efe2c2',tc:'#1d1a16',st:null,sw:2,cw:16,rx:2},3:{ff:'SMin,serif',fs:14,fill:null,tc:'#fff',st:'#ecd07a',sw:1.5,cw:15,rx:3}}[v];
 document.querySelectorAll('#dhm g.nm').forEach(g=>{const t=g.querySelector('text'),r=g.querySelector('rect');const n=[...t.textContent].length;const w=n*S.cw+16;const col=r.getAttribute('fill');
  t.setAttribute('font-family',S.ff);t.style.setProperty('font-family',S.ff,'important');t.setAttribute('font-size',S.fs);t.setAttribute('font-weight',v===1?'400':'700');t.style.setProperty('font-weight',v===1?'400':'700','important');t.setAttribute('fill',S.tc);t.setAttribute('y',v===2?5:4);
  r.setAttribute('x',-w/2);r.setAttribute('width',w);r.setAttribute('height',v===2?22:20);r.setAttribute('y',v===2?-12:-11);r.setAttribute('rx',S.rx);
  if(S.fill){r.dataset.c=r.dataset.c||col;r.setAttribute('fill',S.fill);r.setAttribute('stroke',r.dataset.c);r.setAttribute('stroke-width',S.sw);}else{r.setAttribute('stroke',S.st);r.setAttribute('stroke-width',S.sw);}});
 const b=[...document.querySelectorAll('#dhm .ge,#dhm .gw')].map(e=>e.getBoundingClientRect());const x0=Math.min(...b.map(r=>r.x)),y0=Math.min(...b.map(r=>r.y)),x1=Math.max(...b.map(r=>r.right)),y1=Math.max(...b.map(r=>r.bottom));return [x0,y0,x1-x0,y1-y0];}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for v in [1,2,3]:
        pg=b.new_page(viewport={'width':1180,'height':1100},device_scale_factor=3);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);pg.evaluate(OPEN);pg.wait_for_timeout(5600)
        x,y,w,h=pg.evaluate(FN,v);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(1500);x,y,w,h=pg.evaluate(FN,v)
        pg.screenshot(path=f'/home/claude/s241/fn{v}.png',clip={'x':x-60,'y':y-50,'width':w+120,'height':h+100});pg.close()
    print(errs)
