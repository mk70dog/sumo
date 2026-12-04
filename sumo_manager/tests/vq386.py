# v381 会いに行く:素質「?」とうわさ・回数の決まり・名札掛け・手薄の帯
import sys, asyncio
from playwright.async_api import async_playwright
f = sys.argv[1]; out = sys.argv[2]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for nm, w, h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg = await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto('file://'+f); await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=5000;go('scout');}")
            r1 = await pg.evaluate("()=>[G.pros.length,[...document.querySelectorAll('.nr.nc .gr')].map(e=>e.textContent).join(''),document.querySelectorAll('.uwasa').length]")
            await pg.screenshot(path='%s/vq_scout_%s.png'%(out,nm))
            # 親方で 3 人に会いに行く(2 回目まで OK、3 回目は断られる)
            r2 = await pg.evaluate("()=>{const P=G.pros.filter(p=>!vqFar(p)).slice(0,3);return P.map(p=>trackPros(p.cid,'oy').slice(0,30));}")
            r3 = await pg.evaluate("()=>[G.pros.filter(p=>prSeen(p)).length,vqLeft('oy'),G.tmp.away]")
            await pg.evaluate("()=>{render();}")
            r4 = await pg.evaluate("()=>[[...document.querySelectorAll('.nr.nc .gr')].map(e=>e.textContent).join(''),[...document.querySelectorAll('select[id^=vis_] option')].slice(0,3).map(o=>o.textContent)]")
            await pg.evaluate("()=>go('home')"); await pg.wait_for_timeout(300)
            r5 = await pg.evaluate("()=>[document.querySelectorAll('.nfb .nf').length,document.querySelectorAll('.nfb .nf.out').length,(document.querySelector('.nfw')||{}).textContent]")
            await pg.screenshot(path='%s/vq_home_%s.png'%(out,nm))
            await pg.evaluate("()=>{UI.kTab='week';go('keiko');}")
            r6 = await pg.evaluate("()=>(document.querySelector('.tkband')||{}).textContent")
            await pg.screenshot(path='%s/vq_keiko_%s.png'%(out,nm))
            print(nm, r1, r2, r3, r4, r5, r6, errs[:3])
        await b.close()
asyncio.run(main())
