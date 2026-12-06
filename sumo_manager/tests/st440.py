# v440 タニマチ・後援会長・記者・商店街の絵:職業ごとの絵・同じ人は同じ絵・経営タブの写真(3 サイズ)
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
              const jobs=TMJOB.map(x=>x[0]);const per={};jobs.forEach(j=>{per[j]=new Set(Array.from({length:60},(_,i)=>tmPic(j,'人'+i))).size;});
              const all=new Set();jobs.forEach(j=>{for(let i=0;i<60;i++)all.add(tmPic(j,'人'+i));});
              const kai={};KAIJOB.forEach(j=>{kai[j]=new Set(Array.from({length:30},(_,i)=>kaiPic(j,'人'+i))).size;});
              const same=tmPic('運送会社 会長','山田 一郎')===tmPic('運送会社 会長','山田 一郎(運送会社 会長・60歳)');
              const ki1=STF.ki,ki2=STF.ki;const kis=new Set();for(const hh of ['式秀','高砂','伊勢ヶ濱','木瀬','二所ノ関','大島']){try{localStorage.clear();newGameReal(hh);kis.add(STF.ki);}catch(e){}}
              localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];
              return {per,tmAll:all.size,kai,same,kiStable:ki1===ki2,kiHeya:kis.size,fem:TMJOB.filter(x=>x[1]==='f').map(x=>x[0])};}""")
            await pg.evaluate("()=>{go('keiei')}");await pg.wait_for_timeout(500)
            r2=await pg.evaluate("()=>({spi:document.querySelectorAll('.spi').length,ov:document.documentElement.scrollWidth<=innerWidth+1})")
            await pg.screenshot(path='%s/kei_%s.png'%(out,nm),full_page=True)
            print(nm,r,r2,errs[:3])
        await b.close()
asyncio.run(main())
