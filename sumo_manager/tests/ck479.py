# v479 チェックしていた新弟子がよその部屋に入門 → 部屋タブにお知らせの札(マネージャー/記者)・わかったで消える・新弟子タブへ(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""(nm)=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;if(nm==='ipadP'||nm==='phone')G.staff=G.staff.filter(s=>s.role!=='sc');
              let i=0;for(;i<30&&!(G.ckN&&G.ckN.length);i++){(G.pros||[]).forEach(p=>{p.ck=1;p.int=Math.max(p.int,95);});while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho'){while(G.phase==='basho')advanceDay();}else nextCycle();}
              while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase!=='train'){}
              go('home');for(let k=0;k<5;k++){try{closeM()}catch(e){}}
              const c=document.querySelectorAll('.cknw .ckn');const hd=!!document.querySelector('.cknh');const x=G.ckN&&G.ckN[0];const R=x&&G.R[x.rid];
              return [i,c.length,(G.ckN||[]).length,x&&x.who.k,!!(c[0]&&c[0].querySelector('img')),c[0]&&c[0].querySelector('.q').textContent.slice(0,60),R&&G.heya[R.h].n===x.heya,!!document.querySelector('.hbs.fcover + .cknw'),hd];}""",nm)
            if nm in('ipadL','phone'):
                el=await pg.query_selector('.cknw')
                if el: await el.screenshot(path='%s/ck479_%s.png'%(out,nm))
            r2=await pg.evaluate("""()=>{const n0=G.ckN.length;document.querySelector('.cknw .ckn button').click();const a=[n0-G.ckN.length,document.querySelectorAll('.cknw .ckn').length];
              if(G.ckN.length){document.querySelectorAll('.cknw .ckn button')[1].click();a.push(UI.view);}return a;}""")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,r2,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
