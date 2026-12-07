# v450 「休ませる」はけが人と疲労 60 以上だけ。ほかの人の稽古は変えない
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){};UI.view='keiko';
          const L=ownAll();ktPre('std');L.forEach(r=>{r.fat=20;delete r.inj;});L[0].fat=65;L[1].fat=59;L[2].inj={s:1,p:'膝',w:2};
          ktPre('rest');const m=L.map(r=>r.menu);render();const t=(document.querySelector('#toast,.toast')||{}).textContent||'';
          return [m.slice(0,4),m.filter(x=>x==='休').length,L.length,t];}""")
        print(r,errs[:2]);await b.close()
asyncio.run(main())
