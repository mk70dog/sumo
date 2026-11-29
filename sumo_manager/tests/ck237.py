# v237:新弟子のチェック。usage: python3 ck237.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []; R = {}
    for name, vw in [('ipad', (1180, 820)), ('phone', (390, 844))]:
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(400)
        R[name] = pg.evaluate(r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;go('scout');document.querySelectorAll('.cvov').forEach(e=>e.remove());
         const nm=()=>[...document.querySelectorAll('.cards.sc .card .nm')].map(e=>e.textContent);const a=nm();
         const b2=document.querySelectorAll('.cards.sc .ckb')[2];b2.click();const b=nm();ckOnly(1);const c=nm();ckOnly(0);
         return {n:a.length,before:a,afterTop:b[0],third:a[2],only:c,btn:document.querySelector('.cards.sc .ckb.on')&&document.querySelector('.cards.sc .ckb.on').textContent};}""")
        pg.screenshot(path=f'{out}/ck237_{name}.png')
        R[name+'_ovf'] = pg.evaluate("document.documentElement.scrollWidth-innerWidth")
    # 知らせ:何週か進める
    R['news'] = pg.evaluate(r"""()=>{G.pros.forEach(p=>{p.ck=1;p.ckR=p.riv||0;});const L0=G.log.length;let k=0;
      for(let i=0;i<30;i++){if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}else if(G.phase==='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}else{advanceDay();}}
      return G.log.filter(t=>/チェックしていた候補/.test(t)).slice(0,6);}""")
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False, indent=0))
