# v498 目利きの経験:部屋付き親方が会いに行く(0.15/回)・海外視察から戻る(0.5)・親方は今までどおり(0.15/回、二重に増えない)・上限 18・予定の帯の数字が変わる
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const ev=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);};ev();G.money+=5000;
          const co=G.staff.find(s=>s.role==='co');const out={};out.co0=co.sk.meki;out.oy0=me().oy.meki;
          let n=0,news0=(G.news||[]).length;for(let i=0;i<60&&n<7;i++){if(G.phase!=='train'){if(G.phase==='basho')advanceDay();else{ev();nextCycle();}continue;}const p=G.pros.find(x=>!x.r.fr&&x.lastV!==vWk());let ok=false;if(p){const v0=p.vc||0;trackPros(p.cid,String(co.sid));ok=(p.vc||0)>v0;}if(ok)n++;else{ev();doWeek();ev();}}
          out.coVisits=n;out.co1=co.sk.meki;out.coX=Math.round((co.mkX||0)*100)/100;
          // 親方 1 回
          G.tmp.oyD=0;G.tmp.oyL=[];G.tmp.away=0;const ox0=me().oy.mkX||0;const p2=G.pros.find(x=>!x.r.fr&&x.lastV!==vWk());trackPros(p2.cid,'oy');out.oyX=Math.round(((me().oy.mkX||0)-ox0)*100)/100;
          // 海外:部屋付き親方
          const cx0=co.mkX||0,cm0=co.sk.meki;G.tmp.coD={};G.tmp.coL=[];fsUI('mn',String(co.sid));fsGo();try{closeM()}catch(e){}out.fsT=!!G.fsT;ev();doWeek();ev();out.coFs=Math.round(((co.mkX||0)+(co.sk.meki-cm0)-cx0)*100)/100;
          // 海外:親方
          while(G.phase!=='train'){if(G.phase==='basho')advanceDay();else{ev();nextCycle();}}
          const oxa=me().oy.mkX||0,oma=me().oy.meki;G.tmp.oyD=0;G.tmp.away=0;fsUI('eu','oy');fsGo();try{closeM()}catch(e){}out.fsT2=!!G.fsT;ev();doWeek();ev();out.oyFs=Math.round(((me().oy.mkX||0)+(me().oy.meki-oma)-oxa)*100)/100;
          // 上限 18
          co.sk.meki=18;co.mkX=.9;mkAdd(String(co.sid),.5,'x');out.cap=co.sk.meki;
          // 予定の帯の数字
          co.sk.meki=13;UI.view='scout';render();for(let k=0;k<5;k++){try{closeM()}catch(e){}}const rc=[...document.querySelectorAll('.sdb .pr.co')].map(e=>e.querySelector('.who small').textContent);out.band=rc.join('/');
          out.news=(G.log||[]).filter(x=>/見る目が肥えて/.test(x)).slice(0,3);
          return out;}""")
        print(r,errs[:3]);await b.close()
asyncio.run(main())
