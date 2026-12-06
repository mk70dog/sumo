import sys,asyncio
from playwright.async_api import async_playwright
f=sys.argv[1];out=sys.argv[2]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nm,w,h in [('ipad',1133,744),('ipadP',820,1180),('phone',390,844)]:
      pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto('file://'+f);await pg.wait_for_timeout(900)
      await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];go('rikishi');}")
      await pg.wait_for_timeout(900)
      rk=await pg.evaluate("()=>[...document.querySelectorAll('details.kacc')].map(d=>d.querySelector('b').textContent+':'+(d.open?1:0)).join(' ')")
      await pg.evaluate("()=>{nextCycle();go('scout');}");await pg.wait_for_timeout(1200)
      l=pg.get_by_text('あとで読む')
      if await l.count(): await l.first.click()
      await pg.wait_for_timeout(1000)
      await pg.evaluate("()=>{try{for(let i=0;i<5;i++)closeM();}catch(e){}}");await pg.wait_for_timeout(300)
      a=await pg.evaluate("()=>[document.querySelectorAll('.nl.ncg>.nr.nc').length,document.querySelectorAll('.nl.ncg>.nr.nc.xs').length,document.documentElement.scrollWidth>innerWidth,(()=>{const c=document.querySelector('.nr.nc.xs');if(!c)return 0;const r=c.getBoundingClientRect();return Math.round(r.width)})()]")
      await pg.screenshot(path='%s/sc433_%s.png'%(out,nm),full_page=True)
      await pg.evaluate("()=>document.querySelector('.nl.ncg>.nr.nc').click()");await pg.wait_for_timeout(500)
      o=await pg.evaluate("()=>{const n=document.querySelector('.nl.ncg>.nr.nc').nextElementSibling;return n?getComputedStyle(n).display:'none?'}")
      print(nm,'力士タブ',rk,'| 新弟子',a,'開く',o,errs[:2])
      await pg.close()
    await b.close()
asyncio.run(main())
