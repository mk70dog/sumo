# v483 今週の親方の予定:親方と部屋付き親方の行・ます目(外/海)・あと何日・出かけた先・響き・帯(海外スカウト)の差し込み位置(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);G.money+=500;
              const co=G.staff.find(s=>s.role==='co');const pr=G.pros.find(p=>!p.r.fr&&p.lastV!==vWk());if(pr)trackPros(pr.cid);try{closeM()}catch(e){}
              fsUI('eu',String(co.sid));fsGo();try{closeM()}catch(e){}UI.view='scout';render();
              const sd=document.querySelector('.sdb');const rows=[...sd.querySelectorAll('.pr')].map(r=>r.querySelector('.who').textContent+'|'+[...r.querySelectorAll('.d i')].map(i=>i.textContent).join('')+'|'+r.querySelector('.l').textContent);
              return [rows,sd.querySelector('.s').textContent.slice(0,40),!!document.querySelector('.sdb + .fsb, .sdb + .fsx, .sdb ~ .fsb')];}""")
            if nm in('ipadL','phone'):
                el=await pg.query_selector('.sdb')
                if el: await el.screenshot(path='%s/sd483_%s.png'%(out,nm))
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
