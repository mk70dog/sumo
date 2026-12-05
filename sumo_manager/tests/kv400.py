# v397 弟子の声と相談:気がかりの見つけ方・部屋の声・相談 6 種の答え
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f);await pg.wait_for_timeout(900)
        print(await pg.evaluate("()=>[typeof grow,typeof TECH,typeof R,typeof pick,typeof doRetire,typeof heyaTop]"))
        await pg.evaluate("()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=5000;const o=own();o[0].w=o[0].wT-25;o[0].join=G.bnum-1;o[1].fat=80;o[2].mor=20;o[2].fat=70;if(o[3]){o[3].mor=15;o[3].age=24;}}")
        r=await pg.evaluate("()=>own().map(r=>r.n+':'+kvWorries(r).join(','))")
        print(r)
        k=await pg.evaluate("()=>koePeople().map(p=>p.who+'('+p.role+'):'+p.lines.join(' / '))")
        print('\n'.join(k))
        # 相談 6 種
        res=[]
        for tp in ['taiju','kitsui','nemu','kowai','ani','yame']:
            for i in range(3):
                t=await pg.evaluate("([tp,i])=>{const r=own().find(x=>!x.ret);const e={k:'soudan',rid:r.id,tp:tp,aid:own()[1].id};const d=EVT.soudan.d(e);const c=EVT.soudan.c(e);if(i>=c.length)return null;const a=EVT.soudan.ap(e,i);return [d,c[i],a]}",[tp,i])
                if t: res.append(t)
        for x in res: print(x)
        # 相談が起きる
        n=await pg.evaluate("()=>{const c={};for(let i=0;i<60;i++){const e={k:'soudan'};if(EVT.soudan.init(e)!==false)c[e.tp]=(c[e.tp]||0)+1;}return c}")
        print(n)
        await pg.evaluate("()=>{go('home');}");await pg.wait_for_timeout(300)
        await pg.screenshot(path='%s/kv_home.png'%out)
        cv=await pg.evaluate("()=>typeof cvWeek==='function'?cvWeek().map(x=>JSON.stringify(x).slice(0,160)):[]")
        print('\n'.join(cv))
        print(errs[:3])
        await b.close()
asyncio.run(main())
