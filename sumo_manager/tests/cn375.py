# v372 スタッフタブの外部との契約・稽古タブのボタン・背景の絵(3 サイズ+iPad mini)
import sys, asyncio
from playwright.async_api import async_playwright
f = sys.argv[1]; out = sys.argv[2]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for nm, w, h in [('mini',1133,744),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg = await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto('file://'+f); await pg.wait_for_timeout(900)
            await pg.screenshot(path='%s/top_%s.png'%(out,nm))
            await pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.con={gym:0,clinic:0,diet:0};UI.view='home';render();}")
            await pg.wait_for_timeout(500); await pg.screenshot(path='%s/home_%s.png'%(out,nm))
            await pg.evaluate("()=>{go('staff');}")
            r = await pg.evaluate("()=>({cards:document.querySelectorAll('#conpn .cnc').length,btn:document.querySelectorAll('#conpn .cnp button').length})")
            await pg.evaluate("()=>{setCon('gym','top');setCon('bed','std');setCon('clinic','town');setCon('clinic','sp');}")
            r2 = await pg.evaluate("()=>({con:JSON.stringify(G.con),P:JSON.stringify(G.conP),on:document.querySelectorAll('#conpn .cnc.on').length,sel:[...document.querySelectorAll('#conpn .cnp button.on')].map(b=>b.textContent.slice(0,8)),over:document.documentElement.scrollWidth>innerWidth})")
            el = await pg.query_selector('#conpn'); await el.screenshot(path='%s/con_%s.png'%(out,nm))
            await pg.evaluate("()=>{setCon('gym','top');}")
            r3 = await pg.evaluate("()=>G.con.gym")
            await pg.evaluate("()=>{go('keiko');}")
            r4 = await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(x=>/外部との契約は/.test(x.textContent));return b?b.textContent:null}")
            print(nm, r, r2, 'やめる', r3, r4, errs[:3])
        await b.close()
asyncio.run(main())
