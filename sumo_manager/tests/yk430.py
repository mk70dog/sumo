import sys,asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744})
    await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(900)
    await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];go('home');}")
    await pg.wait_for_timeout(400)
    id=await pg.evaluate("g=>{const r=Object.values(G.R).find(r=>r.h===ME()&&!r.ret&&r.gp);r.gp=g;return r.id}",sys.argv[3])
    for yk,nm in [(0,'m'),(1,'y')]:
      await pg.evaluate("([v,id])=>gpYK(v,id)",[yk,id]);await pg.wait_for_timeout(600)
      await (await pg.query_selector('#mbox figure.pim1')).screenshot(path=sys.argv[2]+nm+'.png')
    await b.close()
asyncio.run(main())
