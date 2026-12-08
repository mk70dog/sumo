# v482 はじめて会いに行った候補の札は「はじめて見た」(「Dから上がった」と出さない)。2 回目からは前の見立てと比べる。記録の表の 1 行目は「?」(4 サイズ)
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
              let p=G.pros.find(x=>!prSeen(x)&&x.eo!=null);if(!p){doWeek();ev();p=G.pros.find(x=>!prSeen(x)&&x.eo!=null);}if(!p)return 'no pros';
              const tagOf=()=>{UI.view='scout';render();for(let k=0;k<5;k++){try{closeM()}catch(e){}}const c=[...document.querySelectorAll('.card')].find(e=>e.textContent.indexOf(p.n)>=0);if(!c)return 'nocard';const sd=[...c.querySelectorAll('.info > div')].find(x=>x.textContent.startsWith('素質'));return (sd?sd.textContent.replace(/\\s+/g,' ').slice(0,30):'')+' || '+[...c.querySelectorAll('.vtg')].map(e=>e.textContent).join('|');};
              const t0=tagOf();trackPros(p.cid);try{closeM()}catch(e){}const t1=tagOf();
              vLog(p.cid);const r1=[...document.querySelectorAll('#mbox .vlt tr')].slice(1).map(tr=>tr.children[2].innerText.replace(/\\s+/g,' '));try{closeM()}catch(e){}
              doWeek();ev();if(!G.pros.includes(p))return [t0,t1,r1,'gone'];trackPros(p.cid);try{closeM()}catch(e){}const t2=tagOf();return [t0,t1,r1,t2];}""")
            print(nm,r,errs[:3]);await pg.close()
        await b.close()
asyncio.run(main())
