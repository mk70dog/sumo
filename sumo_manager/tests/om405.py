# v402 おまかせで 3 年:部屋ごとの若い力士の伸び(v401 と v402 をくらべる)
import sys, asyncio
from playwright.async_api import async_playwright
async def run(pg,f,h):
    await pg.goto('file://'+f);await pg.wait_for_timeout(900)
    return await pg.evaluate("""(h)=>{let tot=0,n=0,res=[];for(let s=0;s<3;s++){Math.random=(function(seed){return function(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};})(1000+s*77);
       localStorage.clear();newGameReal(h);UI.title=0;UI.start=0;G.ev=[];nextCycle();const o=own().filter(r=>r.age<=24);const st={};o.forEach(r=>st[r.id]=ovr(r));
       for(let b=0;b<18;b++){let k=0;while(G.phase==='train'&&k++<10)doWeek();k=0;while(G.phase==='basho'&&k++<40)advanceDay();G.ev=[];if(G.P)G.P.forEach(P=>P.ev=[]);if(!nextCycle()){G.ev=[];nextCycle();}}
       o.forEach(r=>{if(!r.ret){tot+=ovr(r)-st[r.id];n++;}});}return [h,n,(tot/Math.max(1,n)).toFixed(3)];}""",h)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        for f in sys.argv[1:]:
            for h in ['伊勢ヶ濱','木瀬']:
                print(f.split('/')[-1],await run(pg,f,h))
        await b.close()
asyncio.run(main())
