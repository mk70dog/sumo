# v404 の最初の画面(左の帯)と、上の段の「アプリを更新」を写真で確かめる
import asyncio,sys
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/'+(sys.argv[1] if len(sys.argv)>1 else 'sumo_manager_v404.html')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();err=[]
    for nm,w,h in [('mini',1133,744),('phone',390,844)]:
      pg=await b.new_page(viewport={'width':w,'height':h});pg.on('pageerror',lambda e:err.append(str(e)))
      await pg.goto(F);await pg.wait_for_timeout(1500)
      await pg.screenshot(path='/tmp/mn_%s_top.png'%nm)
      await pg.evaluate("()=>topMode('one')");await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/mn_%s_one.png'%nm)
      await pg.evaluate("()=>topMode('two')");await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/mn_%s_two.png'%nm)
      print(nm,'two side?',await pg.evaluate("!!document.querySelector('.c3side')"))
      await pg.evaluate("()=>{topMode(null);newGameReal('木瀬');save();UI.title=false;UI.start=null;render();try{closeM()}catch(e){}}");await pg.wait_for_timeout(300)
      await pg.screenshot(path='/tmp/mn_%s_hdr.png'%nm,clip={'x':0,'y':0,'width':w,'height':200})
      print(nm,'hupd',await pg.evaluate("document.querySelectorAll('#hdr .hupd').length"),'sw',await pg.evaluate("document.documentElement.scrollWidth"))
      await pg.evaluate("()=>{UI.upd={v:999,file:'x.html'};render()}");await pg.wait_for_timeout(200)
      print(nm,'new',await pg.evaluate("document.querySelector('#hdr .hupd').textContent"))
      await pg.evaluate("()=>{UI.upd=null;quitTop()}");await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/mn_%s_cont.png'%nm)
      print(nm,'items',await pg.evaluate("[...document.querySelectorAll('.c3l>button,.c3sm button')].map(b=>b.textContent.slice(0,12))"))
      await pg.evaluate("()=>topMode('one')");await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/mn_%s_one2.png'%nm)
      print(nm,'one items',await pg.evaluate("[...document.querySelectorAll('.c3l>button')].map(b=>b.textContent.slice(0,12))"))
      await pg.close()
    print('errors',err);await b.close()
asyncio.run(main())
