# v474 稽古の見える化:①メニューの効き目 ②今週の伸び ③疲れの帯と「軽めにする」(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];for(let i=0;i<2;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
              while(G.ev.length)resolveEv(G.ev[0].id,0);const o=ownAll().filter(r=>!(r.inj&&r.inj.s>=2)&&r.d>=3);o[0].fat=82;o[1].fat=74;o.forEach(r=>{r.menu='ぶ';r.it=2;});
              go('keiko');for(let i=0;i<5;i++){try{closeM()}catch(e){}}
              const kg=G.wkG;return [kg&&kg.w,kg&&kg.rows.length,!!document.querySelector('.kvg'),document.querySelectorAll('.kvc').length,document.querySelectorAll('.kvc.on').length,document.querySelectorAll('.kvfb').length,(document.querySelector('.kvw')||{}).textContent];}""")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            for sel,fn in [('.kvg','g'),('.kvw','w')]:
                el=await pg.query_selector(sel)
                if el and nm in('mini','phone'): await el.screenshot(path='%s/kv474_%s_%s.png'%(out,fn,nm))
            await pg.evaluate("()=>{const d=document.querySelector('.kvm');if(d)d.open=true;}");await pg.wait_for_timeout(200)
            el=await pg.query_selector('.kvm')
            if el and nm in('mini','phone'): await el.screenshot(path='%s/kv474_m_%s.png'%(out,nm))
            el=await pg.query_selector('.kvw .btn')
            if el: await el.click();await pg.wait_for_timeout(300)
            r2=await pg.evaluate("()=>[ownAll().filter(r=>r.fat>=70).map(r=>r.it),!!document.querySelector('.kvw')]")
            print(nm,r,r2,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
