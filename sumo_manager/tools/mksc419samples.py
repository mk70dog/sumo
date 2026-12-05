# 見本 sc419:新弟子タブの「新」の判子のほかの赤を蒼(藍)に(ダルマさん 12-06「新 以外の赤を蒼にする サンプル」)
# 赤:選んでいる並べ方・しぼるボタン(.sxbar/.ckbar button.on #7a1f1f)、新しい候補の左の線(.nwc2 #b3261e)、「前回見てから 新しい候補」の枠(.nwbar2)、取り合いの赤い枠(.nr.nc.hot2 #c0392b)と説明の「赤い枠」
# a=全部蒼(取り合いの枠も蒼、説明は「青い枠」) / b=取り合いの枠だけ赤のまま
# usage: python3 tools/mksc419samples.py → samples/sc419{0,a,b}_mini.png
import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/sumo_manager_v412.html'
BASE=('html body #app .sxbar button.on,html body #app .ckbar button.on{background:rgb(18,32,58)!important;color:#fff!important;border-color:#c9a24a!important}'
 'html body #app .nr.nwc2{border-left-color:#3f6fb8!important}'
 'html body #app .nwbar2{border-color:#3f6fb8!important;background:rgba(18,32,58,.7)!important}html body #app .nwbar2 b{color:#9cc3f0!important}')
V={'0':'','a':BASE+'html body #app .nl .nr.nc.hot2{border-color:#3f6fb8!important;box-shadow:0 0 0 1px #3f6fb855!important}','b':BASE}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,css in V.items():
      pg=await b.new_page(viewport={'width':1133,'height':744})
      await pg.goto(F);await pg.wait_for_timeout(1500)
      await pg.evaluate("()=>{newGameReal('木瀬');UI.title=false;UI.start=null;G.ev=[];UI.view='scout';UI.nwP=new Set(G.pros.slice(0,4).map(p=>p.cid));render();try{closeM()}catch(e){}}")
      if css: await pg.evaluate("(c)=>document.head.insertAdjacentHTML('beforeend','<style>'+c+'</style>')",css)
      if k=='a': await pg.evaluate("()=>{document.querySelectorAll('.sxh2').forEach(e=>e.textContent=e.textContent.replace('赤い枠','青い枠'))}")
      # 取り合いの札も見えるように 1 枚 hot2 に
      await pg.evaluate("()=>{const c=[...document.querySelectorAll('.nl .nr.nc')];const h=c.find(x=>x.classList.contains('hot2'))||c[c.length>4?4:c.length-1];if(h)h.classList.add('hot2');const bar=document.querySelector('.sxbar')||document.querySelector('.nwbar2');if(bar){bar.scrollIntoView();window.scrollBy(0,-150);}}")
      await pg.wait_for_timeout(300)
      await pg.screenshot(path='samples/sc419%s_mini.png'%k);await pg.close()
    await b.close()
asyncio.run(main())
