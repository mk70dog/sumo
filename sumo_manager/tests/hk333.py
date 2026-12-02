import sys,json
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
    br=p.chromium.launch();errs=[]
    for k in ['肩透かし','引き落とし','突き落とし','とったり']:
        pg=br.new_page(viewport={'width':1180,'height':820},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();}")
        r=pg.evaluate("""(K)=>{const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<30000;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;const f=fight(a,o,{day:5,big:false,tA:null,tB:null,nar:true});if(f.k===K){UI.dhO=[{w:f.w.id,l:f.l.id,k:f.k,day:5,nar:f.nar,ev:f.ev,a:a.id,big:false}];fsOpen('o',0);return f.nar.join('/');}}return null}""",k)
        tags=set()
        for i in range(36):
            pg.wait_for_timeout(500);tags|=set(pg.evaluate("()=>[...document.querySelectorAll('.tg')].map(e=>e.textContent).filter(x=>x)"))
        sv=pg.evaluate("()=>{const e=document.querySelector('.hkm');if(!e)return null;const r=e.getBoundingClientRect();return [r.x,r.y]}")
        if sv: pg.screenshot(path='o_'+k+'.png',clip={'x':sv[0]-150,'y':sv[1]-130,'width':300,'height':260})
        print(k,bool(sv),sorted(tags),r and r[:60]);pg.close()
    print(errs)
