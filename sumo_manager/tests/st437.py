import sys,asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744})
    await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(900)
    await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];go('staff');}")
    for t in ['zu','oya','co','mg','hire','yo','con']:
      await pg.evaluate("t=>stTab(t)",t);await pg.wait_for_timeout(500)
      r=await pg.evaluate("()=>[...document.querySelectorAll('#app details')].map(d=>((d.querySelector('summary')||{}).textContent||'').trim().slice(0,14)+'['+d.className+']:'+(d.open?1:0))")
      print(t,r)
    await b.close()
asyncio.run(main())
