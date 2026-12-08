# v480 名札掛け:部屋付き親方・親方が日数で出かけたら裏返し(海外は「海外視察」)、次の週に戻る(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);
              const co=G.staff.find(s=>s.role==='co');const nf=()=>{go('home');for(let k=0;k<5;k++){try{closeM()}catch(e){}}return [...document.querySelectorAll('.nf')].map(e=>(e.classList.contains('out')?'裏:':'')+e.textContent);};
              const a0=nf().slice(0,3);G.money+=500;fsUI('mn',String(co.sid));fsGo();try{closeM()}catch(e){}const a1=nf().slice(0,3);
              addOyD(2,'佐藤に会いに行く');const a2=nf().slice(0,3);while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();const a3=nf().slice(0,3);return [a0,a1,a2,a3];}""")
            if nm in('ipadL','phone'): await pg.screenshot(path='%s/nf480_%s.png'%(out,nm))
            print(nm,r,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
