# v449 名前を It's a Sumo World に変えたあとも、前の名前(Grand Sumo Manager …)の二人相撲の Gist が見つかるか
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1500)
        r=await pg.evaluate("""async()=>{const now=new Date().toISOString();
          const L=[{id:'old1',description:'Grand Sumo Manager 二人相撲',updated_at:now,files:{'host.json':{raw_url:'x'}}},
                   {id:'new1',description:"It's a Sumo World 二人相撲",updated_at:now,files:{'host.json':{raw_url:'x'}}},
                   {id:'oth',description:'ほかの Gist',updated_at:now,files:{'host.json':{raw_url:'x'}}}];
          window.fetch=async(u)=>({ok:true,status:200,json:async()=>L,text:async()=>'{}'});
          MPT.mock=false;let ids=[];try{const x=await MPT.list();ids=x.map(g=>g.id||g);}catch(e){ids=['ERR '+e];}
          return [ids,document.title];}""")
        print(r,errs[:2]);await b.close()
asyncio.run(main())
