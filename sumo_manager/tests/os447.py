# v447 ② 自動の★の力士にも「今日の結果」の注目の札 ③ 前の版の保存しかないとき報告の大きさ
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(900)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];G.oshi=null;
          let g=0;while(G.phase!=='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
          UI.view='basho';for(let i=0;i<3;i++){stepDay();try{closeM()}catch(e){}}UI.view='basho';render();
          const o=[...document.querySelectorAll('.osc')].map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,60));
          const str=saveStr();localStorage.removeItem(SAVE);localStorage.setItem('sumoManager446',str);
          const a=sysReport().split('\\n').find(l=>/保存データ/.test(l));save();const b2=sysReport().split('\\n').find(l=>/保存データ/.test(l));
          localStorage.clear();const c=sysReport().split('\\n').find(l=>/保存データ/.test(l));
          return [oshiL().map(r=>r.n),o,a,b2,c];}""")
        for x in r: print(x)
        print('errs',errs[:2])
        await b.close()
asyncio.run(main())
