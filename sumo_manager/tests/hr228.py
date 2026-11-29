# v228:突っ張り・張り手の動きと、スタッフ・タニマチ・後援会長の絵。usage: python3 hr228.py 本体.html 写真の出し先
import sys, json
from playwright.sync_api import sync_playwright
f, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(); res = {}
    for name, (w, h) in {'ipad_l': (1180, 820), 'phone': (390, 844)}.items():
        pg = b.new_page(viewport={'width': w, 'height': h}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.goto('file://' + f); pg.wait_for_timeout(400)
        pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
          const o=own();const A=o[0],B=o[1];const bt={a:A.id,b:B.id,w:A.id,l:B.id,k:'突き出し',ev:[]};UI.dhO=[bt];dhOpen('o',0);}""")
        seen = set(); shots = 0
        for i in range(40):
            pg.wait_for_timeout(110)
            t = pg.evaluate("()=>[...document.querySelectorAll('#dhm .tg')].map(x=>x.textContent).join('|')")
            ell = pg.evaluate("()=>document.querySelectorAll('#dhm ellipse.h1').length")
            for x in t.split('|'):
                if x: seen.add(x)
            if ('張り手!' in t and shots < 2) or i in (8,):
                pg.screenshot(path='%s/hr228_%s_%d.png' % (out, name, i)); shots += 1
        pg.evaluate("""()=>{closeM();const P=spInit();P.kai=P.kai||mkKai();P.kai.job='老舗旅館の主人';P.tm=[{n:'山田 太郎',job:'IT企業 社長',cl:60,fut:2,enk:1,b:1},{n:'佐藤 花子',job:'料亭の女将',cl:55,fut:1,enk:0,b:1}];}""")
        sp = pg.evaluate("()=>{const x=spSides();return (x[0].match(/class=\"spi\"/g)||[]).length;}")
        ev = pg.evaluate("()=>{const e={k:'enkai',tn:'山田 太郎',rid:own()[0].id};return evHead(e,EVT.enkai).indexOf('evpi')>=0;}")
        mg = pg.evaluate("()=>!!piOfS({role:'sc',n:'田中 一郎'})")
        org = pg.evaluate("()=>orgHTML().indexOf('class=\"urp\"')>=0")
        pg.evaluate("()=>{openM('<div class=\"pn\">'+spSides()[0]+'</div>');}"); pg.wait_for_timeout(200)
        pg.screenshot(path='%s/hr228_%s_sp.png' % (out, name))
        res[name] = {'tags': sorted(seen), 'ellipse': ell, 'spImgs': sp, 'evImg': ev, 'mg': mg, 'org': org, 'errors': errs}
    print(json.dumps(res, ensure_ascii=False))
