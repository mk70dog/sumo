# v473 外出を日数で:会いに行く(近場1・国内2・遠方3、週4日まで)、親に会う 2 日、手がかりは誰が行くか選ぶ、稽古の響き、新弟子タブの帯(3 サイズ)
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
              G.money=5000;const out={};
              const P=G.pros.filter(x=>x.r);const by=d=>P.find(x=>vDays(x)===d&&x.lastV!==vWk());
              const Q=P.slice().sort((x,y)=>vDays(x)-vDays(y));const a=Q[0],b=Q[Q.length-1];out.d=[a&&vDays(a),b&&vDays(b)];
              out.m1=trackPros(a.cid,'oy');out.oy1=oyD();out.m2=trackPros(b.cid,'oy');out.oy2=oyD();
              const c=Q.slice().reverse().find(x=>x.lastV!==vWk()&&x!==a&&x!==b);out.m3=c?trackPros(c.cid,'oy'):'-';out.oy3=oyD();out.left=oyLeft();
              out.slots=meSlots();out.aw=Math.round(oyAw()*100)/100;out.awayN=G.awayN||0;
              /* 手がかり */
              G.kake=[];for(let i=0;i<30&&G.kake.length<3;i++)mmKake();
              out.kk=G.kake.length;
              if(G.kake[0]){mmKakeUI(G.kake[0].id);out.opts=[...document.querySelectorAll('#mbox .btn')].map(e=>e.textContent.slice(0,14)+(e.disabled?'×':''));closeM();}
              if(G.kake[0]){const id=G.kake[0].id;const n0=(G.mimiOf||[]).length;G.staff.filter(s=>s.role==='sc').length||0;mmKakeGo2(id,'mg');out.mg=[(G.mimiOf||[]).length-n0,(G.mimiOf||[])[0]&&G.mimiOf[0].nosee];try{closeM()}catch(e){}}
              /* 週をまたぐと戻る */
              while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();out.after=[oyD(),oyLeft(),G.tmp.away||0];
              go('scout');for(let i=0;i<5;i++){try{closeM()}catch(e){}}return out;}""")
            await pg.wait_for_timeout(300)
            el=await pg.query_selector('.sdb')
            t=await pg.evaluate("()=>{const e=document.querySelector('.sdb');return e?e.innerText.replace(/\\s+/g,' '):'none'}")
            if el: await el.screenshot(path='%s/sd473_%s.png'%(out,nm))
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,'|',t[:120],ov,errs[:3])
            await pg.close()
        await b.close()
asyncio.run(main())
