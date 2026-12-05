# 見本 hb410:部屋タブの絵の左右の欄(.hbp)を、最初の画面の左の帯と同じ藍色に(ダルマさん 12-05「トップ画面の左側の青の感じを部屋タブの両サイドも同じように」)
# usage: python3 tools/mkhb410samples.py → samples/hb410{0,a,b,c}_mini.png
import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/sumo_manager_v406.html'
IND='18,32,58'
V={'0':'',
 # a 欄を藍色の板に(ぼかしは残す)
 'a':'html body #app .hbs .hbslot .hbp{background:rgba(%s,.9)!important;border-color:rgba(200,211,234,.25)!important}'%IND,
 # b 欄の板はなくして、絵の左右のはしから藍色がだんだん消える帯(最初の画面と同じ)
 'b':'.hbs:before,.hbs:after{content:"";position:absolute;top:0;bottom:0;width:32%%;z-index:1;pointer-events:none}.hbs:before{left:0;background:linear-gradient(90deg,rgba(%s,.96) 0%%,rgba(%s,.9) 70%%,rgba(%s,0))}.hbs:after{right:0;background:linear-gradient(270deg,rgba(%s,.96) 0%%,rgba(%s,.9) 70%%,rgba(%s,0))}html body #app .hbs .hbslot .hbp{background:transparent!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important;border-color:transparent!important;box-shadow:none!important;z-index:2}'%((IND,)*6),
 # c b の帯+欄にうすい藍の板(字が読みやすい)
 'c':'.hbs:before,.hbs:after{content:"";position:absolute;top:0;bottom:0;width:32%%;z-index:1;pointer-events:none}.hbs:before{left:0;background:linear-gradient(90deg,rgba(%s,.92) 0%%,rgba(%s,.8) 70%%,rgba(%s,0))}.hbs:after{right:0;background:linear-gradient(270deg,rgba(%s,.92) 0%%,rgba(%s,.8) 70%%,rgba(%s,0))}html body #app .hbs .hbslot .hbp{background:rgba(%s,.55)!important;border-color:rgba(200,211,234,.2)!important;z-index:2}'%((IND,)*7),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,css in V.items():
      pg=await b.new_page(viewport={'width':1133,'height':744})
      await pg.goto(F);await pg.wait_for_timeout(1200)
      await pg.evaluate("()=>{newGameReal('木瀬');UI.title=false;UI.start=null;UI.view='home';G.ev=[];render();try{closeM()}catch(e){}}")
      if css: await pg.evaluate("(c)=>document.head.insertAdjacentHTML('beforeend','<style>'+c+'</style>')",css)
      await pg.wait_for_timeout(400)
      await pg.evaluate("()=>{const app=document.getElementById('app');[...app.children].forEach(c=>{if(!(c.id==='hdr'||c.id==='nav'||c.classList.contains('hbs')||c.querySelector('.hbs')))c.style.display='none';});document.querySelectorAll('.hbs .hbtalk,.hbs .hbbouts').forEach(e=>e.style.display='none');window.dispatchEvent(new Event('resize'));}")
      await pg.wait_for_timeout(500)
      r=await pg.evaluate("()=>{const e=document.querySelector('.hbs').getBoundingClientRect();return [e.left,e.top+scrollY,e.width,e.height]}")
      await pg.screenshot(path='samples/hb410%s_mini.png'%k,full_page=True,clip={'x':0,'y':0,'width':1133,'height':max(744,r[1]+r[3]+12)});await pg.close()
    await b.close()
asyncio.run(main())
