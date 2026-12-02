# v328:明日の取組は今日の結果を見なくても見られ、成績だけ伏せるか。usage: python3 nx331.py 本体.html 出力フォルダ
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
    pg.evaluate("bsGo('nx')"); pg.wait_for_timeout(300)
    st = lambda: pg.evaluate("""()=>{const n=document.querySelector('.bsnote');const x=document.querySelector('[data-bs="nx"]');
      return {note:n?getComputedStyle(n).display:'none',filter:x?getComputedStyle(x).filter:'-',fzr:document.querySelectorAll('.fzr').length,
      txt:x?x.querySelector('.nxm').innerText.slice(0,80):''}}""")
    R = {'nx_before': st()}; pg.screenshot(path=out + '/nx331_before.png')
    pg.evaluate("bsGo('hs')"); pg.wait_for_timeout(200); R['hs_blur'] = pg.evaluate("getComputedStyle(document.querySelector('[data-bs=\"hs\"]')).filter")
    pg.evaluate("fzAll();bsGo('nx')"); pg.wait_for_timeout(300); R['nx_after'] = st(); pg.screenshot(path=out + '/nx331_after.png')
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False, indent=1))
