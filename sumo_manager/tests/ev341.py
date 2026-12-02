import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820},device_scale_factor=1)
    pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
    pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;go('keiko');closeM();document.querySelectorAll('.cvov').forEach(e=>e.remove());}")
    pg.wait_for_timeout(300)
    el=pg.evaluate("()=>{const h=[...document.querySelectorAll('h2,summary b')].find(x=>/育つ環境/.test(x.textContent));const p=h.closest('.pn,details');p.scrollIntoView();if(p.tagName==='DETAILS')p.open=true;return p.outerHTML.length}")
    pg.wait_for_timeout(200)
    box=pg.evaluate("()=>{const h=[...document.querySelectorAll('h2,summary b')].find(x=>/育つ環境/.test(x.textContent));const p=h.closest('.pn,details');const r=p.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}")
    print(box);pg.screenshot(path='/tmp/vn/env.png',clip={'x':box[0],'y':max(0,box[1]-10),'width':box[2],'height':min(700,box[3]+20)})
    print(pg.evaluate("()=>{const h=[...document.querySelectorAll('h2')].find(x=>/育つ環境/.test(x.textContent));return h.closest('.pn').innerText}"))
