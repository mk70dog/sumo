# v407 部屋タブの左右の藍色の帯を写真で確かめる(iPad mini 横・iPad 縦・スマホ)
import asyncio,sys
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/'+(sys.argv[1] if len(sys.argv)>1 else 'sumo_manager_v407.html')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();err=[]
    for nm,W,H in [('mini',1133,744),('ipadp',820,1180),('phone',390,844)]:
      pg=await b.new_page(viewport={'width':W,'height':H});pg.on('pageerror',lambda e:err.append(str(e)))
      await pg.goto(F);await pg.wait_for_timeout(1200)
      await pg.evaluate("()=>{newGameReal('木瀬');UI.title=false;UI.start=null;UI.view='home';G.ev=[];render();try{closeM()}catch(e){}}")
      await pg.wait_for_timeout(400)
      await pg.evaluate("()=>{const app=document.getElementById('app');[...app.children].forEach(c=>{if(!(c.id==='hdr'||c.id==='nav'||c.classList.contains('hbs')||c.querySelector('.hbs')))c.style.display='none';});window.dispatchEvent(new Event('resize'));}")
      await pg.wait_for_timeout(500)
      print(nm,await pg.evaluate("[getComputedStyle(document.querySelector('.hbs'),'::before').display,getComputedStyle(document.querySelector('.hbs .hbp')).backgroundColor,document.documentElement.scrollWidth]"))
      await pg.screenshot(path='/tmp/hb407_%s.png'%nm,full_page=True);await pg.close()
    print('errors',err);await b.close()
asyncio.run(main())
