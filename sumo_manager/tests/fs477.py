# v477 海外へスカウトに行く:枠の帯・窓・5 日の留守・候補が入る・ほかの外出を断る・枠がうまっていると押せない(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;G.ev=[];while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();while(G.ev.length)resolveEv(G.ev[0].id,0);
              G.money+=500;UI.view='scout';render();for(let i=0;i<5;i++){try{closeM()}catch(e){}}
              const band=document.querySelector('.fsb');const a=[!!band,band&&band.textContent.indexOf('空き')>=0,!!document.querySelector('.sdb + .fsb')];
              fsUI('mn','oy');const m=document.querySelectorAll('.fsc').length;const m0=G.money,n0=G.pros.length;
              const real=Math.random;let k=0;Math.random=()=>{k++;return k<3?.99:real();};fsGo();Math.random=real;
              const got=G.pros.slice(n0);
              const tp=G.pros.find(p=>!p.r.fr&&p.lastV!==vWk());const blk=tp?trackPros(tp.cid):'none';
              return a.concat([m,m0-G.money,got.length,got.map(p=>p.n+'/'+p.r.home+'/'+p.src).join(' '),oyD(),oyLeft(),String(blk).slice(0,20),Math.round(oyAw()*100)/100]);}""")
            await pg.evaluate("()=>{for(let i=0;i<5;i++){try{closeM()}catch(e){}}UI.view='scout';render();}")
            el=await pg.query_selector('.fsb')
            if el and nm in('mini','phone'): await (await pg.query_selector('.sdb')).screenshot(path='%s/fs477_sd_%s.png'%(out,nm))
            r2=await pg.evaluate("""()=>{for(let i=0;i<5;i++){try{closeM()}catch(e){}}const t=ownAll()[0];t.fr=true;render();const b=document.querySelector('.fsb');const dis=b&&b.querySelector('button').disabled;t.fr=false;
              /* 次の週は 0 に戻る・ほかの国も行ける */
              while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();while(G.ev.length)resolveEv(G.ev[0].id,0);const z=oyD();fsUI('us','oy');return [b.textContent.indexOf('うまって')>=0,dis,z,document.querySelectorAll('.fsc.on').length,frSlot()?frSlot().n:'-',(document.querySelector('#modal h2,.modal h2')||{}).textContent];}""")
            el=await pg.query_selector('#modal .box, .modal, #mbox')
            if nm in('mini','phone'): await pg.screenshot(path='%s/fs477_m_%s.png'%(out,nm))
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,r2,ov,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
