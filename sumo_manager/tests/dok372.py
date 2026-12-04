# v369 独立して始めた直後の「場所を終えて」:新しい部屋の弟子だけが出るか(v368 の保存データを v369 で開いても)
import sys, asyncio
from playwright.async_api import async_playwright
old, new = sys.argv[1], sys.argv[2]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); ctx = await b.new_context(viewport={'width':1180,'height':820})
        pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://'+old); await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{localStorage.clear();newGameDok('大鳴戸',['藤天晴','藤壮大']);UI.title=0;UI.start=0;save();UI.view='home';render();}")
        a = await pg.evaluate("()=>[...document.querySelectorAll('.tb .nm')].map(e=>e.textContent)")
        print('v368', len(a), a[:6])
        await pg.goto('file://'+new); await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{try{goStart('cont')}catch(e){};UI.title=0;UI.view='home';render();}")
        c = await pg.evaluate("()=>({v:APPV,nm:[...document.querySelectorAll('.tb .nm')].map(e=>e.textContent),own:own().map(r=>r.n),sek:document.querySelector('.sm3')&&document.querySelector('.sm3').innerText.replace(/\\n/g,' ')})")
        print('v369', c, 'errs', errs[:3])
        await pg.screenshot(path='/tmp/dok369.png')
        await b.close()
asyncio.run(main())
