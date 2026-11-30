import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
SET=r"""()=>{localStorage.clear();localStorage.setItem('sumoFz','0');newGameReal('高田川');UI.title=false;UI.start=null;
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
 for(let d=0;d<5;d++)UI.bouts=advanceDay();render();go('basho');document.querySelectorAll('.cvov').forEach(e=>e.remove());}"""
MOCK=r"""(tab)=>{const root=document.querySelector('#pv .pvb');const P=[...root.querySelectorAll(':scope .pn')];const T=t=>P.find(e=>{const h=e.querySelector('h2');return h&&h.textContent.indexOf(t)>=0;});
 const head=P[0];const res=T('日目の結果'),sug=T('場所中の過ごし方'),hs=T('取組板'),nx=T('日目の取組'),top=T('幕内上位'),st=T('部屋の星取表'),y0=T('幕内の優勝争い'),y1=T('十両の優勝争い');
 const n=nx.querySelectorAll('.nx').length;const B=G.B;
 const tabs=[['res','今日の結果',res.querySelectorAll('.r1').length+'番'],['nx','明日の取組',n+'番'],['hs','取組板・星取表',''],['st','部屋の星取表',own().length+'人'],['yu','優勝争い',''],['sug','過ごし方','']];
 head.insertAdjacentHTML('afterend','<div class="bt"><div class="btw">'+tabs.map(t=>'<b class="'+(t[0]===tab?'on':'')+'">'+t[1]+(t[2]?'<small>'+t[2]+'</small>':'')+'</b>').join('')+'</div></div>');
 const show={res:[res],nx:[nx,top],hs:[hs],st:[st],yu:[y0,y1],sug:[sug]}[tab];[res,sug,hs,nx,top,st,y0,y1].forEach(e=>{if(e)e.style.display=show.includes(e)?'':'none';});
 if(tab==='yu'){y0.parentElement.style.display='';}
 if(tab==='nx'){/* 1 行にまとめる見本 */const L=[...nx.querySelectorAll('.nx')];L.forEach((x,i)=>{const nm=x.querySelector('.nm');const o=x.querySelectorAll('.nm')[1]||x.querySelector('.clk2');const sm=[...x.querySelectorAll('.mute')].map(e=>e.textContent);
   const row='<div class="nxr'+(i<2?' op':'')+'"><span class="a">'+(nm?nm.textContent:'')+'<small>'+(sm[0]||'').split('・').slice(0,2).join('・')+'</small></span><span class="v">対</span><span class="o">'+(o?o.textContent:'')+'<small>'+(sm[1]||'').split('・').slice(0,3).join('・')+'</small></span><span class="tc">'+(i<2?'作戦 ▲':'作戦 ▼')+'</span></div>';
   if(i<2)x.insertAdjacentHTML('beforebegin',row);else x.outerHTML=row;});
  nx.querySelector('h2').insertAdjacentHTML('afterend','<div class="nxf"><b class="on">関取・注目 3</b><b>すべて '+n+'</b><span class="mute" style="font-size:12px">押すと作戦(立ち合い・組み手)を開きます</span></div>');}
 document.head.insertAdjacentHTML('beforeend','<style>.bt{position:sticky;top:0;z-index:6;padding:6px 0;background:inherit;backdrop-filter:blur(6px)}.btw{display:flex;gap:6px;overflow-x:auto}.bt b{flex:0 0 auto;padding:7px 14px;border-radius:18px;border:1px solid rgba(201,162,74,.5);font-size:14px;color:var(--sumi,#2b2118);background:var(--paper,#fff)}.bt b small{margin-left:5px;font-size:11px;opacity:.75}.bt b.on{background:#7a1f1f;color:#fff;border-color:#7a1f1f}.nxr{display:grid;grid-template-columns:1fr 26px 1fr 64px;align-items:center;gap:6px;padding:8px 6px;border-bottom:1px solid rgba(255,255,255,.08)}.nxr small{display:block;font-size:11px;opacity:.7}.nxr .a{font-weight:700}.nxr .v{text-align:center;opacity:.6}.nxr .tc{font-size:12px;color:#c9a24a;text-align:right}.nxr.op{background:rgba(201,162,74,.08)}.nxf{display:flex;gap:6px;align-items:center;margin:4px 0 6px;flex-wrap:wrap}.nxf b{color:var(--sumi,#2b2118);background:var(--paper,#fff);padding:3px 10px;border-radius:12px;border:1px solid rgba(201,162,74,.5);font-size:12px}.nxf b.on{background:#c9a24a;color:#111}</style>');
 root.scrollTop=0;}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,820)),('phone',(390,844))]:
        for tab in ['res','nx','yu']:
            pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);pg.evaluate(MOCK,tab);pg.wait_for_timeout(300)
            pg.screenshot(path=f'/home/claude/bt/bt240_{tab}_{name}.png');pg.close()
    print(errs)
