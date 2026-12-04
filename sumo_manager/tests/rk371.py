# v368 力士タブの弟子の札の顔の絵:3 サイズで札の数・顔のある札の数・エラー・横あふれ
import sys, asyncio
from playwright.async_api import async_playwright
f = sys.argv[1]; out = sys.argv[2]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for nm, w, h in [('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg = await b.new_page(viewport={'width':w,'height':h}); errs=[]
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto('file://'+f); await pg.wait_for_timeout(800)
            await pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='rikishi';render();document.querySelectorAll('details.kacc').forEach(d=>d.open=true);rkDeco();}")
            await pg.wait_for_timeout(500)
            r = await pg.evaluate("()=>({cards:document.querySelectorAll('.card[onclick^=\"showR(\"]').length,faces:document.querySelectorAll('.card .rkf').length,over:document.documentElement.scrollWidth>innerWidth})")
            # 新弟子から入った弟子(r.gp)の顔
            g = await pg.evaluate("()=>{const r=own()[0];if(!r)return null;r.gp='p001';UI.view='rikishi';render();document.querySelectorAll('details.kacc').forEach(d=>d.open=true);rkDeco();return document.querySelectorAll('.rkf.rkg').length;}")
            await pg.screenshot(path='%s/rk_%s.png'%(out,nm))
            print(nm, r, 'gp顔', g, 'errs', errs[:3])
        await b.close()
asyncio.run(main())
