# v336:スキン・文字が固定され、設定に選ぶ欄がないか。usage: python3 sk339.py 本体.html
import sys,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+sys.argv[1]);pg.wait_for_timeout(800)
    r={}
    pg.evaluate("()=>{localStorage.setItem('sumoSkin','urushig');localStorage.setItem('sumoFont','smin');}");pg.reload();pg.wait_for_timeout(800)
    r['start']=pg.evaluate("()=>({cls:document.body.className})")
    pg.evaluate("()=>{goStart('set')}");pg.wait_for_timeout(300)
    r['startSet']=pg.evaluate("()=>[...document.querySelectorAll('h2')].map(h=>h.textContent).filter(t=>/スキン|文字の形/.test(t))")
    pg.evaluate("()=>{newGameReal('高田川');UI.title=false;UI.start=null;go('sys');}");pg.wait_for_timeout(300)
    r['game']=pg.evaluate("()=>({cls:document.body.className,h2:[...document.querySelectorAll('h2')].map(h=>h.textContent).filter(t=>/スキン|文字の形/.test(t)),font:getComputedStyle(document.body).fontFamily.slice(0,40)})")
    pg.screenshot(path='/tmp/sk339.png');print(json.dumps(r,ensure_ascii=False),errs)
