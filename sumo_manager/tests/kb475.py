# v475 場所ごとの伸び(案 A):「この週|この場所」の切りかえ・先場所との比べ・週の伸びを丸めない(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];const wk=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();};
              wk();wk();G.kbA.bn=G.bnum-1;wk();const p=!!(G.kbP&&Object.keys(G.kbP.t).length);wk();wk();while(G.ev.length)resolveEv(G.ev[0].id,0);
              const raw=G.wkG.rows.some(x=>Object.values(x.d).some(v=>Math.round(v*10)!==v*10));
              go('keiko');for(let i=0;i<5;i++){try{closeM()}catch(e){}}
              const a=[G.kbA.n,p,raw,document.querySelectorAll('.kbsw button').length,!!document.querySelector('.kvg .kvtw')];
              kbMode('b');for(let i=0;i<5;i++){try{closeM()}catch(e){}}
              const g=document.querySelector('.kvg');return a.concat([g.querySelector('summary b').textContent,g.querySelectorAll('.kbb tr').length,/先場所 \\+|先場所 -/.test(g.textContent),(g.querySelector('.kbb .kvn:last-child')||{}).textContent]);}""")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            el=await pg.query_selector('.kvg')
            if el and nm in('mini','phone'): await el.screenshot(path='%s/kb475_b_%s.png'%(out,nm))
            await pg.evaluate("()=>{kbMode('w');}");await pg.wait_for_timeout(200)
            r2=await pg.evaluate("()=>[!!document.querySelector('.kvg .kvtw'),!document.querySelector('.kbb'),UI.kbM]")
            el=await pg.query_selector('.kvg')
            if el and nm in('mini','phone'): await el.screenshot(path='%s/kb475_w_%s.png'%(out,nm))
            print(nm,r,r2,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
