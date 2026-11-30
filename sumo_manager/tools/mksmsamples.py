# v244 の東西の札を小さくする見本 sm1〜sm3(ダルマさん「札を小さくする サンプル3」)
# usage: python3 tools/mksmsamples.py 本体(v244 以上).html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
CSS = {
 1: """#fsov .wcc{width:12%!important;padding:5px!important}#fsov .wcc .nm{font-size:clamp(12px,1.5vw,18px)!important}#fsov .wcc .ln{font-size:clamp(9px,.95vw,11px)!important}#fsov .wcc img,#fsov .wcc .noimg{margin-bottom:4px!important}""",
 2: """#fsov .wcc{width:9.5%!important;padding:4px!important;top:auto!important;bottom:12%!important;transform:none!important}#fsov .wcc .nm{font-size:clamp(11px,1.3vw,15px)!important}#fsov .wcc .ln .r1,#fsov .wcc .ln br{display:none}#fsov .wcc .ln{font-size:clamp(10px,1.1vw,13px)!important}#fsov .wcc .sd{font-size:10px!important;padding:0 5px!important}#fsov .wcc img,#fsov .wcc .noimg{margin-bottom:3px!important}""",
 3: """#fsov .wcc{width:13%!important;padding:5px 6px!important;top:11%!important;transform:none!important;display:flex;gap:6px;align-items:center;text-align:left!important}#fsov .wcc img,#fsov .wcc .noimg{width:38%!important;margin:0!important;flex:none}#fsov .wcc .noimg{font-size:22px!important}#fsov .wcc .tx{flex:1;min-width:0}#fsov .wcc .nm{font-size:clamp(11px,1.35vw,16px)!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#fsov .wcc .ln{font-size:clamp(9px,.95vw,11px)!important}#fsov .wcc .sd{font-size:10px!important;padding:0 5px!important}""",
}
JS = r"""(v)=>{document.querySelectorAll('#fsov .wcc').forEach(c=>{const ln=c.querySelector('.ln');if(!ln)return;
  if(v===2){const p=ln.innerHTML.split('<br>');ln.innerHTML='<span class="r1">'+p[0]+'</span>'+(p[2]||'');}
  if(v===3){const pic=c.querySelector('img,.noimg');const tx=document.createElement('div');tx.className='tx';[...c.children].filter(e=>e!==pic).forEach(e=>tx.appendChild(e));c.appendChild(tx);const p=ln.innerHTML.split('<br>');ln.innerHTML=p[0]+'<br>'+(p[2]||'');}});return document.querySelectorAll('#fsov .wcc').length;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        pg = br.new_page(viewport={'width': 1133, 'height': 744}, device_scale_factor=2); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + f); pg.evaluate("localStorage.clear()"); pg.reload()
        pg.evaluate("""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let g=0;while(G.phase!=='basho'&&g++<20){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
          for(let i=0;i<4;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);UI.bouts=advanceDay();}while(G.ev.length)resolveEv(G.ev[0].id,0);const c=cvScene();if(c)G.cvS=c.key;G.cvW=cvKey();
          UI.view='basho';applySkin('urushik');render();bsGo('res');fsOpen('o',0);}""")
        pg.add_style_tag(content=CSS[v]); n = pg.evaluate(JS, v)
        pg.wait_for_timeout(1000); pg.evaluate("(()=>{const k=document.querySelector('#fsov .skip');if(k)k.click();})()"); pg.wait_for_timeout(2600)
        pg.screenshot(path=os.path.join(out, 'sm%d.png' % v)); print('sm%d' % v, n, errs[:2])
    br.close()
