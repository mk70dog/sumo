# 新弟子の集まり方:決まった遊び方(毎週、素質の高そうな候補に会いに行けるだけ行き、第 2 週に上から 4 人を勧誘)で 3 年。版ごとにくらべる
import sys, asyncio
from playwright.async_api import async_playwright
JS="""(seed)=>{Math.random=(function(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};})(seed);
 localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=20000;G.fac.shuku=12;let joined=0,visits=0;const j0=ownAll().length;const ids=new Set(ownAll().map(r=>r.id));
 for(let b=0;b<18;b++){let k=0;while(G.phase==='train'&&k++<10){
   const P=G.pros.slice().sort((a,c)=>(c.ep||0)-(a.ep||0)).slice(0,8);const V=visitors();
   P.forEach(p=>{for(const v of V){const m=trackPros(p.cid,v.k);if(p.lastV===vWk()){visits++;try{closeM()}catch(e){}break;}}});
   if(G.wk===2){P.slice(0,4).forEach(p=>{if(ownAll().length<cap()-1)offerPros(p.cid,1);});}
   doWeek();}
  k=0;while(G.phase==='basho'&&k++<40)advanceDay();G.ev=[];if(G.P)G.P.forEach(P=>P.ev=[]);if(!nextCycle()){G.ev=[];nextCycle();}G.money=Math.max(G.money,20000);}
 Object.values(G.R).forEach(r=>{if(r&&r.h===ME()&&!ids.has(r.id))joined++;});return [joined,visits];}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        for f in sys.argv[1:]:
            tot=[];
            for sd in [11,22,33]:
                await pg.goto('file://'+f);await pg.wait_for_timeout(900)
                tot.append(await pg.evaluate(JS,sd))
            print(f.split('/')[-1],tot,'入門 平均',sum(x[0] for x in tot)/3)
        await b.close()
asyncio.run(main())
