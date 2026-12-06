import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]; tag=sys.argv[3]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=9000;window.rivals=()=>[{q:0,h:1}];go('scout');}")
            await pg.wait_for_timeout(300)
            l=pg.get_by_text('あとで読む')
            if await l.count(): await l.first.click()
            n=await pg.evaluate("()=>{const L=[...document.querySelectorAll('.nl.ncg>.nr.nc')];L.forEach(c=>{if(!c.querySelector('.trk')){const t=c.querySelector('.t b');if(t)t.insertAdjacentHTML('afterend','<span class=\"trk\">取り合い</span>');}});const bad=L.filter(c=>{const k=c.querySelector('.trk'),t=c.querySelector('.t b');return (k&&k.getBoundingClientRect().height>30)||(t&&t.getBoundingClientRect().height>40);}).length;const e=L[0];if(e)e.scrollIntoView();return [L.length,bad];}")
            await pg.wait_for_timeout(200)
            await pg.screenshot(path='%s/trk_%s_%s.png'%(out,tag,nm))
            print(nm,n,errs[:2])
        await b.close()
asyncio.run(main())
