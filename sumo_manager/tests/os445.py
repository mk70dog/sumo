# v445 注目の選手の帯のボタン:今日の取組を土俵で見る(窓が開く)・明日の作戦を決める(明日の取組の札へ)。結果を伏せるオン/オフ、3 サイズ
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
          for fz in ['1','0']:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            r=await pg.evaluate("""(fz)=>{localStorage.clear();localStorage.setItem('sumoFz',fz);newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];
              let g=0;while(G.phase!=='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
              for(let i=0;i<3;i++)UI.bouts=advanceDay();const B=G.B,d=B.day;const tom=x=>B.cur.some(p=>p[0]===x.id||p[1]===x.id);
              const o=own().filter(r=>B.rec[r.id]&&!B.rec[r.id].ky);const a=o.find(r=>{const y=B.rec[r.id].res[d-1];return y&&y.r!=='や'&&y.r!=='□'&&y.r!=='■'&&tom(r);});
              G.oshi=[a.id];try{closeM()}catch(e){};UI.view='basho';render();try{closeM()}catch(e){};
              return [a.n,[...document.querySelectorAll('.osbb')].map(e=>e.textContent)];}""",fz)
            await pg.evaluate("()=>{document.querySelector('.osbb').click()}");await pg.wait_for_timeout(700)
            m=await pg.evaluate("()=>{const f=document.getElementById('fsov');return [!!f,f?f.querySelector('.top').textContent.replace(/\\s+/g,' '):null]}")
            if nm=='mini' and fz=='1': await pg.screenshot(path='%s/os445_dh.png'%out)
            await pg.evaluate("()=>{try{fsClose()}catch(e){};try{closeM()}catch(e){}}");await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{const e=document.querySelector('.osbb.tac');if(e)e.click()}");await pg.wait_for_timeout(900)
            t=await pg.evaluate("()=>{const x=document.querySelector('.nx.osfl');return [UI.bsec,!!x,x?!x.classList.contains('cl'):null,x?Math.round(x.getBoundingClientRect().top):null,document.documentElement.scrollWidth<=innerWidth+1]}")
            if nm=='mini': await pg.screenshot(path='%s/os445_tac_%s.png'%(out,fz))
            if nm=='phone' and fz=='0':
                await pg.evaluate("()=>{UI.view='basho';render();window.scrollTo(0,0)}");await pg.wait_for_timeout(300)
                el=await pg.query_selector('.osband')
                if el: await el.screenshot(path='%s/os445_band_phone.png'%out)
            print(nm,'fz',fz,r,m,t,errs[:3])
            await pg.close()
        await b.close()
asyncio.run(main())
