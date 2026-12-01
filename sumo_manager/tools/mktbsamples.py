# 上の帯(ツールバー)とタブの列(タスクバー)をメインメニューの色にする見本 tb1〜tb3(ダルマさん「ツールバー タスクバー の色をメインメニューの色と同じ色にする サンプル」)
# メインメニューの色:こげ茶のグラデーション #1a1612→#2b2119、金の字 #f0c75e、題字の金のグラデーション #fff3c4→#e2b54a→#a5741e(字体 Dela)
# usage: python3 tools/mktbsamples.py 本体(v257 以上).html 出力フォルダ [skin]
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'; skin = sys.argv[3] if len(sys.argv) > 3 else 'urushik'
BR = "linear-gradient(#1a1612,#241c16)"
BAND = "box-shadow:0 0 0 100vmax #241c16!important;clip-path:inset(-10px -100vmax 0 -100vmax)!important;"
GOLD = "linear-gradient(#fff3c4,#e2b54a 55%,#a5741e)"
CSS = {
 1: f"""body #hdr{{background:{BR}!important;color:#f3e9d2!important;border-bottom:1px solid #4a3a28!important}}
 body #nav{{background:#241c16!important;padding:6px 0 8px!important;margin:0 0 10px!important;{BAND}}}
 body #nav button{{background:linear-gradient(#2b2119,#1f1813)!important;border:1px solid #4a3a28!important;color:#e8dcc0!important;box-shadow:none!important}}
 body #nav button.on{{background:linear-gradient(#3a2c1f,#2b2119)!important;border-color:#f0c75e!important;color:#f0c75e!important;border-bottom:3px solid #f0c75e!important}}
 body #hdr .stat b{{color:#f0c75e!important}}""",
 2: f"""body #hdr{{background:{BR}!important;color:#f3e9d2!important;border-bottom:2px solid #a5741e!important}}
 body #hdr .title{{font-family:Dela,sans-serif!important;background:{GOLD}!important;-webkit-background-clip:text!important;background-clip:text!important;-webkit-text-fill-color:transparent!important}}body #hdr .title small{{font-family:'Hiragino Mincho ProN','Yu Mincho',serif!important;-webkit-text-fill-color:#cdbb95!important}}
 body #nav{{background:#241c16!important;padding:6px 0 8px!important;margin:0 0 10px!important;{BAND}border-bottom:2px solid #a5741e!important}}
 body #nav button{{background:linear-gradient(#2b2119,#1f1813)!important;border:1px solid #6b5530!important;color:#e8dcc0!important;box-shadow:none!important}}
 body #nav button.on{{background:{GOLD}!important;border-color:#e2b54a!important;color:#1a140c!important;font-weight:700!important}}
 body #hdr .stat b{{color:#f0c75e!important}}""",
 3: f"""body #hdr{{background:{BR}!important;color:#f3e9d2!important;border-bottom:0!important}}
 body #nav{{background:#241c16!important;padding:0!important;margin:0 0 10px!important;{BAND}gap:0!important;border-bottom:1px solid #a5741e!important}}
 body #nav button{{background:transparent!important;border:0!important;border-right:1px solid #4a3a28!important;border-radius:0!important;color:#cdbb95!important;box-shadow:none!important;padding-top:9px!important;padding-bottom:9px!important}}
 body #nav button.on{{background:transparent!important;color:#f0c75e!important;box-shadow:inset 0 -3px 0 #f0c75e!important;font-weight:700!important}}
 body #hdr .stat b{{color:#f0c75e!important}}""",
}
SETUP = """(sk)=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);UI.view='home';try{applySkin(sk);}catch(e){}render();
 [...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300)e.remove();});}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (0, 1, 2, 3):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844)), ('ipad', (1180, 820)), ('ipadv', (820, 1180))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1000); pg.evaluate(SETUP, skin)
            if v: pg.add_style_tag(content=CSS[v])
            pg.wait_for_timeout(300)
            h = pg.evaluate("()=>{const n=document.getElementById('nav');return Math.ceil(n.getBoundingClientRect().bottom)+120;}")
            if nm in ('ipad', 'ipadv'): pg.screenshot(path=os.path.join(out, 'tb%d_%s.png' % (v, nm)))  # 画面全体
            else: pg.screenshot(path=os.path.join(out, 'tb%d%s.png' % (v, '' if nm == 'pad' else '_phone')), clip={'x': 0, 'y': 0, 'width': vp[0], 'height': min(vp[1], h)})
            print('tb%d' % v, nm, errs[:2]); pg.close()
    br.close()
