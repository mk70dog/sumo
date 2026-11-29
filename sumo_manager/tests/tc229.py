# v229:立ち合い(加速・ぶちかまし・衝撃)を確かめる。usage: python3 tc229.py 本体.html 写真の出し先
import sys, json
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 390, 'height': 844}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400)
    pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();const o=own();
      UI.dhO=[{a:o[0].id,b:o[1].id,w:o[0].id,l:o[1].id,k:'寄り切り',ev:[]}];dhOpen('o',0);}""")
    dist = pg.evaluate("()=>{const pl=dhPlan('寄り切り',true,5,'a','b');return [0,.02,.04,.06,.08,.095,.1,.12,.14,.17].map(t=>{const r=dhAt(pl,t);return +(Math.hypot(r.W[0]-r.E[0],r.W[1]-r.E[1])/2).toFixed(3);});}")
    seen = {'tag': False, 'tcf': False, 'tcr': False}; shot = False
    for i in range(30):
        pg.wait_for_timeout(40)
        st = pg.evaluate("()=>({tag:[...document.querySelectorAll('#dhm .tg')].some(x=>x.textContent==='ぶちかまし!'),tcf:!!document.querySelector('#dhm .tcf'),tcr:!!document.querySelector('.dhw.tcr')})")
        for k in st:
            seen[k] = seen[k] or st[k]
        if st['tcf'] and not shot:
            pg.wait_for_timeout(120); pg.screenshot(path=out + '/tc229.png'); shot = True
    print(json.dumps({'dist': dist, 'seen': seen, 'errors': errs}, ensure_ascii=False))
