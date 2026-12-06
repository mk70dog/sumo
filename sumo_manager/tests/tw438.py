# v438 「本人が大事にしていること」:会った回数 0/1/2 の表示(3 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();window._p=G.pros[0];}")
            for n in [0,1,2]:
                await pg.evaluate("n=>{const p=window._p;p.vlog=[{first:1}].concat(Array.from({length:n},()=>({who:'親方'})));go('scout');}",n)
                await pg.wait_for_timeout(250)
                l=pg.get_by_text('あとで読む')
                if await l.count(): await l.first.click()
                await pg.evaluate("()=>{const c=[...document.querySelectorAll('.nl.ncg>.nr.nc')][0];if(c)c.click();}");await pg.wait_for_timeout(300)
                t=await pg.evaluate("()=>{const b=[...document.querySelectorAll('.trbox')].find(x=>x.offsetParent&&x.textContent.includes('本人が大事'));if(!b)return 'none';b.id='twx';b.scrollIntoView();return b.textContent}")
                ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
                el=await pg.query_selector('#twx')
                if el: await el.screenshot(path='%s/tw_%s_%d.png'%(out,nm,n))
                print(nm,n,t,ov)
                await pg.evaluate("()=>{const b=document.getElementById('twx');if(b)b.id='';const x=document.querySelector('#nspop .npx');if(x)x.click();}")
            print(nm,'errs',errs[:3])
        await b.close()
asyncio.run(main())
