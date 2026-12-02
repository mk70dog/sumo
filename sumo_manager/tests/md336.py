import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
    pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;for(let i=0;i<12;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='post')nextCycle();else if(G.phase==='train')doWeek();else UI.bouts=advanceDay();}closeM();document.querySelectorAll('.cvov').forEach(e=>e.remove());go('kiroku');krTab&&krTab('md');}""")
    for t in range(3):
        r=pg.evaluate("""()=>{closeM();const a=document.getElementById('app');return [...a.children].slice(0,5).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,30))}""");print(r)
        pg.evaluate("()=>{window.scrollTo(0,0);const b=[...document.querySelectorAll('.krt button')].find(x=>/メディア/.test(x.textContent));if(b)b.click();closeM();}");pg.wait_for_timeout(300)
    pg.evaluate("()=>{window.scrollTo(0,0)}");pg.screenshot(path='/tmp/vn/md2.png');print(errs)
