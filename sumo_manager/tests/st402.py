# v399 部屋付き親方の取り合い・移籍の申し入れ(同じページで addPlayer:同じ一門の部屋)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();
              const ic=me().ic;const h2=G.heya.findIndex((x,i)=>i!==ME()&&!x.closed&&x.ic===ic&&!isPH(i));addPlayer(h2);G.money=9000;inP(G.P[1].h,()=>{G.money=9000;G.ev=[];});
              let s=G.market.find(x=>x.role==='co'&&x.tid!=null&&x.from!==G.heya[h2].n);if(!s){const k=Object.keys(G.toshi).find(k=>G.toshi[k].heya&&G.toshi[k].heya!==G.heya[h2].n&&G.heya.find(h=>h.n===G.toshi[k].heya&&h.ic===ic&&!isPH(G.heya.indexOf(h)))&&!G.toshi[k].left);s=staffFromToshi(G.toshi[k],+k);s.from=G.toshi[k].heya;G.market.push(s);}
              stShare();window._sid=s.sid;let c=0;inP(G.P[1].h,()=>{c=G.market.filter(x=>x.sid===s.sid).length;});return [G.heya[h2].n,c];}""")
            r2=await pg.evaluate("""()=>{const sid=window._sid;stTalk(sid);closeM();stPushGo(sid);closeM();const m1=hireStaff(sid);let m2='';inP(G.P[1].h,()=>{const s=G.market.find(x=>x.sid===sid);s.stTalk=1;m2=hireStaff(sid);});return [m1.slice(0,40),m2.slice(0,40)];}""")
            await pg.evaluate("()=>{UI.stT='hire';go('staff');}");await pg.wait_for_timeout(300)
            l=pg.get_by_text('あとで読む')
            if await l.count(): await l.first.click()
            await pg.evaluate("()=>{const h=[...document.querySelectorAll('.kacc')].find(e=>/雇える人/.test(e.textContent));if(h){(h.querySelector('summary,.kh,h2,div')||h).click();}}");await pg.wait_for_timeout(300)
            r3=await pg.evaluate("()=>[document.querySelectorAll('.card.stc').length,!!document.getElementById('stask')]")
            await pg.evaluate("()=>stOpen(window._sid)");await pg.wait_for_timeout(200)
            if nm=='mini': await (await pg.query_selector('#mbox')).screenshot(path='%s/st_open.png'%out)
            await pg.evaluate("()=>closeM()")
            r4=await pg.evaluate("""()=>{doWeek();let a=0,b=0;inP(G.P[0].h,()=>{a=G.staff.filter(x=>x.sid===window._sid).length;});inP(G.P[1].h,()=>{b=G.staff.filter(x=>x.sid===window._sid).length;});const H0=G.heya[G.P[0].h],H1=G.heya[G.P[1].h];return [a,b,JSON.stringify(H0.stori&&[H0.stori.w,H0.stori.l]),(H0.stori||{L:[{}]}).L[0].why];}""")
            await pg.evaluate("()=>{render();}");await pg.wait_for_timeout(200)
            r5=await pg.evaluate("()=>document.querySelector('#mbox .trres')?document.querySelector('#mbox .kime').textContent:'no'")
            if nm=='mini': await (await pg.query_selector('#mbox')).screenshot(path='%s/st_res.png'%out)
            await pg.evaluate("()=>closeM()")
            # 移籍の申し入れ:勝った側の親方を、もう一方が申し入れる
            r6=await pg.evaluate("""()=>{const sid=window._sid;let who=-1;G.P.forEach((P,i)=>{inP(P.h,()=>{if(G.staff.some(x=>x.sid===sid))who=i;});});if(who<0)return 'none';const other=1-who;
              let res='';inP(G.P[other].h,()=>{stAsk(sid,G.P[who].h);closeM();});doWeek();
              inP(G.P[who].h,()=>{const e=G.ev.find(x=>x.k==='stXfer');res=e?EVT.stXfer.d(e):'noev';if(e){res+=' / '+EVT.stXfer.ap(e,0);G.ev=G.ev.filter(x=>x!==e);}});
              while(G.phase==='train')doWeek();let k=0;while(G.phase==='basho'&&k++<30)advanceDay();G.ev=[];G.P.forEach(P=>{P.ev=[];});nextCycle();
              let a=0;inP(G.P[other].h,()=>{a=G.staff.filter(x=>x.sid===sid).length;});return [res.slice(0,140),a,G.phase];}""")
            await pg.evaluate("()=>{UI.stT='hire';go('staff');}");await pg.wait_for_timeout(200)
            if nm=='mini':
                el=await pg.query_selector('#stask')
                if el: await el.screenshot(path='%s/st_ask.png'%out)
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,r2,r3,r4,r5,r6,ov,errs[:3])
        await b.close()
asyncio.run(main())
