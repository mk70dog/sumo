# 新着の印(新弟子・記録)が、窓で開いたときに出るか。usage: python3 nw231.py 本体.html 写真の出し先
import sys, json
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(); res = {}
    for name, (w, h) in {'ipad_l': (1180, 820), 'phone': (390, 844)}.items():
        pg = b.new_page(viewport={'width': w, 'height': h}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(300)
        pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=false;UI.start=null;if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}
          for(let i=0;i<3;i++)doWeek();G.pros.forEach((p,i)=>p.seen=i<G.pros.length-1?1:0);UI.view='home';render();document.querySelectorAll('.cvov').forEach(x=>x.remove());}""")
        r = {}
        for tab in ['新弟子', '記録']:
            pg.evaluate("()=>document.querySelectorAll('.cvov').forEach(x=>x.remove())")
            pg.click('#nav button:has-text("%s")' % tab); pg.wait_for_timeout(400)
            r[tab] = pg.evaluate("()=>[!!document.querySelector('#pv .pvnw'),!!document.querySelector('#pv .nwbar'),document.querySelectorAll('#pv .nwt').length,(document.querySelector('#pv .nwbar')||{}).innerText||'']")
            pg.screenshot(path='%s/nw231_%s_%s.png' % (out, name, 'scout' if tab == '新弟子' else 'kiroku'))
        r['errors'] = errs; res[name] = r
    print(json.dumps(res, ensure_ascii=False))
