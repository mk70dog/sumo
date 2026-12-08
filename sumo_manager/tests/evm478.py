# v478 部屋タブの「親方の悩みごと 1 件」を押した窓に、選ぶボタンが出て、押すと決まる(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('立川');UI.title=0;UI.start=0;
              for(let i=0;i<40&&!(G.phase==='train'&&G.bnum>=3);i++){if(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}else if(G.phase==='basho'){while(G.phase==='basho')advanceDay();}else{while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}}
              go('home');for(let i=0;i<3;i++){try{closeM()}catch(e){}}const n0=G.ev.length;
              const bt=[...document.querySelectorAll('#app *')].find(e=>e.children.length<=2&&/親方の悩みごと\\s*\\d+\\s*件/.test(e.textContent)&&e.onclick);if(bt)bt.click();
              const mb=document.getElementById('mbox');const ch=[...mb.querySelectorAll('button[onclick^="doEv"]')].filter(x=>x.offsetParent);return [n0,!!bt,ch.length];}""")
            if nm in('ipadL','phone'): await pg.screenshot(path='%s/evm478_%s.png'%(out,nm))
            r2=await pg.evaluate("""()=>{const mb=document.getElementById('mbox');const c=[...mb.querySelectorAll('button[onclick^="doEv"]')].filter(x=>x.offsetParent)[1];if(c)c.click();return [G.ev.length,!!(document.getElementById('mbox')&&document.getElementById('mbox').offsetParent&&document.getElementById('mbox').innerText.indexOf('今場所の目標')>=0)];}""")
            print(nm,r,r2,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
