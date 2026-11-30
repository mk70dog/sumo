# 東西の札から絵を消す見本 nc1〜nc3(ダルマさん「札の画像を消去 サンプル3」)
# usage: python3 tools/mkncsamples.py 本体(v250 以上).html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
H = "#fsov .wcc img,#fsov .wcc .noimg{display:none!important}"
CSS = {
 # 1 絵を消しただけ(今の黒い札のまま細くなる)
 1: H + "#fsov .wcc{width:auto!important;padding:8px 8px!important}",
 # 2 木の名札(白木に墨の字、上に東=赤・西=青の帯)
 2: H + """#fsov .wcc{width:auto!important;padding:0 10px 10px!important;background:linear-gradient(90deg,#e9d6b0,#f6ead0 45%,#e3cda3)!important;border:2px solid #6b4a24!important;border-radius:4px!important;box-shadow:0 4px 12px rgba(0,0,0,.6)!important;border-top-width:0!important}
 #fsov .wcc .tx{padding-top:0}#fsov .wcc .sd{border-radius:0 0 3px 3px!important;font-size:12px!important;padding:6px 3px!important}
 #fsov .wcc .nm{color:#1a1208!important;font-family:'Yu Mincho','Hiragino Mincho ProN',serif;font-weight:900;font-size:clamp(18px,2.4vw,30px)!important;text-shadow:none!important}
 #fsov .wcc .ln{color:#4a3a22!important}#fsov .wcc .ln b{color:#8a2b1a!important}""",
 # 3 細長い帯(黒地・金の縁、四股名を大きく、上から下まで)
 3: H + """#fsov .wcc{width:auto!important;top:11%!important;bottom:24%!important;padding:10px 7px!important;background:linear-gradient(180deg,rgba(10,6,3,.88),rgba(30,18,8,.88))!important;border:1px solid #c9a24a!important;outline:1px solid rgba(201,162,74,.4);outline-offset:3px}
 #fsov .wcc .tx{height:100%;align-items:center}#fsov .wcc .nm{font-size:clamp(20px,2.8vw,36px)!important;color:#f3d98a!important;letter-spacing:6px!important}""",
}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        pg = br.new_page(viewport={'width': 1133, 'height': 744}, device_scale_factor=2); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.evaluate("localStorage.clear()"); pg.reload()
        pg.evaluate("""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let g=0;while(G.phase!=='basho'&&g++<20){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
          for(let i=0;i<4;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);UI.bouts=advanceDay();}while(G.ev.length)resolveEv(G.ev[0].id,0);const c=cvScene();if(c)G.cvS=c.key;G.cvW=cvKey();
          UI.view='basho';render();bsGo('res');fsOpen('o',0);}""")
        pg.add_style_tag(content=CSS[v])
        pg.wait_for_timeout(1000); pg.evaluate("(()=>{const k=document.querySelector('#fsov .ito');if(k)k.click();})()"); pg.wait_for_timeout(2600)
        pg.screenshot(path=os.path.join(out, 'nc%d.png' % v)); print('nc%d' % v, errs[:2])
    br.close()
