# v398 弟子の取り合い:2 人のプレイヤー(同じページで addPlayer)・相手の動き・勧誘の保留・週末の決め手・戦績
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
              const h2=G.heya.findIndex((x,i)=>i!==ME()&&x.n==='高砂');addPlayer(h2>=0?h2:5);G.money=9000;
              const p0=G.pros.find(p=>p.r.amaId!=null)||G.pros[0];if(p0.r.amaId==null)p0.r.amaId=999;
              inP(G.P[1].h,()=>{G.money=9000;G.pros.push(prosCopy(p0));});
              window._cid=p0.cid;window._nm=p0.n;return [G.P.length,trRivals(p0).length,trWant(p0)];}""")
            # 相手が 2 回会いに行く
            r2=await pg.evaluate("""()=>{inP(G.P[1].h,()=>{const q=G.pros.find(x=>x.r.amaId===G.pros.find(y=>y.cid)?1:1);});
              inP(G.P[1].h,()=>{const q=G.pros.find(x=>x.r.amaId===G.P[0].pros?0:0)||0;const q2=G.pros.find(x=>x.cid===window._cid)||G.pros.find(x=>x.n===window._nm);doTrack(q2.cid);closeM();});doWeek();
              const p=G.pros.find(x=>x.cid===window._cid);trackPros(p.cid,'oy');closeM();return [JSON.stringify((G.news||G.log||[]).slice(0,3)).slice(0,200) ,typeof njLv==='function'?njLv(p):0];}""")
            await pg.evaluate("()=>{go('scout');}");await pg.wait_for_timeout(200)
            l=pg.get_by_text('あとで読む')
            if await l.count(): await l.first.click()
            r3=await pg.evaluate("()=>[document.querySelectorAll('.trr').length,document.querySelectorAll('.trk').length]")
            # 札を開く
            await pg.evaluate("()=>{const c=[...document.querySelectorAll('.nl.ncg>.nr.nc')].find(c=>c.querySelector('.trk'));if(c)c.click();}");await pg.wait_for_timeout(300)
            r4=await pg.evaluate("()=>document.querySelectorAll('.trbox').length")
            el=await pg.query_selector('#nspop.on .nppanel, #nspop.on>div, #nspop.on')
            if el and nm=='mini': await el.screenshot(path='%s/tr_box.png'%out)
            await pg.evaluate("()=>{const x=document.querySelector('#nspop .npx');if(x)x.click();}")
            # ひと押しと勧誘(両方)
            r5=await pg.evaluate("""()=>{const p=G.pros.find(x=>x.cid===window._cid);trPush(p.cid,'oy');closeM();const m1=offerPros(p.cid,1);
              let m2='';inP(G.P[1].h,()=>{const q=G.pros.find(x=>x.cid===window._cid);m2=offerPros(q.cid,0);});return [m1,m2,!!p.trOff];}""")
            r6=await pg.evaluate("""()=>{doWeek();const H0=G.heya[G.P[0].h],H1=G.heya[G.P[1].h];return [JSON.stringify(H0.tori&&[H0.tori.w,H0.tori.l]),JSON.stringify(H1.tori&&[H1.tori.w,H1.tori.l]),(H0.tori&&H0.tori.L[0]||{}).why,G.pros.some(x=>x.cid===window._cid)]}""")
            await pg.evaluate("()=>{go('scout');}");await pg.wait_for_timeout(300)
            r7=await pg.evaluate("()=>document.getElementById('mdl').classList.contains('on')&&document.querySelector('#mbox .trres')?document.querySelector('#mbox .kime').textContent:'no'")
            if nm=='mini': await (await pg.query_selector('#mbox')).screenshot(path='%s/tr_res.png'%out)
            await pg.evaluate("()=>{closeM();go('kiroku');}");await pg.wait_for_timeout(300)
            r8=await pg.evaluate("()=>(document.querySelector('#trkr')||{}).textContent")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,r2,r3,r4,r5,r6,r7,(r8 or '')[:120],ov,errs[:3])
        await b.close()
asyncio.run(main())
