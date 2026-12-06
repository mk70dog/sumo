# v443 本場所タブの「注目の選手」の帯:今日の結果・明日の取組・取組なし・結果を伏せる(3 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];
              let g=0;while(G.phase!=='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
              for(let i=0;i<4;i++)advanceDay();const B=G.B,d=B.day;
              const o=own().filter(r=>B.rec[r.id]&&!B.rec[r.id].ky);
              const today=o.filter(r=>{const y=B.rec[r.id].res[d-1];return y&&y.r!=='や';}),nt=o.filter(r=>!B.rec[r.id].res[d-1]);
              const tom=x=>B.cur.some(p=>p[0]===x.id||p[1]===x.id);
              const a=today.find(tom)||today[0];const c=o.find(x=>x!==a&&!tom(x));const bb=o.find(x=>x!==a&&x!==c&&!B.rec[x.id].res[d-1]&&tom(x))||o.find(x=>x!==a&&x!==c);
              G.oshi=[a,bb,c].filter(Boolean).map(x=>x.id);
              try{localStorage.setItem('sumoFz','0')}catch(e){};
              return [d,G.oshi.map(id=>G.R[id].n+':'+(B.rec[id].res[d-1]||{}).r+':'+tom(G.R[id]))];}""")
            await pg.evaluate("()=>{try{closeM()}catch(e){};go('basho')}");await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{try{closeM()}catch(e){}}")
            t=await pg.evaluate("()=>{const e=document.querySelector('.osband');return e?e.innerText.replace(/\\s+/g,' '):'none'}")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            el=await pg.query_selector('.osband')
            if el: await el.screenshot(path='%s/os_%s.png'%(out,nm))
            badge=await pg.evaluate("()=>[...document.querySelectorAll('.osbn')].map(e=>e.closest('b').dataset.k+e.textContent)")
            await pg.evaluate("()=>{const e=document.querySelector('.osb.tom');if(e)e.click();}")
            k=await pg.evaluate("()=>UI.bsec")
            await pg.evaluate("()=>{try{localStorage.setItem('sumoFz','1')}catch(e){};UI.seenB={};go('basho');}");await pg.wait_for_timeout(300)
            fz=await pg.evaluate("()=>[...document.querySelectorAll('.osbc')].map(e=>e.innerText.replace(/\\s+/g,' '))")
            print(nm,'fz',fz)
            print(nm,r,'|',t[:260],'| badge',badge,'click->',k,'ov',ov,errs[:3])
        await b.close()
asyncio.run(main())
