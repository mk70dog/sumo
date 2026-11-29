# v226:幕下以下の顔が力士ごとにばらけるか。usage: python3 fc226.py 本体.html
import sys, json
from playwright.sync_api import sync_playwright
f = sys.argv[1]
JS = r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 const L=G.order.map(i=>G.R[i]).filter(r=>r&&!r.ret&&!r.fr&&r.d>=2&&!PIMG[r.n]);const S=new Set(L.map(genPic));
 const z=L.filter(inZB);const zs=new Set(z.map(genPic));
 return {n:L.length,kinds:S.size,zb:z.length,zbKinds:zs.size,pool:[FACE.zb.length,FACE.cm.length],allData:[...FACE.zb,...FACE.cm].every(x=>/^data:image\/jpeg;base64,/.test(x))};}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(500)
    R = pg.evaluate(JS)
    pg.evaluate("()=>{const r=own().find(x=>x.d>=3&&!PIMG[x.n]);showR(r.id);}"); pg.wait_for_timeout(300)
    pg.screenshot(path='/tmp/fc226.png')
    print(json.dumps({'R': R, 'errors': errs}, ensure_ascii=False))
