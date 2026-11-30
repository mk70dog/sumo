import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
src=open('s.py').read()
SET=src.split('SET=r"""')[1].split('"""')[0]
OPEN=src.split('OPEN=r"""')[1].split('"""')[0]
GB=r"""(v)=>{const NS='http://www.w3.org/2000/svg';const H={
 1:'<line x1="0" y1="9" x2="-9" y2="3" stroke="#3a2410" stroke-width="3"/><path d="M0,-12 C6,-12 7,-7 4,-4 C10,-2 11,8 0,10 C-11,8 -10,-2 -4,-4 C-7,-7 -6,-12 0,-12Z" fill="#2a1a10" stroke="#d4a838" stroke-width="2"/><circle cy="3" r="3.2" fill="none" stroke="#d4a838" stroke-width="1.2"/><path d="M-9,3 q-3,6 -1,11 M-9,3 q0,7 3,11" stroke="#7b3fa0" stroke-width="2.6" fill="none" stroke-linecap="round"/>',
 2:'<line x1="0" y1="10" x2="-9" y2="3" stroke="#3a2410" stroke-width="3"/><ellipse rx="10" ry="12" fill="#111" stroke="#e0b84a" stroke-width="2.4"/><circle r="5" fill="#b5361f"/><circle r="2.2" fill="#e0b84a"/><path d="M-9,3 q-4,6 -2,12" stroke="#c0392b" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M-8,4 q-1,6 2,11" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>',
 3:'<line x1="0" y1="9" x2="-9" y2="3" stroke="#c9a24a" stroke-width="3.2"/><path d="M0,-12 C6,-12 7,-7 4,-4 C10,-2 11,8 0,10 C-11,8 -10,-2 -4,-4 C-7,-7 -6,-12 0,-12Z" fill="#a8281c" stroke="#f0cf6a" stroke-width="2"/><path d="M-4,1 h8 M0,-3 v8" stroke="#f0cf6a" stroke-width="1.6"/><path d="M-9,3 q-5,8 -3,15 M-9,3 q-1,9 2,15 M-9,3 q2,8 6,13" stroke="#5b2a86" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="-9" cy="3" r="2.2" fill="#5b2a86"/>'}[v];
 const g=document.querySelector('#dhm .gb');[...g.children].forEach(c=>{if(!c.classList.contains('gfl'))c.remove();});const t=document.createElementNS(NS,'g');t.innerHTML=H;[...t.childNodes].reverse().forEach(c=>g.insertBefore(c,g.firstChild));
 if(v===3)g.setAttribute('transform','translate(17,-15) scale(1.15)');else if(v===2)g.setAttribute('transform','translate(17,-15) scale(1.1)');
 window._gbh=g.outerHTML.slice(0,400);const b=document.querySelector('#dhm .gyo').getBoundingClientRect();return [b.x,b.y,b.width,b.height];}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for v in [1,2,3]:
        pg=b.new_page(viewport={'width':1180,'height':1100},device_scale_factor=3);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);pg.evaluate(OPEN);pg.wait_for_timeout(5600)
        pg.evaluate("()=>{document.querySelectorAll('.dhw .gyo').forEach(g=>{g.style.animationPlayState='paused'});}")
        x,y,w,h=pg.evaluate(GB,v);pg.wait_for_timeout(100)
        pg.screenshot(path=f'/home/claude/s241/gb{v}_z.png',clip={'x':x-70,'y':y-70,'width':w+140,'height':h+140})
        print(pg.evaluate('window._gbh'));pg.locator('#dhm').screenshot(path=f'/home/claude/s241/gb{v}.png');pg.close()
    print(errs)
