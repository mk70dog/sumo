import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
SET=r"""()=>{localStorage.clear();localStorage.setItem('sumoFz','0');newGameReal('高田川');UI.title=false;UI.start=null;
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
 for(let d=0;d<5;d++)UI.bouts=advanceDay();render();go('basho');document.querySelectorAll('.cvov').forEach(e=>e.remove());}"""
OPEN=r"""()=>{const b=(UI.bouts||[]).find(b=>!b.fus&&G.R[b.w].d<=1&&G.R[b.l].d<=1&&b.ev&&b.ev.length)||UI.bouts.find(b=>!b.fus);UI.dhO=[b];window._b=b;dhOpen('o',0);return [G.R[b.w].n,G.R[b.l].n,b.k];}"""
OV=r"""([v,end])=>{const b=window._b;const W=G.R[b.w],L=G.R[b.l];const p=dhPick(b);const E=p.E,Wt=p.Wt;const B=G.B;const day=b.day;
 const rec=(r,dd)=>{const c=B.rec[r.id];let w=0,l=0;for(let i=0;i<dd;i++){const x=c.res[i];if(!x)continue;if(x.r==='○'||x.r==='□')w++;else if(x.r==='●'||x.r==='■')l++;}return w+'-'+l;};
 const dd=end?day:day-1;const eW=end&&b.w===E.id,wW=end&&b.w===Wt.id;const rk=r=>esc(r.rkS||'');
 const w=document.getElementById('dhmw');w.style.position='relative';let o=w.querySelector('.sbx');if(o)o.remove();o=document.createElement('div');o.className='sbx v'+v;
 const km=end?esc(b.k):'';
 if(v===1){o.innerHTML='<div class="s1"><div class="p'+(eW?' w':'')+'"><span class="sd">東</span><b>'+esc(E.n)+'</b><small>'+rk(E)+'</small><i>'+rec(E,dd)+'</i></div><div class="k">'+(km||'対')+'</div><div class="p'+(wW?' w':'')+'"><span class="sd">西</span><b>'+esc(Wt.n)+'</b><small>'+rk(Wt)+'</small><i>'+rec(Wt,dd)+'</i></div></div>';}
 if(v===2){o.innerHTML='<div class="s2"><i class="r">'+rec(Wt,dd)+'</i><b class="'+(wW?'w':'')+'">'+esc(Wt.n)+'</b><span class="k">'+(km||'')+'</span><b class="'+(eW?'w':'')+'">'+esc(E.n)+'</b><i class="r">'+rec(E,dd)+'</i><span class="lab">'+(G.R[b.w].d===0?'幕内':'十両')+'</span></div>';}
 if(v===3){o.innerHTML='<div class="s3"><span class="sd">東</span><b class="'+(eW?'w':'')+'">'+(eW?'○ ':end?'● ':'')+esc(E.n)+'</b><i>'+rec(E,dd)+'</i><span class="k">'+(km||'対')+'</span><i>'+rec(Wt,dd)+'</i><b class="'+(wW?'w':'')+'">'+esc(Wt.n)+(wW?' ○':end?' ●':'')+'</b><span class="sd">西</span></div>';}
 w.appendChild(o);
 if(!document.getElementById('sbcss'))document.head.insertAdjacentHTML('beforeend','<style id="sbcss">.sbx{position:absolute;z-index:7;pointer-events:none;font-family:"Hiragino Mincho ProN","Yu Mincho",serif}'+
 '.sbx.v1{left:4%;right:4%;top:2%}.s1{display:grid;grid-template-columns:1fr auto 1fr;gap:6px;align-items:stretch;background:linear-gradient(#2a1d14,#120c08);border-radius:8px;padding:6px;box-shadow:0 4px 12px rgba(0,0,0,.4)}.s1 .p{background:#f2f2f2;color:#111;border-radius:3px;padding:3px 6px;display:flex;align-items:center;gap:4px;white-space:nowrap;min-width:0}.s1 .p.w{background:#f39c12}.s1 .p b{font-size:17px;font-weight:900}.s1 .p small{font-size:10px;opacity:.7}.s1 .p i{font-style:normal;margin-left:auto;background:#ddd;padding:0 6px;border-radius:2px;font-weight:700;font-family:sans-serif}.s1 .p .sd{color:#c0392b;font-weight:800}.s1 .k{background:#fff;color:#111;border-radius:3px;padding:3px 8px;font-weight:800;display:flex;align-items:center;min-width:56px;justify-content:center;white-space:nowrap;font-size:13px}'+
 '.sbx.v2{right:2%;top:2%;height:76%;width:58px}.s2{height:100%;display:flex;flex-direction:column;gap:3px;background:linear-gradient(#2a1d14,#120c08);border-radius:6px;padding:5px;box-shadow:0 4px 12px rgba(0,0,0,.4)}.s2 b{flex:1;background:#f2f2f2;color:#111;writing-mode:vertical-rl;font-size:21px;font-weight:900;display:flex;align-items:center;justify-content:center;border-radius:2px}.s2 b.w{background:#f39c12}.s2 .k{background:#fff;color:#111;writing-mode:vertical-rl;font-size:12px;font-weight:700;min-height:70px;display:flex;align-items:center;justify-content:center;border-radius:2px}.s2 .r{font-style:normal;background:#ddd;color:#111;text-align:center;font-weight:700;font-family:sans-serif;font-size:12px;border-radius:2px}.s2 .lab{color:#fff;font-size:11px;text-align:center}'+
 '.sbx.v3{left:8%;right:8%;top:68%}.s3 i{font-size:12px}.s3{border-radius:8px;display:flex;align-items:center;gap:6px;white-space:nowrap;justify-content:center;background:rgba(10,8,6,.82);color:#fff;padding:7px 10px;border-top:2px solid #c9a24a}.s3 b{font-size:16px;font-weight:900;padding:2px 8px;border-radius:3px;background:rgba(255,255,255,.12)}.s3 b.w{background:#f39c12;color:#111}.s3 i{font-style:normal;font-family:sans-serif;font-weight:700;background:#ddd;color:#111;padding:0 6px;border-radius:2px}.s3 .k{min-width:70px;font-size:13px;text-align:center;color:#ecd07a;font-weight:800}.s3 .sd{color:#e74c3c;font-weight:800}</style>');}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for v in [1,2,3]:
        pg=b.new_page(viewport={'width':1180,'height':820},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);pg.evaluate(SET);print(pg.evaluate(OPEN))
        pg.evaluate("()=>{const h=document.querySelector('#mbox h2 .sub');if(h)h.style.visibility='hidden';}")
        pg.wait_for_timeout(4200);pg.evaluate(OV,[v,0]);pg.wait_for_timeout(150)
        pg.locator('#dhmw').screenshot(path=f'/home/claude/s241/db{v}_0.png')
        pg.wait_for_timeout(9000);pg.evaluate(OV,[v,1]);pg.wait_for_timeout(150)
        pg.locator('#dhmw').screenshot(path=f'/home/claude/s241/db{v}_1.png');pg.close()
    print(errs)
