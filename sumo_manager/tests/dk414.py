# v411:独立して始めたとき、G.ev に元の部屋の力士の出来事が残らないか(何回か試す)。v410 と比べる
import asyncio,sys
from playwright.async_api import async_playwright
async def run(f):
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744});err=[]
    pg.on('pageerror',lambda e:err.append(str(e)))
    await pg.goto('file:///home/claude/sumo/sumo_manager/'+f);await pg.wait_for_timeout(1500)
    r=await pg.evaluate("""()=>{let bad=0,ev=0,tries=0,out=[];const L=dokList();
      for(let t=0;t<40&&tries<25;t++){const x=L[t%L.length];if(!x)continue;tries++;const ws=dokWs(x);const keep=ws.slice(0,Math.min(2,ws.length)).map(w=>w.n);
        localStorage.clear();newGameDok(x.n,keep);const me=ME();
        G.ev.forEach(e=>{ev++;['rid','aid','cid'].forEach(k=>{const r=e[k]!=null&&G.R[e[k]];if(r&&r.h!==me){bad++;out.push(x.n+':'+e.k+':'+r.n);}});});}
      return [tries,ev,bad,out.slice(0,5)];}""")
    print(f,r,'errors',err[:3]);await b.close()
async def main():
  for f in sys.argv[1:] or ['sumo_manager_v410.html','sumo_manager_v411.html']: await run(f)
asyncio.run(main())
