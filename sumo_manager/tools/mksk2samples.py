# スキンを「漆黒・金」「漆黒・銀」の 2 つにする見本 sk2_kin / sk2_gin(ダルマさん「スキン 漆黒 金 漆黒 銀 2種類にする デフォルト 黒きん」)
# usage: python3 tools/mksk2samples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f=os.path.abspath(sys.argv[1]); out=sys.argv[2] if len(sys.argv)>2 else 'samples'
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,n in (('urushik','kin'),('urushig','gin')):
        pg=b.new_page(viewport={'width':1180,'height':820});pg.goto('file://'+f);pg.wait_for_timeout(1200)
        pg.evaluate("(k)=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);applySkin(k);UI.view='home';render();[...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}",k)
        pg.wait_for_timeout(400);pg.screenshot(path=f'{out}/sk2_{n}.png')
    print('ok')
