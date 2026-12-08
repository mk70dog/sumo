# v481 海外スカウト 1 週間の旅:出発(候補はまだ増えない・帯・名札)→ 週を進める → 報告(日記 5 日・会った子の札・候補に入る)→ つながり → 2 回目(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const ev=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);};ev();G.money+=1000;
              const co=G.staff.find(s=>s.role==='co');const n0=G.pros.length;
              fsUI('mn',String(co.sid));const real=Math.random;let k=0;Math.random=()=>{k++;return k<2?.99:real();};fsGo();Math.random=real;try{closeM()}catch(e){}
              const a=[!!G.fsT,G.pros.length-n0];go('home');for(let i=0;i<5;i++){try{closeM()}catch(e){}}a.push(!!document.querySelector('.hbs.fcover + .fsx'));
              a.push([...document.querySelectorAll('.nf.out')].map(e=>e.textContent).join('/'));
              UI.view='scout';render();a.push(!!document.querySelector('.fsx'));const again=(fsUI('eu','oy'),(document.getElementById('mbox')||{}).innerText||'').indexOf('出かけています')>=0;try{closeM()}catch(e){}a.push(again);
              ev();G.fsT.mk=20;doWeek();ev();a.push(!G.fsT,!!G.fsRep,G.fsRep&&G.fsRep.days.length,G.fsRep&&G.fsRep.kids.length,G.pros.filter(p=>/海外スカウト/.test(p.src)).length);
              go('home');for(let i=0;i<5;i++){try{closeM()}catch(e){}}const bt=document.querySelector('.fsx.on button');a.push(!!bt);if(bt)bt.click();
              const mb=document.getElementById('mbox');a.push(mb.querySelectorAll('.fsd>div').length,mb.querySelectorAll('.fsk').length,mb.querySelectorAll('.fsk .fst').length>0);return a;}""")
            if nm in('ipadL','phone'): await pg.screenshot(path='%s/fs481_%s.png'%(out,nm),full_page=False)
            r2=await pg.evaluate("""()=>{try{closeM()}catch(e){}const t=[];for(let i=0;i<6;i++){G.tmp.oyD=0;G.tmp.away=0;G.fsT=null;G.fsRep=null;G.money+=100;while(G.phase!=='train'){if(G.phase==='basho')advanceDay();else{while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}}G.tmp.oyD=0;G.tmp.away=0;fsUI('eu','oy');fsGo();try{closeM()}catch(e){}if(!G.fsT){t.push('skip:'+G.phase+':'+(frSlot()?frSlot().n:''));continue;}G.fsT.wn=-1;doWeek();while(G.ev.length)resolveEv(G.ev[0].id,0);t.push(G.fsRep.kids.length+'/'+(G.fsCon.eu||0)+'/'+G.fsRep.days[2][1].slice(0,8));}return t;}""")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,r2,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
