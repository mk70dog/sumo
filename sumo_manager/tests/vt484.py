# v484 素質の見立てを幅のある段で:札・知らせの窓・記録の表の段がそろう(4 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('立川');UI.title=0;UI.start=0;const ev=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);};ev();G.money+=500;
              const L=G.pros.filter(x=>!prSeen(x)&&x.eo!=null&&!x.r.fr).slice(0,3);const out=[];
              const cardG=p=>{UI.view='scout';render();for(let k=0;k<5;k++){try{closeM()}catch(e){}}const c=[...document.querySelectorAll('.card')].find(e=>e.textContent.indexOf(p.n)>=0);const sd=c&&[...c.querySelectorAll('.info > div')].find(x=>x.textContent.startsWith('素質'));return sd?sd.querySelector('b').textContent:'?';};
              for(const p of L){if(!G.pros.includes(p))continue;doTrack(p.cid);const w=(document.querySelector('#mbox')||{}).innerText||'';try{closeM()}catch(e){}
                const cg=cardG(p);const okw=w.indexOf(cg)>=0;vLog(p.cid);const lg=[...document.querySelectorAll('#mbox .vlt tr')].filter(tr=>tr.children.length>=3&&tr.children[2].querySelector('b')).slice(-1).map(tr=>tr.children[2].querySelector('b').textContent)[0];try{closeM()}catch(e){}
                out.push([cg,okw,lg,cg===lg]);}
              ev();doWeek();ev();for(const p of L){if(!G.pros.includes(p))continue;doTrack(p.cid);const w=(document.querySelector('#mbox')||{}).innerText||'';try{closeM()}catch(e){}const cg=cardG(p);out.push(['2回目',cg,w.indexOf(cg)>=0]);}
              return out;}""")
            print(nm,r,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
