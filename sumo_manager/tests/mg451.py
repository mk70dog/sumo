# v451 マネージャーに目利きがない・会いに行く人は親方だけ・営業が低くても後援会は減らない・前の版の「スカウト上手」は人脈へ
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){};
          const old={sid:9991,role:'sc',n:'テスト',age:40,sk:{meki:17,net:9,jim:8,eig:5},tok:'meki',bg:'元幕下',sal:20,reg:0};G.staff.push(old);
          const lo={sid:9992,role:'sc',n:'テスト2',age:40,sk:{net:9,jim:8,eig:3},tok:'jim',bg:'元銀行員',sal:20,reg:0};G.staff.push(lo);
          const E=mgEff();const vis=visitors().map(v=>v.n);
          const mk=[];for(let i=0;i<200;i++){const s=mkStaff('sc',10);mgSpec(s,1);mk.push(s);}
          const anyMeki=mk.some(s=>s.sk.meki!=null)||G.staff.some(s=>s.role==='sc'&&s.sk.meki!=null);
          UI.view='staff';render();const txt=document.getElementById('app').innerText;
          return {old:old.sk,oldTok:old.tok,eig:E.eig,vis,anyMeki,toks:[...new Set(mk.map(s=>s.tok))],mgMeki:/マネージャー[^\\n]{0,40}目利き/.test(txt)};}""")
        print(r,errs[:2]);await b.close()
asyncio.run(main())
