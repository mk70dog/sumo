# v454 新弟子の小さな札:入門の見込み・↑↓・情報の札
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){};
          doWeek();while(G.ev.length)resolveEv(G.ev[0].id,0);UI.view='scout';render();
          const W=[...document.querySelectorAll('#app .opw')];const t=W.map(w=>w.innerText.replace(/\\s+/g,' '));
          return [G.pros.length,W.length,G.pros.filter(p=>p.opL!=null).length,t.slice(0,3)];}""")
        print(r,errs[:2])
        f=await pg.query_selector('#app .nr');await f.scroll_into_view_if_needed();await pg.evaluate("scrollBy(0,-110)");await pg.screenshot(path='/tmp/t447/v454.png')
        await b.close()
asyncio.run(main())
