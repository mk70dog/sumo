# v225:外国出身の力士の絵(ざんばら → ちょんまげ → 白いまわし)と「初めての髷」の場面。usage: python3 fc225.py 本体.html
import sys, json
from playwright.sync_api import sync_playwright
f = sys.argv[1]
JS = r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();scInit();
 const R={};const r=own().find(x=>x.d>=3);r.fr=true;r.home='ジョージア';r.join=G.bnum;r.joinReal=0;r.d=4;r.zbOn=0;r.sc2=0;
 R.z=genPic(r)===FACE.frz[2];scScan();G.bnum+=12;R.c=genPic(r)===FACE.fr[2];scScan();R.q=(UI.scQ||[]).map(x=>x.k+':'+(x.id===r.id)).join(',');
 r.d=1;R.s=genPic(r)===FACE.frs[2];r.home='モンゴル';r.wT=140;R.m=genPic(r)===FACE.frs[0];
 r.fr=false;r.d=4;R.jp=genPic(r)===FACE.cm[r.id%4];return R;}"""
with sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + f); pg.wait_for_timeout(400)
    print(json.dumps({'R': pg.evaluate(JS), 'errors': errs}, ensure_ascii=False))
