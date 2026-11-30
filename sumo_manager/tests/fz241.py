# v241:結果を伏せるオンで、ほかの小タブに知らせが出るか。usage: python3 fz241.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400)
    pg.evaluate(r"""()=>{localStorage.clear();localStorage.setItem('sumoFz','1');newGameReal('高田川');UI.title=false;UI.start=null;
     if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
     for(let d=0;d<4;d++)UI.bouts=advanceDay();render();go('basho');document.querySelectorAll('.cvov').forEach(e=>e.remove());}""")
    pg.wait_for_timeout(300)
    vis = lambda: pg.evaluate("()=>{const n=document.querySelector('.bsnote');return n?getComputedStyle(n).display:'none'}")
    R = {'res': vis()}
    pg.evaluate("bsGo('hs')"); pg.wait_for_timeout(200); R['hs'] = vis(); pg.screenshot(path=out + '/fz241_hs.png')
    pg.evaluate("fzAll()"); pg.wait_for_timeout(200); R['after_all'] = vis(); R['blur'] = pg.evaluate("document.querySelectorAll('.fzw').length")
    pg.screenshot(path=out + '/fz241_after.png')
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False))
