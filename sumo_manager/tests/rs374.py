# v371 力士の札「能力・状態」:ひと目の札・小さいタブ 4 つ・切りかえ・ほかのタブ・3 サイズ+iPad mini
import sys, asyncio
from playwright.async_api import async_playwright
f = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for nm, w, h in [('mini',1133,744),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg = await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto('file://'+f); await pg.wait_for_timeout(800)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();UI.view='rikishi';render();UI.rtab=0;showR(own()[0].id);}")
            r = await pg.evaluate("()=>({sum:document.querySelectorAll('.rsum>div').length,tabs:document.querySelectorAll('.rsbar button').length,grp:[...document.querySelectorAll('.rsg')].map(g=>g.children.length),over:document.querySelector('#mdl .box').scrollWidth>document.querySelector('#mdl .box').clientWidth+2})")
            await pg.evaluate("()=>document.querySelector('.rsbar button[data-k=\"sod\"]').click()")
            r2 = await pg.evaluate("()=>[UI.rsT,document.querySelector('.rsg.on').dataset.k]")
            await pg.evaluate("()=>{const id=own()[0].id;rTab(1,id);}"); r3 = await pg.evaluate("()=>!!document.querySelector('.rsum')")
            await pg.evaluate("()=>{const id=own()[0].id;rTab(0,id);}"); r4 = await pg.evaluate("()=>[!!document.querySelector('.rsum'),document.querySelector('.rsg.on').dataset.k]")
            await pg.screenshot(path='/tmp/rs_%s.png'%nm)
            print(nm, r, r2, '経歴タブでは札なし', not r3, r4, errs[:2])
        await b.close()
asyncio.run(main())
