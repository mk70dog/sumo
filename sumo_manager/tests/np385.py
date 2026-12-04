# v382 新弟子の札をポップアップで開く・会いに行っても開いたまま・閉じる
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=5000;go('scout');}")
            await pg.click('.nl.ncg>.nr.nc >> nth=0');await pg.wait_for_timeout(300)
            a=await pg.evaluate("()=>[document.getElementById('nspop').classList.contains('on'),document.querySelectorAll('#nspop select[id^=vis_] option').length,!!document.querySelector('#nspop .uwasa')]")
            await pg.screenshot(path='%s/pop_%s.png'%(out,nm))
            await pg.click('#nspop button:has-text("会いに行く")');await pg.wait_for_timeout(300)
            m=await pg.evaluate("()=>{const o=document.getElementById('mdl').classList.contains('on');closeM();return o;}");await pg.wait_for_timeout(200)
            b2=await pg.evaluate("()=>[document.getElementById('nspop').classList.contains('on'),!!document.querySelector('#nspop .uwasa'),G.pros.filter(p=>prSeen(p)).length]")
            await pg.screenshot(path='%s/pop2_%s.png'%(out,nm))
            await pg.click('#nspop .npx');await pg.wait_for_timeout(200)
            c=await pg.evaluate("()=>document.getElementById('nspop').classList.contains('on')")
            print(nm,a,m,b2,c,errs[:2])
        await b.close()
asyncio.run(main())
