import sys,json
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(400)
    r=pg.evaluate(r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
 const o={};UI.view='basho';render();o.d0=[...document.querySelectorAll('#app .pn > h2')].map(e=>e.childNodes[0].textContent).slice(0,12);
 UI.bouts=advanceDay();render();o.d1=[...document.querySelectorAll('#app .pn > h2')].map(e=>e.childNodes[0].textContent).slice(0,12);
 o.blur=document.getElementById('hsP').classList.contains('fzw');o.btn=!!document.querySelector('#app .btns button[onclick="hsJump()"]');return o;}""")
    pg.evaluate("document.querySelectorAll('.cvov').forEach(e=>e.remove());scrollTo(0,0)");pg.screenshot(path='/tmp/ord.png')
    print(json.dumps(r,ensure_ascii=False),errs)
