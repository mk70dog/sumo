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
      st="newGameReal('木瀬');" if mode=='real' else "newGame('岩友','岩友','std','四',0,45);const m=G.market.find(x=>x.role==='co');if(m){m.coSt={t:'ok',b:G.bnum};doHire(m.sid);}"
      await pg.evaluate("()=>{localStorage.clear();"+st+"UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){};go('staff');stTab('co');}")
      await pg.wait_for_timeout(1200)
      a=await pg.evaluate("()=>[(G.staff||[]).filter(s=>s.role==='co').length,document.querySelectorAll('.stp.xcp').length,[...document.querySelectorAll('.xcp .xnm')].map(e=>e.textContent),document.documentElement.scrollWidth>innerWidth,!!document.querySelector('.xcp [onclick^=\"askFire(\"]'),!!document.querySelector('.xcp select')]")
      await pg.screenshot(path='%s/co436_%s_%s.png'%(out,mode,nm),full_page=True)
      print(mode,nm,a,errs[:2])
      await pg.close()
    await b.close()
asyncio.run(main())
