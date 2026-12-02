import sys,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
    r=pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
     const res={};const R=Object.values(G.R).filter(r=>!r.ret&&r.h>=0);res.vp=R.filter(r=>r.vp>=0).length;res.none=R.filter(r=>r.vp===-1).length;
     let dup=0;const m={};R.forEach(r=>{if(r.vp>=0){const k=r.h+':'+r.vp;if(m[k])dup++;m[k]=1;}});res.dup=dup;
     const st=[0,0,0,0,0,0];R.forEach(r=>{if(r.vp>=0){const s=VARI[r.vp].indexOf(genPic(r));st[s]++;}});res.st=st;
     let picDup=0;const by={};R.forEach(r=>{if(PIMG[r.n])return;const k=r.h+':'+genPic(r).slice(-60);if(by[k])picDup++;by[k]=1;});res.picDup=picDup;
     res.mn=R.filter(r=>r.fr&&r.vp>=0).map(r=>r.n+':'+r.vp);
     // 5 年すすめる
     for(let i=0;i<30;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='post')nextCycle();else if(G.phase==='train')doWeek();else{UI.bouts=advanceDay();}}
     render();const R2=Object.values(G.R).filter(r=>!r.ret&&r.h>=0);let d2=0;const m2={};R2.forEach(r=>{if(r.vp>=0){const k=r.h+':'+r.vp;if(m2[k])d2++;m2[k]=1;}});res.dup2=d2;res.newv=R2.filter(r=>r.vp==null).length;
     go('rikishi');return res;}""")
    print(json.dumps(r,ensure_ascii=False),errs)
    pg.wait_for_timeout(500);pg.screenshot(path='/tmp/vn/rk.png')
