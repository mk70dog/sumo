import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
s4=open('s4.py').read();s5=open('s5.py').read()
SET=open('s.py').read().split('SET=r"""')[1].split('"""')[0]
OPEN=open('s.py').read().split('OPEN=r"""')[1].split('"""')[0]
BOARD=s4.split('OV=r"""')[1].split('"""')[0]
FN=r"""(v)=>{const S={1:{ff:'Dela,sans-serif',fs:13,fill:null,tc:'#fff',st:'#fff8ea',sw:1.5,cw:14,rx:9},2:{ff:'YSk,serif',fs:15,fill:'#efe2c2',tc:'#1d1a16',st:null,sw:2,cw:16,rx:2},3:{ff:'SMin,serif',fs:14,fill:null,tc:'#fff',st:'#ecd07a',sw:1.5,cw:15,rx:3}}[v];
 document.querySelectorAll('#dhm g.nm').forEach(g=>{const t=g.querySelector('text'),r=g.querySelector('rect');const n=[...t.textContent].length;const w=n*S.cw+16;const col=r.getAttribute('fill');
  t.setAttribute('font-family',S.ff);t.style.setProperty('font-family',S.ff,'important');t.setAttribute('font-size',S.fs);t.setAttribute('font-weight',v===1?'400':'700');t.style.setProperty('font-weight',v===1?'400':'700','important');t.setAttribute('fill',S.tc);t.setAttribute('y',v===2?5:4);
  r.setAttribute('x',-w/2);r.setAttribute('width',w);r.setAttribute('height',v===2?22:20);r.setAttribute('y',v===2?-12:-11);r.setAttribute('rx',S.rx);
  if(S.fill){r.dataset.c=r.dataset.c||col;r.setAttribute('fill',S.fill);r.setAttribute('stroke',r.dataset.c);r.setAttribute('stroke-width',S.sw);}else{r.setAttribute('stroke',S.st);r.setAttribute('stroke-width',S.sw);}});
 const b=[...document.querySelectorAll('#dhm .ge,#dhm .gw')].map(e=>e.getBoundingClientRect());const x0=Math.min(...b.map(r=>r.x)),y0=Math.min(...b.map(r=>r.y)),x1=Math.max(...b.map(r=>r.right)),y1=Math.max(...b.map(r=>r.bottom));return [x0,y0,x1-x0,y1-y0];}"""
ARENA=r"""()=>{const sv=document.getElementById('dhm');const NS='http://www.w3.org/2000/svg';const XW=315;
 const YH=268;sv.setAttribute('viewBox','-'+XW+' -'+YH+' '+(XW*2)+' '+(YH*2));
 const bg=sv.querySelector('rect');bg.setAttribute('x',-XW);bg.setAttribute('width',XW*2);bg.setAttribute('y',-YH);bg.setAttribute('height',YH*2);
 /* 観客:少し大きく(頭 6・体 8.8)、両サイドまで */
 const old=sv.querySelector('.crowd');let sd=11;const r=()=>{sd=(sd*1103515245+12345)>>>0;return (sd>>>8)/16777216;};
 const C=['#2b2420','#3a2d22','#1d1d1d','#4a3a2a','#6b5a4a','#8a8a8a','#2b2420','#1d1d1d'],B=['#3a4a6a','#6a3a3a','#4a5a3a','#5a4a6a','#7a6a4a','#2d4d7a','#b5361f','#ddd','#c9a24a','#e9e2d0','#4a6a6a'];
 let h='';const Gs=16.5;for(let y=-YH+8;y<=YH-8;y+=Gs)for(let x=-XW+5;x<=XW-5;x+=Gs){const jx=x+(r()-.5)*3,jy=y+(r()-.5)*3;
  if(Math.abs(jx)<232&&Math.abs(jy)<222)continue;if(Math.abs(jx)>XW-9||Math.abs(jy)>YH-9)continue;if(Math.abs(jx)>236&&Math.abs(jx)<300&&jx*jy>0&&Math.abs(jy)>35&&Math.abs(jy)<175)continue;
  h+='<g class="fan" transform="translate('+jx.toFixed(1)+','+jy.toFixed(1)+')"><g style="animation-delay:-'+(r()*.6).toFixed(2)+'s"><circle r="8.8" fill="'+B[Math.floor(r()*B.length)]+'" cy="3"/><circle r="6" fill="'+C[Math.floor(r()*C.length)]+'" cy="-2"/></g></g>';}
 const g=document.createElementNS(NS,'g');g.setAttribute('class','crowd');g.innerHTML=h;old.replaceWith(g);
 /* 土俵だまり(両サイドを広く) */
 const t=document.createElementNS(NS,'g');t.setAttribute('id','ofc');
 const person=(x,y,rot,body,hak)=>'<g transform="translate('+x+','+y+') rotate('+rot+') scale(1.6)"><rect x="-11" y="-11" width="22" height="22" rx="3" fill="#6a2f7a"/><rect x="-9" y="-11" width="18" height="8" rx="3" fill="'+hak+'"/><ellipse cx="0" cy="1" rx="11" ry="6.5" fill="'+body+'"/><path d="M-3,-4 L0,0 L3,-4" fill="none" stroke="#eee" stroke-width="1.3"/><circle cy="2" r="4.8" fill="#2a2018"/></g>';
 let o='<path d="M-232,-222H232V222H-232Z M-165,-165V165H165V-165Z" fill="#3b2a20" fill-rule="evenodd"/>';
 o+=person(0,192,0,'#151515','#7a7a7a')+person(-198,35,90,'#151515','#7a7a7a')+person(198,-35,-90,'#151515','#7a7a7a')+person(-45,-192,180,'#151515','#7a7a7a')+person(45,-192,180,'#151515','#7a7a7a');
 o+=person(-198,-100,90,'#3d5a8a','#c8b07a')+person(198,100,-90,'#3d5a8a','#c8b07a');
 /* 放送席(正面)・解説(向正面) */
 const desk=(x,y,w,rot)=>'<g transform="rotate('+(rot||0)+','+x+','+y+')"><rect x="'+(x-w/2)+'" y="'+(y-10)+'" width="'+w+'" height="20" rx="2" fill="#5a3a22" stroke="#2a1a10"/><rect x="'+(x-9)+'" y="'+(y-8)+'" width="18" height="10" fill="#9fc6e8" stroke="#222"/>'+[-1,1].map(s=>'<ellipse cx="'+(x+s*w/4)+'" cy="'+(y+19)+'" rx="11" ry="7" fill="#2f3b4f"/><circle cx="'+(x+s*w/4)+'" cy="'+(y+17)+'" r="6" fill="#2a2018"/>').join('')+'</g>';
 o+=desk(258,105,110,-90)+desk(-258,-105,80,90);
 const L=(x,y,txt,vert)=>{const n=txt.length,fs=19,pad=6;const w=vert?fs+pad*2:n*fs+pad*2+(n-1)*3,h=vert?n*fs+pad*2+(n-1)*2:fs+pad*2;return '<g><rect x="'+(x-w/2)+'" y="'+(y-h/2)+'" width="'+w+'" height="'+h+'" rx="2" fill="#efe2c2" stroke="#7a1f1f" stroke-width="2.2"/><rect x="'+(x-w/2+3)+'" y="'+(y-h/2+3)+'" width="'+(w-6)+'" height="'+(h-6)+'" fill="none" stroke="#7a1f1f" stroke-width=".8"/><text x="'+x+'" y="'+(vert?y-h/2+pad:y)+'" text-anchor="middle" dominant-baseline="'+(vert?'text-before-edge':'central')+'" font-family="Dela,sans-serif" style="font-family:Dela,sans-serif!important;font-weight:400!important" font-size="'+(fs+3)+'" fill="#1d1a16" letter-spacing="'+(vert?2:3)+'"'+(vert?' writing-mode="vertical-rl" style="writing-mode:vertical-rl;glyph-orientation-vertical:0"':'')+'>'+txt+'</text></g>';};o+=L(-212,0,'東')+L(212,0,'西');t.innerHTML=o;sv.insertBefore(t,g.nextSibling);
 /* 文字を消す(正面・向正面・東・西も) */
 sv.querySelectorAll(':scope > text').forEach(e=>{if(/^(正面|向正面|東|西)$/.test(e.textContent))e.remove();});
 const w=document.querySelector('#mbox .dhbox>div:first-child');if(w)w.style.width='min(720px,100%)';}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,1400)),('phone',(390,1100))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);pg.evaluate(OPEN)
        pg.evaluate("()=>{const h=document.querySelector('#mbox h2 .sub');if(h)h.style.visibility='hidden';}")
        pg.evaluate(ARENA);pg.wait_for_timeout(4300);pg.evaluate(BOARD,0);pg.evaluate("()=>document.head.insertAdjacentHTML('beforeend','<style>#sbd .lab .dv,#sbd .lab .ew,#sbd .rec,.hsb .lab .dv,.hsb .lab .ew,.hsb .rec{font-family:Dela,sans-serif!important;font-weight:400!important}#sbd .rec{font-size:14px!important}#sbd .lab .dv{font-size:28px!important}#sbd .lab .ew{font-size:22px!important;padding:4px 8px!important}</style>')");pg.evaluate(FN,1);pg.wait_for_timeout(1200);pg.evaluate(FN,1)
        pg.locator('#mbox').screenshot(path=f'/home/claude/s241/bd_{name}.png');pg.close()
    print(errs)
