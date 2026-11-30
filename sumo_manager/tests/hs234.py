# v234 取組板・星取表の確認と、間の日の休場(押した休場)で取組が消えないか。usage: python3 hs234.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
SET = r"""()=>{localStorage.clear();localStorage.setItem('sumoFz','0');newGameReal('高田川');UI.title=false;UI.start=null;
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}
 for(let d=0;d<6;d++)advanceDay();
 // 6 日目のあとに部屋の関取以外の幕内力士を休場させる(間の日の休場)
 const k=divIds(0).find(id=>!G.B.rec[id].ky&&G.R[id].h!==ME());goKyujo(G.R[k],G.B.day);window._k=k;
 for(let d=0;d<5;d++)advanceDay();UI.view='basho';render();document.querySelectorAll('.cvov').forEach(e=>e.remove());
 const B=G.B;const H=[];[0,1].forEach(dv=>divIds(dv).forEach(id=>{B.rec[id].res.slice(0,B.day).forEach((x,i)=>{if(!x)H.push([G.R[id].n,i+1]);});}));
 return {day:B.day,holes:H,kres:B.rec[k].res.slice(0,11).map(x=>x&&x.r).join('')};}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []; R = {}
    for name, vw in [('ipad', (1180, 820)), ('phone', (390, 844))]:
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(400)
        R[name] = pg.evaluate(SET); pg.wait_for_timeout(200)
        pg.evaluate("typeof bsGo==='function'&&bsGo('hs')"); pg.locator('#hsP').scroll_into_view_if_needed(); pg.wait_for_timeout(200)
        R[name+'_cols'] = pg.evaluate("document.querySelectorAll('#hsP .hsb .col').length")
        pg.locator('#hsP').screenshot(path=f'{out}/hs234_board_{name}.png')
        pg.click('#hsP .hsdays b:nth-child(3)'); R[name+'_day3'] = pg.evaluate("document.querySelector('#hsP .hsdays b.on').textContent")
        pg.click('#hsP .hsbig b:nth-child(2)'); pg.wait_for_timeout(150)
        R[name+'_rows'] = pg.evaluate("document.querySelectorAll('#hsP .hsn .row').length")
        pg.locator('#hsP').screenshot(path=f'{out}/hs234_news_{name}.png')
        if name == 'phone':
            pg.click('#hsP .hsside b:nth-child(2)'); R['phone_west'] = pg.evaluate("getComputedStyle(document.querySelector('#hsP .sd.w')).display")
        pg.click("#hsP .hstab b:has-text('幕下以下')"); R[name+'_low'] = pg.evaluate("document.querySelectorAll('#hsP .hsn .row').length")
        R[name+'_ovf'] = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False))
