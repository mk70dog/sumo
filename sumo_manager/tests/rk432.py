import sys,asyncio
from playwright.async_api import async_playwright
f=sys.argv[1];out=sys.argv[2]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nm,w,h in [('ipad',1133,744),('ipadP',820,1180),('phone',390,844)]:
      pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file://'+f);await pg.wait_for_timeout(900)
      await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];Object.values(G.R).filter(r=>r.h===ME()&&!r.ret).forEach(r=>{delete PIMG[r.n];r.n=shikona();r.gp=null;});go('rikishi');}")
      await pg.wait_for_timeout(800)
      for k in range(4):
        await pg.evaluate("()=>{const d=[...document.querySelectorAll('details.kacc')].find(d=>!d.open);if(d)d.querySelector('summary').click()}");await pg.wait_for_timeout(300)
      await pg.wait_for_timeout(900)
      a=await pg.evaluate("()=>[document.querySelectorAll('#app .rgw .card[onclick^=\"showR(\"]').length,document.querySelectorAll('.card.xa').length,document.documentElement.scrollWidth>innerWidth]")
      await pg.screenshot(path='%s/rk432_%s.png'%(out,nm),full_page=True)
      await pg.evaluate("()=>document.querySelector('.card.xa').click()");await pg.wait_for_timeout(400)
      m=await pg.evaluate("()=>!!document.querySelector('#mbox figure.pim1')")
      print(nm,a,'modal',m,errs[:2])
      await pg.close()
    await b.close()
asyncio.run(main())
