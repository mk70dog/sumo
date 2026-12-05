# 見本 on416:ほかのタブの「選んでいるボタン」(赤・金)を藍色にしたらどうなるか(ダルマさん 12-05「他のタブも確認する」)
# 今の色:稽古の小ボタン .kseg(赤 #9a2b1d)・新弟子の並べ替え/しぼり込み .srt(金)・.sxbar・.ckbar(赤)・スタッフ/経営/記録の小タブ .krt(金)
# usage: python3 tools/mkon416samples.py → samples/on416_{keiko,scout,staff}_{0,z}.png(0=今、z=藍色)
import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/sumo_manager_v409.html'
Z=('html body #app .kseg button.on,html body #app .sxbar button.on,html body #app .ckbar button.on{background:rgb(18,32,58)!important;color:#fff!important;border-color:#c9a24a!important}'
   'html body #app .srt button.on,html body #app .krt button.on{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#c9a24a!important}')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for v,sel in [('keiko','.kseg'),('scout','.sxbar'),('staff','.krt')]:
      for k in '0z':
        pg=await b.new_page(viewport={'width':1133,'height':744})
        await pg.goto(F);await pg.wait_for_timeout(1200)
        await pg.evaluate("(v)=>{newGameReal('木瀬');G.phase='train';G.wk=3;UI.title=false;UI.start=null;G.ev=[];UI.view=v;render();try{closeM()}catch(e){}}",v)
        if k=='z': await pg.evaluate("(c)=>document.head.insertAdjacentHTML('beforeend','<style>'+c+'</style>')",Z)
        await pg.wait_for_timeout(300)
        await pg.evaluate("(s)=>{const e=document.querySelector('#app '+s);if(e){e.scrollIntoView();window.scrollBy(0,-160);}}",sel)
        await pg.wait_for_timeout(200)
        await pg.screenshot(path='samples/on416_%s_%s.png'%(v,k));await pg.close()
    await b.close()
asyncio.run(main())
