# v236:設計を変えた直後は見立てだけ、稽古の週で数字が見えてくるか。usage: python3 mt236.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
JS = r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}
 const r=own().find(x=>x.d>=2)||own()[0];r.per='繊細';const t=()=>{const e=document.querySelector('#mbox .mtw1');return e?e.innerText.replace(/\s+/g,' ').slice(0,160):null;};
 UI.view='rikishi';render();showR(r.id);const o=[['はじめ',t()]];dsSet(r.id,'m','kiso');o.push(['変えた直後',t(),r.dsW]);
 for(let i=0;i<6&&G.phase==='train';i++){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();showR(r.id);o.push(['週'+(i+1),t(),r.dsW]);}
 return o;}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 1180, 'height': 820}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400)
    R = pg.evaluate(JS); print(json.dumps(R, ensure_ascii=False, indent=0))
    pg.evaluate("()=>{const r=own().find(x=>x.d>=2)||own()[0];dsSet(r.id,'m','butsu');showR(r.id);document.querySelector('#mbox .mtw1').scrollIntoView();}")
    pg.wait_for_timeout(200); pg.locator('#mbox .dsp').screenshot(path=out + '/mt236_now.png')
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False, indent=0))
