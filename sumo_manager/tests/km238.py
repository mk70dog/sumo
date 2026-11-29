# v238:四股名の改名届。usage: python3 km238.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []; R = {}
    for name, vw in [('ipad', (1180, 820)), ('phone', (390, 844))]:
        pg = b.new_page(viewport={'width': vw[0], 'height': vw[1]}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(400)
        R[name] = pg.evaluate(r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
          const r=own().find(x=>x.d<=1&&x.real)||own()[0];const old=r.n;const o={old};showR(r.id);o.btn=!!document.querySelector('#mbox .kmrow button');
          kmOpen(r.id);kmPut(G.R[own().find(x=>x.id!==r.id).id].n);o.dup=document.getElementById('kmE').textContent;
          kmPut('abc');o.bad=document.getElementById('kmE').textContent;kmPut('新嵐山');o.ok=document.getElementById('kmE').textContent;
          kmGo(r.id);o.pend=document.querySelector('#mbox .kmp')&&document.querySelector('#mbox .kmp').textContent;o.nameNow=r.n;
          return o;}""")
        pg.locator('#mbox').screenshot(path=f'{out}/km238_win_{name}.png')
    R['apply'] = pg.evaluate(r"""()=>{const r=own().find(x=>x.kmP);const id=r.id;let n=0;
      while(r.kmP&&n++<60){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='post')nextCycle();else if(G.phase==='train')doWeek();else advanceDay();}
      UI.view='banzuke';UI.div=G.R[id].d;render();const t=[...document.querySelectorAll('.kmold')].map(e=>e.parentElement.textContent);
      showR(id);return {n:G.R[id].n,old:G.R[id].oldN,kmB:G.R[id].kmB,bnum:G.bnum,bz:t.slice(0,2),win:document.querySelector('#mbox .kmo')&&document.querySelector('#mbox .kmo').textContent,news:G.log.filter(x=>/改名/.test(x)).slice(0,3)};}""")
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False, indent=0))
