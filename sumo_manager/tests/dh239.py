# v239:欄の中の一番の実況のひとことが土俵の下に横書きで出るか(幅を測る)。usage: python3 dh239.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []; R = {}
    for name, vw in [('ipad', (1180, 820)), ('ipadp', (820, 1180)), ('phone', (390, 844))]:
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(400)
        pg.evaluate(r"""()=>{localStorage.clear();localStorage.setItem('sumoFz','0');newGameReal('高田川');UI.title=false;UI.start=null;
         if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
         let x=[];for(let d=0;d<15&&!document.querySelector('.dhin');d++){UI.bouts=advanceDay();(UI.bouts||[]).forEach(b=>{if(G.R[b.w]&&G.R[b.l]&&(G.R[b.w].h===ME()||G.R[b.l].h===ME()))b.big=1;});UI.view='basho';render();}
         document.querySelectorAll('.cvov').forEach(e=>e.remove());const e=document.querySelector('.dhin');if(e)e.scrollIntoView();}""")
        pg.wait_for_timeout(4500)
        R[name] = pg.evaluate(r"""()=>{const o=document.querySelector('.dhin .dhph');const l=document.querySelector('.dhin .dhph li.now');if(!o)return null;const r=o.getBoundingClientRect();return {w:Math.round(r.width),h:Math.round(r.height),txt:l?l.textContent:'',lh:l?Math.round(l.getBoundingClientRect().height):0};}""")
        if pg.query_selector('.dhin'): pg.locator('.r1:has(.dhin)').first.screenshot(path=f'{out}/dh239_{name}.png')
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False))
