import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for w,n in [(1180,'ipad'),(390,'phone')]:
        pg=b.new_page(viewport={'width':w,'height':820});pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();newGameReal('式秀');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();closeM();go('cal');}")
        pg.wait_for_timeout(300)
        r=pg.evaluate("()=>{calOpen(G.bnum,3);return 1}");pg.wait_for_timeout(500)
        print(pg.evaluate("()=>{const i=document.querySelector('#mbox .sctop');return i?[i.src.length,i.naturalWidth,i.getBoundingClientRect().height]:null}"))
        pg.screenshot(path='/tmp/vn/wk_%s.png'%n);pg.close()
    print(errs)
