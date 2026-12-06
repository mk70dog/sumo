import sys,asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744})
    await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(900)
    await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];go('home');}")
    r=await pg.evaluate("""async()=>{const out=[];const L=Object.values(G.R).filter(r=>r.h===ME()&&!r.ret);
      for(const r of L){gpYK(1,r.id);await new Promise(z=>setTimeout(z,50));const f=document.querySelector('#mbox figure.pim1');out.push([r.n,r.d<=1?'関取':'幕下以下',!!r.gp,!!(f&&f.querySelector('.gpt'))]);closeM();}
      return out;}""")
    for x in r: print(x)
    await b.close()
asyncio.run(main())
