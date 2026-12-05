# v400 マネージャーの取り合い(同じページで addPlayer)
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
              const h2=G.heya.findIndex((x,i)=>i!==ME()&&!x.closed&&!isPH(i)&&x.n!=='式秀');addPlayer(h2);G.money=9000;inP(G.P[1].h,()=>{G.money=9000;G.ev=[];G.staff=G.staff.filter(x=>x.role!=='sc');});
              G.staff=G.staff.filter(x=>x.role!=='sc');const s=mkStaff('sc',14);s.sk={meki:13,net:13,jim:12,eig:12};G.market.push(s);stShare();window._sid=s.sid;
              let c=0;inP(G.P[1].h,()=>{c=G.market.filter(x=>x.sid===s.sid).length;});return [c,s.mgS,s.sal];}""")
            r2=await pg.evaluate("""()=>{const sid=window._sid;stTalk(sid);closeM();stPushGo(sid);closeM();stLvSet(sid,2);closeM();const m1=hireStaff(sid);let m2='';inP(G.P[1].h,()=>{m2=hireStaff(sid);});return [m1.slice(0,30),m2.slice(0,30)];}""")
            await pg.evaluate("()=>{UI.stT='hire';go('staff');}");await pg.wait_for_timeout(300)
            l=pg.get_by_text('あとで読む')
            if await l.count(): await l.first.click()
            await pg.evaluate("()=>{const h=[...document.querySelectorAll('.kacc')].find(e=>/雇える人/.test(e.textContent));if(h){(h.querySelector('summary,.kh,h2,div')||h).click();}}");await pg.wait_for_timeout(300)
            r3=await pg.evaluate("()=>document.querySelectorAll('.card.stc').length")
            await pg.evaluate("()=>stOpen(window._sid)");await pg.wait_for_timeout(200)
            if nm=='mini': await (await pg.query_selector('#mbox')).screenshot(path='%s/mg_open.png'%out)
            await pg.evaluate("()=>closeM()")
            r4=await pg.evaluate("""()=>{doWeek();let a=null,b=null;inP(G.P[0].h,()=>{const s=G.staff.find(x=>x.sid===window._sid);a=s?s.sal:0;});inP(G.P[1].h,()=>{const s=G.staff.find(x=>x.sid===window._sid);b=s?s.sal:0;});const H=G.heya[G.P[0].h];return [a,b,(H.stori||{L:[{}]}).L[0].why];}""")
            await pg.evaluate("()=>render()");await pg.wait_for_timeout(200)
            r5=await pg.evaluate("()=>document.querySelector('#mbox .trres')?document.querySelector('#mbox .trres').textContent.slice(0,160):'no'")
            if nm=='mini': await (await pg.query_selector('#mbox')).screenshot(path='%s/mg_res.png'%out)
            print(nm,r,r2,r3,r4,r5,errs[:3])
        await b.close()
asyncio.run(main())
