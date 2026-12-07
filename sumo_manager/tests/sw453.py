# v453 若者頭・世話人の欄(いる/いない)、研修に目利きが出ない
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        for k,full in [('A',1),('B',0)]:
            pg=await b.new_page(viewport={'width':1133,'height':744});pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""(full)=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){};if(full){G.wkg={n:'テスト山',mo:'幕下3',age:48,own:1};G.sewa=[{n:'テスト海',b:G.bnum,age:35,rk:'十両12'}];}
              UI.view='staff';UI.stT='mg';render();const t=document.getElementById('app').innerText;
              const opts=[...document.querySelectorAll('#app select option')].map(o=>o.textContent).filter(x=>/undefined|目利き/.test(x));
              return [/若者頭・世話人/.test(t),/テスト山/.test(t),/テスト海/.test(t),/まだいません/.test(t),opts,/目利きで見立て/.test(document.body.innerHTML)];}""",full)
            print(k,r);await pg.screenshot(path=f'/tmp/t447/v453_{k}.png',full_page=True);await pg.close()
        print('errs',errs[:2]);await b.close()
asyncio.run(main())
