# v444 注目の選手を自分で選んでいないとき(自動の★)にも帯が出る
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(900)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];G.oshi=null;
              let g=0;while(G.phase!=='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
              for(let i=0;i<2;i++)advanceDay();try{closeM()}catch(e){};UI.view='basho';render();
              const e=document.querySelector('.osband');return [oshiL().map(r=>r.n),e?e.innerText.replace(/\\s+/g,' '):'none'];}""")
            el=await pg.query_selector('.osband')
            if el and nm=='mini': await el.screenshot(path='/tmp/t438/os444.png')
            print(nm,r,errs[:2])
        await b.close()
asyncio.run(main())
