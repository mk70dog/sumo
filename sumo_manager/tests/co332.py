# v329:稽古タブの「部屋付き親方の担当」がはじめから開いているか、スタッフのカードで付きっきりを選べるか。usage: python3 co332.py 本体.html 出力フォルダ
import sys, json, os
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); R = {}
    for name, (w, h) in {'ipad_l': (1180, 820), 'phone': (390, 844)}.items():
        errs = []; pg = b.new_page(viewport={'width': w, 'height': h}); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.wait_for_timeout(400)
        pg.evaluate(r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;
         if(G.phase==='post'){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}go('keiko');document.querySelectorAll('.cvov').forEach(e=>e.remove());}""")
        pg.wait_for_timeout(300)
        r = {'keiko_open': pg.evaluate("()=>{const t=document.querySelector('table.cot');const d=t&&t.closest('details');return d?d.open:null}")}
        pg.evaluate("()=>{const t=document.querySelector('table.cot');t.scrollIntoView({block:'center'})}"); pg.wait_for_timeout(200); pg.screenshot(path=out + '/co332_keiko_' + name + '.png')
        pg.evaluate("()=>{go('staff');stTab('co');document.querySelectorAll('.cvov').forEach(e=>e.remove());}"); pg.wait_for_timeout(300)
        r['stco'] = pg.evaluate("document.querySelectorAll('.stco').length")
        pg.select_option('.stco select', 'one'); pg.wait_for_timeout(300)
        r['after'] = pg.evaluate("()=>({t:Object.values(G.coAs||{}).map(a=>a.t+':'+(G.R[a.r]||{}).n),sel:document.querySelectorAll('.stco select').length,tab:UI.stT})")
        pg.evaluate("()=>document.querySelector('.stco').scrollIntoView({block:'center'})"); pg.wait_for_timeout(200); pg.screenshot(path=out + '/co332_staff_' + name + '.png')
        r['wide'] = pg.evaluate("document.documentElement.scrollWidth"); r['errors'] = errs; R[name] = r; pg.close()
    print(json.dumps(R, ensure_ascii=False))
