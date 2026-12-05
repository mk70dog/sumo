# 「辞めたい」の相談(v397)で引退が増えすぎないか:5 年 × 3 回、出来事の答えはくじ。v396 と v402 をくらべる
import sys, asyncio
from playwright.async_api import async_playwright
JS="""(seed)=>{Math.random=(function(s){return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648;};})(seed);
 localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.fac.shuku=12;const st={so:{},yameAns:[0,0,0],ret:0,retWish:0,young:0};
 const ap0=EVT.soudan.ap;EVT.soudan.ap=(e,i)=>{st.so[e.tp]=(st.so[e.tp]||0)+1;if(e.tp==='yame')st.yameAns[i]++;return ap0(e,i);};
 const seen=new Set();
 for(let b=0;b<30;b++){let k=0;while(G.phase==='train'&&k++<10){if(G.wk===2){G.pros.slice(0,3).forEach(p=>{if(ownAll().length<cap()-1)offerPros(p.cid,1);});}doWeek();}
  k=0;while(G.phase==='basho'&&k++<40)advanceDay();
  let g=0;while(G.ev.length&&g++<60){const e=G.ev[0];const E=EVT[e.k];let n=2;try{const c=E&&(typeof E.c==='function'?E.c(e):E.c);n=c?c.length:2;}catch(x){}try{resolveEv(e.id,e.k==='shokei'?0:Math.floor(Math.random()*n));}catch(x){G.ev.shift();}}
  if(!nextCycle()){G.ev=[];nextCycle();}G.money=Math.max(G.money,5000);}
 (G.retired||[]).forEach(x=>{if(x.own||x.h===ME()){st.ret++;if(/本人の希望/.test(x.why||''))st.retWish++;}});
 return st;}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        for f in sys.argv[1:]:
            R=[]
            for sd in [7,17,27]:
                await pg.goto('file://'+f);await pg.wait_for_timeout(900)
                R.append(await pg.evaluate(JS,sd))
            print(f.split('/')[-1]);[print(' ',r) for r in R]
            print('  引退 平均',sum(r['ret'] for r in R)/3,' うち本人の希望',sum(r['retWish'] for r in R)/3)
        await b.close()
asyncio.run(main())
