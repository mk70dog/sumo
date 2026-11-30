import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
src=open('s.py').read()
SET=src.split('SET=r"""')[1].split('"""')[0]
OPEN=src.split('OPEN=r"""')[1].split('"""')[0]
OV=r"""(v)=>{const sv=document.getElementById('dhm');const NS='http://www.w3.org/2000/svg';let g=sv.querySelector('#ofc');if(g)g.remove();
 const H=(Array.isArray(G.heya)?G.heya:Object.values(G.heya)).filter(h=>h&&h.n&&h.n!==me().n);const oy=i=>{const h=H[(i*7+3)%H.length];return h?h.n+'親方':'親方';};const oy2=i=>{const h=H[(i*11+5)%H.length];return h?h.n+'親方':'';};
 const J=[{x:0,y:182,r:0,t:'審判長',n:oy(0)},{x:-183,y:40,r:90,t:'審判',n:oy(1)},{x:183,y:-40,r:-90,t:'審判',n:oy(2)},{x:-42,y:-182,r:180,t:'審判・時計',n:oy(3)},{x:42,y:-182,r:180,t:'審判',n:oy(4)}];
 const Y=[{x:-183,y:-105,r:90,t:'呼出',n:'東の呼出'},{x:183,y:105,r:-90,t:'呼出',n:'西の呼出'}];
 const T=[{x:105,y:201,w:90,t:'放送席',n:'実況・解説 '+oy2(6)},{x:-120,y:-202,w:70,t:'向正面 解説',n:oy2(8)}];
 let h='<g id="ofc">';
 /* 溜まり:土俵のまわりの通路と座布団 */
 h+='<path d="M-190,-190H190V190H-190Z M-165,-165V165H165V-165Z" fill="#3b2a20" fill-rule="evenodd" opacity=".92"/>';
 const lab=(x,y,t,sub)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" font-size="12" fill="#fff8ea" stroke="#2a1a10" stroke-width="3" paint-order="stroke" font-weight="700">'+t+'</text>'+(sub?'<text x="'+x+'" y="'+(y+12)+'" text-anchor="middle" font-size="10" fill="#ecd07a" stroke="#2a1a10" stroke-width="2.6" paint-order="stroke">'+sub+'</text>':'');
 const person=(p,body,acc)=>'<g transform="translate('+p.x+','+p.y+') rotate('+p.r+') scale(1.5)"><rect x="-11" y="-11" width="22" height="22" rx="3" fill="#6a2f7a"/><rect x="-9" y="-11" width="18" height="8" rx="3" fill="'+(acc||'#6b6b6b')+'"/><ellipse cx="0" cy="1" rx="11" ry="6.5" fill="'+body+'"/><path d="M-3,-4 L0,0 L3,-4" fill="none" stroke="#eee" stroke-width="1.3"/><circle cy="2" r="4.8" fill="#2a2018"/></g>';
 if(v===1){J.forEach(p=>{h+='<circle cx="'+p.x+'" cy="'+p.y+'" r="13" fill="#111" stroke="#ecd07a" stroke-width="2"/>'+lab(p.x,p.y+(p.y>0?-14:p.y<-100?22:-14),p.t);});
  Y.forEach(p=>{h+='<circle cx="'+p.x+'" cy="'+p.y+'" r="12" fill="#2f4f7f" stroke="#fff" stroke-width="2"/>'+lab(p.x,p.y-13,p.t);});
  T.forEach(p=>{h+='<rect x="'+(p.x-p.w/2)+'" y="'+(p.y-9)+'" width="'+p.w+'" height="18" rx="3" fill="#c0392b"/>'+'<text x="'+p.x+'" y="'+(p.y+4)+'" text-anchor="middle" font-size="9" fill="#fff" font-weight="700">'+p.t+'</text>';});}
 if(v===2||v===3){J.forEach(p=>{h+=person(p,'#151515','#7a7a7a');});
  Y.forEach(p=>{h+=person(p,'#3d5a8a','#c8b07a');});
  T.forEach(p=>{h+='<g><rect x="'+(p.x-p.w/2)+'" y="'+(p.y-9)+'" width="'+p.w+'" height="18" rx="2" fill="#5a3a22" stroke="#2a1a10"/><rect x="'+(p.x-8)+'" y="'+(p.y-7)+'" width="16" height="9" fill="#9fc6e8" stroke="#222" stroke-width="1"/>'+[-1,1].map(s=>'<circle cx="'+(p.x+s*p.w/3)+'" cy="'+(p.y+3)+'" r="5" fill="#2a2018"/>').join('')+'</g>';});
  if(v===2){h+=lab(0,170,'審判長')+lab(-58,-163,'時計')+lab(110,192,'放送席')+lab(-120,-186,'向正面 解説');}
  if(v===3){J.forEach(p=>{const yy=p.y>100?166:p.y<-100?-160:p.y+(p.y>0?-16:20);const xx=p.x<-100?-150:p.x>100?150:p.x;h+=lab(xx,yy,p.t,p.n);});Y.forEach(p=>{h+=lab(p.x<0?-150:150,p.y+(p.y<0?-14:20),p.t);});T.forEach(p=>{h+=lab(p.x,p.y>0?p.y-14:p.y+20,p.t,p.n);});}}
 h+='</g>';const tmp=document.createElementNS(NS,'g');tmp.innerHTML=h;const node=tmp.firstChild;
 /* 力士・行司より下、土俵より上に置く */const ref=sv.querySelector('.tw');sv.insertBefore(node,sv.firstChild.nextSibling.nextSibling.nextSibling);
 return H.length;}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for v in [1,2,3]:
        pg=b.new_page(viewport={'width':1180,'height':1300},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);pg.evaluate(OPEN)
        pg.wait_for_timeout(4500);print(pg.evaluate(OV,v));pg.wait_for_timeout(200)
        pg.locator('#dhm').screenshot(path=f'/home/claude/s241/of{v}.png');pg.close()
    print(errs)
