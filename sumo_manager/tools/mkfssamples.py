# 取組の再生を全画面のポップアップで(ダルマさん「取り組み動画再生はポップアップで全画面で表示 サンプル」)見本 fs1〜fs3
# usage: python3 tools/mkfssamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
os.makedirs(out, exist_ok=True)
CSS = """
#fsov{position:fixed;inset:0;z-index:9999;background:radial-gradient(ellipse at 50% 40%,#2a1d14 0%,#0b0806 75%);color:#f3e9d2;display:flex;flex-direction:column}
#fsov .top{display:flex;align-items:center;gap:10px;padding:8px 14px;border-bottom:1px solid rgba(168,130,60,.5);font-size:15px}
#fsov .top b{font-size:18px;color:#e8c46a}#fsov .top .x{margin-left:auto;border:1px solid #a8823c;color:#e8c46a;background:none;border-radius:8px;padding:6px 14px;font-size:15px}
#fsov .mid{flex:1;min-height:0;display:flex;gap:12px;padding:8px 12px}
#fsov .stage{flex:1;min-width:0;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
#fsov .stage .dhbox{display:flex!important;justify-content:center;width:100%}#fsov .stage .dhbox>div:first-child{width:100%;display:flex;justify-content:center}
#fsov .stage .dhw{width:min(100%,calc((100vh - 200px)*1.175))!important;max-width:none!important}#fsov .stage svg{width:100%!important;height:auto!important}
#fsov.v2 .stage .dhw{width:min(100%,calc((100vh - 120px)*1.175))!important}#fsov.v3 .stage .dhw{width:min(100%,calc((100vh - 150px)*1.175))!important}
#fsov .bdw .dbb{margin:0 auto}
#fsov.v1 .bdw{zoom:.6}#fsov.v1 .stage .dhw{width:min(100%,calc((100vh - 400px)*1.175))!important}#fsov.v1 .mid{gap:4px}
@media (max-width:760px){#fsov.v1 .bdw{zoom:.5}#fsov.v1 .stage .dhw{width:100%!important}#fsov .stage .dhw{width:100%!important}}
#fsov .dhph{display:none}
#fsov .side{width:300px;display:flex;flex-direction:column;gap:8px;min-height:0}
#fsov .side .dhph{display:block;flex:1;overflow:auto;background:rgba(0,0,0,.35);border:1px solid rgba(168,130,60,.35);border-radius:8px;padding:8px 10px 8px 26px;margin:0;font-size:14px;line-height:1.6;color:#f3e9d2}
#fsov .bot{display:flex;gap:10px;justify-content:center;padding:8px;border-top:1px solid rgba(168,130,60,.35)}
#fsov .bot button{background:#120c08;border:1px solid #a8823c;color:#e8c46a;border-radius:10px;padding:9px 18px;font-size:16px}
#fsov .cap{position:absolute;left:50%;transform:translateX(-50%);bottom:110px;max-width:86%;background:rgba(0,0,0,.72);border-left:4px solid #c0392b;padding:8px 14px;font-size:18px;line-height:1.5;color:#fff;border-radius:4px}
#fsov .bdw{width:100%}
@media (max-width:760px){#fsov .mid{flex-direction:column}#fsov .side{width:auto;height:30%}#fsov .stage svg{height:auto!important;width:100%!important}}
"""
JS = r"""(v)=>{const cb=document.getElementById('cvbub');if(cb)cb.remove();
 const b=(UI.dhO||[])[0]||(UI.dhT||[])[0]||(UI.bouts||[]).find(x=>x.nar&&x.ev);if(!b)return 'no bout';const p=dhPick(b);
 const ttl='<b>'+esc(p.E.n)+'</b> 対 <b>'+esc(p.Wt.n)+'</b><span style="opacity:.7;font-size:13px">'+(G.B.day+1)+'日目・幕内</span>';
 let h='<div id="fsov" class="v'+v+'"><div class="top">'+ttl+'<button class="x">× 閉じる</button></div>';
 const stage='<div class="stage">'+dhHTML('fs',b,1)+'</div>';
 if(v===1){h+='<div class="mid" style="flex-direction:column"><div id="fsbd" class="hsw dbd bdw"></div>'+stage+'</div><div class="bot"><button>◀ 前の一番</button><button>もう一度見る</button><button>次の一番 ▶</button></div>';}
 else if(v===2){h+='<div class="mid"><div class="stage">'+dhHTML('fs',b,0)+'</div><div class="side"><div id="fsbd" class="hsw dbd bdw"></div><ol class="dhph" id="fsph"></ol><div class="bot" style="border:0;flex-wrap:wrap"><button>もう一度</button><button>次の一番 ▶</button></div></div></div>';}
 else {h+='<div class="mid">'+stage+'</div><div class="cap" id="fscap">立ち合い、鋭く当たって右を差しました</div><div class="bot"><button>もう一度見る</button><button>次の一番 ▶</button></div>';}
 h+='</div>';document.body.insertAdjacentHTML('beforeend',h);
 try{dhRun('fs',b);}catch(e){return 'run err '+e;}
 return 'ok';}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        for nm, (W, H) in {'': (1133, 744), '_phone': (390, 844)}.items():
            pg = br.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.evaluate("localStorage.clear()"); pg.reload()
            pg.evaluate("""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let g=0;while(G.phase!=='basho'&&g++<20){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
              for(let i=0;i<4;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);UI.bouts=advanceDay();}while(G.ev.length)resolveEv(G.ev[0].id,0);const c=cvScene();if(c)G.cvS=c.key;G.cvW=cvKey();
              UI.view='basho';applySkin('urushik');render();if(typeof bsGo==='function')bsGo('res');}""")
            pg.wait_for_timeout(500); pg.add_style_tag(content=CSS)
            r = pg.evaluate(JS, v); pg.wait_for_timeout(1200);pg.evaluate("(()=>{const k=document.querySelector('#fsov .skip');if(k)k.click();})()");pg.wait_for_timeout(2300)
            name = 'fs%d%s' % (v, nm); pg.screenshot(path=os.path.join(out, name + '.png'))
            print(name, r, errs[:2], pg.evaluate("document.documentElement.scrollWidth>innerWidth"))
    br.close()
