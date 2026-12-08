# v476 年齢の札(この場所の表):札・あと何年・凡例・目利きでずれ・はみ出し(4 サイズ)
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
              wk();wk();wk();while(G.ev.length)resolveEv(G.ev[0].id,0);go('keiko');for(let i=0;i<5;i++){try{closeM()}catch(e){}}kbMode('b');for(let i=0;i<5;i++){try{closeM()}catch(e){}}
              const b=document.querySelector('.kbb');const tags=[...b.querySelectorAll('.agt')].filter(e=>!e.closest('.aglg')).map(e=>e.textContent);
              const chk=ownAll().every(r=>{const T=agTag(r),g=GT[r.gt];return T.t===(r.age<g.e?'伸び盛り':r.age<=g.d?'円熟':'下り坂');});
              const r0=ownAll().find(r=>agTag(r).y);let d=null;if(r0){const o=me().oy.meki;me().oy.meki=20;const y1=agTag(r0).y;me().oy.meki=o;d=[y1,Math.max(1,Math.ceil(GT[r0.gt].d-r0.age))];}
              return [tags.length,[...new Set(tags)].join('/'),b.querySelectorAll('.agy').length,!!b.querySelector('.aglg'),chk,d,/歳/.test(b.textContent),document.querySelectorAll('.aglg').length];}""")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            await pg.evaluate("()=>{kbMode('w');kbMode('b');}");n2=await pg.evaluate("()=>document.querySelectorAll('.kbb .aglg').length")
            el=await pg.query_selector('.kvg')
            if el and nm in('mini','phone'): await el.screenshot(path='%s/ag476_%s.png'%(out,nm))
            print(nm,r,n2,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
