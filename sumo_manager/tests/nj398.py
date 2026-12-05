# v395 なじみ:札の行・会いに行くと深まる・決まりやすさ
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=9000;go('scout');}")
            a=await pg.evaluate("()=>[document.querySelectorAll('.njr').length,document.querySelectorAll('.nl.ncg>.nr.nc').length]")
            r=[]
            for i,who in enumerate(["visitors()[2].k","'oy'","visitors()[1].k"]):
                await pg.evaluate("()=>{const p=G.pros.filter(p=>!vqFar(p))[0];UI._p=p.cid;window._b0=offerBonus(p);go('scout');const s=document.getElementById('vis_'+p.cid);if(s)s.value=String(%s);doTrack(p.cid);}"%who)
                t=await pg.evaluate("()=>{const p=G.pros.find(x=>x.cid===UI._p);return [(document.querySelector('#mbox .vrnj')||{}).textContent,njOf(p),njLv(p),+(offerBonus(p)-window._b0).toFixed(3)]}")
                r.append(t)
                if nm=='mini' and i==0: await (await pg.query_selector('#mbox')).screenshot(path='%s/nj_modal.png'%out)
                await pg.evaluate("()=>{closeM();doWeek();}")
            await pg.evaluate("()=>go('scout')");await pg.wait_for_timeout(200)
            l=pg.get_by_text('あとで読む')
            if await l.count(): await l.first.click()
            c=await pg.evaluate("()=>{const p=G.pros.find(x=>x.cid===UI._p);const cs=[...document.querySelectorAll('.nl.ncg>.nr.nc,.nl>.nr.nc')];const c=cs.find(c=>(c.querySelector('.t b')||{}).textContent===p.n);return c?(c.querySelector('.njr')||{}).textContent:'nf'}")
            await pg.screenshot(path='%s/nj_%s.png'%(out,nm))
            print(nm,a,r,c,errs[:3])
        await b.close()
asyncio.run(main())
