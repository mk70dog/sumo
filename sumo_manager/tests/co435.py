import sys,asyncio
from playwright.async_api import async_playwright
f=sys.argv[1];out=sys.argv[2]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for mode in ['real','fic']:
     for nm,w,h in [('ipad',1133,744),('ipadP',820,1180),('phone',390,844)]:
      pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file://'+f);await pg.wait_for_timeout(900)
      st="newGameReal('木瀬');" if mode=='real' else "newGame('岩友','岩友','std','四',0,45);"
      await pg.evaluate("()=>{localStorage.clear();"+st+"UI.title=0;UI.start=0;G.ev=[];go('staff');stTab('hire');}")
      await pg.wait_for_timeout(800)
      await pg.evaluate("()=>{document.querySelectorAll('#app details').forEach(d=>{const t=(d.querySelector('summary')||{}).textContent||'';if(/雇える人/.test(t)&&!d.open)d.querySelector('summary').click();})}");await pg.wait_for_timeout(1000)
      a=await pg.evaluate("()=>[[...document.querySelectorAll('#app .card[data-st]')].filter(c=>/部屋付き親方/.test(c.textContent)).length,document.querySelectorAll('.card.xco').length,[...document.querySelectorAll('.xco .xnm')].map(e=>e.textContent),[...document.querySelectorAll('.xco .xpic')].filter(e=>!e.classList.contains('no')).length,document.documentElement.scrollWidth>innerWidth]")
      await pg.evaluate("()=>{const c=document.querySelector('.card.xco');if(c){c.scrollIntoView({block:'start'});window.scrollBy(0,-90)}}")
      await pg.screenshot(path='%s/co435_%s_%s.png'%(out,mode,nm))
      print(mode,nm,a,errs[:2])
      await pg.close()
    await b.close()
asyncio.run(main())
