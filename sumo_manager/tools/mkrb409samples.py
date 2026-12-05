# 見本 rb409:力士タブの大部屋の絵(.rkban)を細く(低く)する 3 段階。今は clamp(150px,24vw,260px)=iPad mini で 260px
# usage: python3 tools/mkrb409samples.py → samples/rb409{0,a,b,c}_mini.png
import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/sumo_manager_v405.html'
V={'0':None,'a':'clamp(110px,17vw,190px)','b':'clamp(90px,12vw,140px)','c':'clamp(70px,8.5vw,100px)'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,h in V.items():
      pg=await b.new_page(viewport={'width':1133,'height':744})
      await pg.goto(F);await pg.wait_for_timeout(1200)
      await pg.evaluate("()=>{newGameReal('木瀬');UI.title=false;UI.start=null;UI.view='rikishi';render();try{closeM()}catch(e){}}")
      if h: await pg.evaluate("(h)=>document.head.insertAdjacentHTML('beforeend','<style>.rkban{height:'+h+' !important}</style>')",h)
      await pg.wait_for_timeout(300)
      await pg.evaluate("()=>{const e=document.querySelector('.rkban');e.closest('.pn').scrollIntoView();window.scrollBy(0,-90)}")
      await pg.wait_for_timeout(300)
      print(k,await pg.evaluate("document.querySelector('.rkban').getBoundingClientRect().height"))
      await pg.screenshot(path='samples/rb409%s_mini.png'%k);await pg.close()
    await b.close()
asyncio.run(main())
