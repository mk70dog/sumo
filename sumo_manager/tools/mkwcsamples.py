# ws2(観客席を横に広げる)の上に東西の力士の札を重ねる見本 wc1〜wc3(ダルマさん「ws2 重ねて左右に東西の力士の札を置く サンプル3」)
# usage: python3 tools/mkwssamples.py 本体(v243 以上).html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else 'samples'
os.makedirs(out, exist_ok=True)
CSS = """
#fsov .rkc{width:min(230px,19vw);align-self:center;background:linear-gradient(#2a1d14,#140d08);border:1px solid #a8823c;border-radius:10px;padding:10px;text-align:center;color:#f3e9d2}
#fsov .rkc img{width:100%;border-radius:6px;display:block;margin-bottom:6px}
#fsov .rkc .nm{font-size:24px;font-weight:800;writing-mode:horizontal-tb;color:#fff}#fsov .rkc.e .nm{color:#ffb0a0}#fsov .rkc.w .nm{color:#a8c8ff}
#fsov .rkc .sd{display:inline-block;font-size:13px;padding:1px 8px;border-radius:4px;margin-bottom:4px;color:#fff}#fsov .rkc.e .sd{background:#b0392b}#fsov .rkc.w .sd{background:#2b4f8a}
#fsov .rkc .ln{font-size:13px;line-height:1.6;color:#e8dcc0}#fsov .rkc .ln b{color:#e8c46a;font-size:16px}
#fsov .rkc .noimg{height:150px;border-radius:6px;background:repeating-linear-gradient(45deg,#3a2a1c,#3a2a1c 8px,#2e2116 8px,#2e2116 16px);display:flex;align-items:center;justify-content:center;font-size:40px;color:#a8823c;margin-bottom:6px}
#fsov.ws1 .mid{gap:14px}

#fsov .dhw{position:relative}
#fsov .wcc{position:absolute;top:50%;transform:translateY(-50%);width:16.5%;z-index:5;text-align:center;color:#f3e9d2;pointer-events:none}
#fsov .wcc.e{left:1.2%}#fsov .wcc.w{right:1.2%}
#fsov .wcc img{width:100%;display:block;border-radius:6px}
#fsov .wcc .noimg{aspect-ratio:3/4.4;border-radius:6px;background:repeating-linear-gradient(45deg,#3a2a1c,#3a2a1c 8px,#2e2116 8px,#2e2116 16px);display:flex;align-items:center;justify-content:center;font-size:44px;color:#a8823c}
#fsov .wcc .sd{display:inline-block;font-size:12px;padding:1px 8px;border-radius:4px;color:#fff;font-weight:700}#fsov .wcc.e .sd{background:#b0392b}#fsov .wcc.w .sd{background:#2b4f8a}
#fsov .wcc .nm{font-size:clamp(14px,2vw,24px);font-weight:800;color:#fff;line-height:1.2}
#fsov .wcc .ln{font-size:clamp(10px,1.15vw,13px);line-height:1.5;color:#e8dcc0}#fsov .wcc .ln b{color:#e8c46a;font-size:1.25em}
/* wc1:半透明の黒い札(絵+字) */
#fsov.wc1 .wcc{background:rgba(12,8,5,.78);border:1px solid #a8823c;border-radius:10px;padding:8px;box-shadow:0 4px 14px rgba(0,0,0,.6)}
#fsov.wc1 .wcc img,#fsov.wc1 .wcc .noimg{margin-bottom:6px}
/* wc2:絵を大きく、下に名前の帯 */
#fsov.wc2 .wcc{width:18%;border:2px solid #a8823c;border-radius:8px;overflow:hidden;box-shadow:0 4px 16px rgba(0,0,0,.7);background:#120c08}
#fsov.wc2 .wcc img,#fsov.wc2 .wcc .noimg{border-radius:0}
#fsov.wc2 .wcc .band{padding:5px 4px 6px}#fsov.wc2 .wcc.e .band{background:linear-gradient(#8a2a1f,#5a1a12)}#fsov.wc2 .wcc.w .band{background:linear-gradient(#24447a,#132a52)}
#fsov.wc2 .wcc .sd{display:none}
/* wc3:絵なし。名札(縦書きの大きな四股名) */
#fsov.wc3 .wcc{width:11%;background:linear-gradient(90deg,#efe2c2,#fbf3df 45%,#e9d8b0);border:3px solid #5a3a1a;border-radius:4px;padding:10px 4px;color:#1a140c;box-shadow:3px 6px 12px rgba(0,0,0,.6)}
#fsov.wc3 .wcc .nm{writing-mode:vertical-rl;margin:6px auto;font-size:clamp(22px,3.6vw,44px);font-family:"Hiragino Mincho ProN","Yu Mincho",serif;color:#1a140c;letter-spacing:4px}
#fsov.wc3 .wcc.e .nm{color:#8a1f14}#fsov.wc3 .wcc.w .nm{color:#132a52}
#fsov.wc3 .wcc .ln{color:#3a2d1e}#fsov.wc3 .wcc .ln b{color:#6b4e16}
"""
JS = r"""([v,CV])=>{const b=CUR&&CUR.b||(UI.dhO||[])[0];const sv=document.getElementById('fsv');const ov=document.getElementById('fsov');ov.classList.add('ws'+v);
 if(v===1){const p=dhPick(b);const card=(id,side)=>{const r=G.R[id];const im=typeof piOfR==='function'?piOfR(r):null;const rec=G.B&&G.B.rec[id]?G.B.rec[id]:{w:0,l:0};
   return '<div class="rkc '+(side==='東'?'e':'w')+'">'+(im?'<img src="'+im+'">':'<div class="noimg">'+esc(r.n.slice(0,1))+'</div>')+'<div class="sd">'+side+'</div><div class="nm">'+esc(r.n)+'</div><div class="ln">'+esc(r.rkS||'')+'<br>'+esc(G.heya[r.h].n)+'部屋・'+esc(r.from||r.pref||'')+'<br><b>'+rec.w+'勝'+rec.l+'敗</b></div></div>';};
   const m=ov.querySelector('.mid');m.insertAdjacentHTML('afterbegin',card(p.E.id,'東'));m.insertAdjacentHTML('beforeend',card(p.Wt.id,'西'));
   ov.querySelector('.dhw').style.setProperty('width','min(100%,calc((100vh - 215px)*1.175))','important');return 'ok';}
 /* 2・3:床(升席の模様)を左右に広げ、空いたところに観客を新しく並べる(写しの継ぎ目を出さない) */
 const NS='http://www.w3.org/2000/svg';const bg=sv.children[1],cr=sv.querySelector('g.crowd');const SW=53,K=v===2?4:5;const ext=SW*K;
 bg.setAttribute('x',-315-ext);bg.setAttribute('width',630+2*ext);
 const C=['#c9a24a','#6a3a3a','#2d4d7a','#ddd','#3a4a6a','#4a6a4a','#8a3a2a','#555','#b5452f','#7a6a9a'],Hc=['#2b2420','#1d1d1d','#3a2d22','#4a3a2a','#6b5a4a','#ccc'];
 let sd0=7;const rn=()=>{sd0=(sd0*1103515245+12345)>>>0;return (sd0>>>8)/16777216;};
 for(const side of [-1,1]){const x0=side<0?-315-ext+10:315+2,x1=side<0?-315-2:315+ext-10;
  for(let y=-258;y<=262;y+=16.4){for(let x=x0;x<=x1;x+=16.9){if(rn()<.08)continue;const g=document.createElementNS(NS,'g');g.setAttribute('class','fan');g.setAttribute('transform','translate('+(x+(rn()-.5)*2).toFixed(1)+','+(y+(rn()-.5)*2).toFixed(1)+')');
   g.innerHTML='<g style="animation-delay:-'+(rn()*.6).toFixed(2)+'s"><circle r="8.8" fill="'+C[(rn()*C.length)|0]+'" cy="3"></circle><circle r="6" fill="'+Hc[(rn()*Hc.length)|0]+'" cy="-2"></circle></g>';cr.appendChild(g);}}}
 const X=315+ext;const Y=v===3?232:268;sv.setAttribute('viewBox',(-X)+' '+(-Y)+' '+(2*X)+' '+(2*Y));const asp=(2*X)/(2*Y);
 ov.querySelector('.dhw').style.setProperty('width','min(100%,calc((100vh - 215px)*'+asp.toFixed(3)+'))','important');
 if(CV){ov.classList.add('wc'+CV);const p=dhPick(b);const dw=ov.querySelector('.dhw');
  const card=(id,side)=>{const r=G.R[id];const im=CV<3&&typeof piOfR==='function'?piOfR(r):null;const rec=G.B&&G.B.rec[id]?G.B.rec[id]:{w:0,l:0};
   const pic=CV<3?(im?'<img src="'+im+'">':'<div class="noimg">'+esc(r.n.slice(0,1))+'</div>'):'';
   const info='<div class="sd">'+side+'</div><div class="nm">'+esc(r.n)+'</div><div class="ln">'+esc(r.rkS||'')+'<br>'+esc(G.heya[r.h].n)+'<br><b>'+rec.w+'勝'+rec.l+'敗</b></div>';
   return '<div class="wcc '+(side==='東'?'e':'w')+'">'+pic+(CV===2?'<div class="band">'+info+'</div>':info)+'</div>';};
  dw.insertAdjacentHTML('beforeend',card(p.E.id,'東')+card(p.Wt.id,'西'));}
 return 'ok '+asp.toFixed(2);}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v in (1, 2, 3):
        for nm, (W, H) in {'': (1133, 744), '_phone': (390, 844)}.items():
            pg = br.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.evaluate("localStorage.clear()"); pg.reload()
            pg.evaluate("""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let g=0;while(G.phase!=='basho'&&g++<20){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
              for(let i=0;i<4;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);UI.bouts=advanceDay();}while(G.ev.length)resolveEv(G.ev[0].id,0);const c=cvScene();if(c)G.cvS=c.key;G.cvW=cvKey();
              UI.view='basho';applySkin('urushik');render();bsGo('res');fsOpen('o',0);}""")
            pg.wait_for_timeout(300); pg.add_style_tag(content=CSS)
            r = pg.evaluate(JS.replace('CUR&&CUR.b||', ''), [2, v])
            pg.wait_for_timeout(1000); pg.evaluate("(()=>{const k=document.querySelector('#fsov .skip');if(k)k.click();})()"); pg.wait_for_timeout(2600)
            name = 'wc%d%s' % (v, nm); pg.screenshot(path=os.path.join(out, name + '.png'))
            print(name, r, errs[:2], pg.evaluate("document.documentElement.scrollWidth>innerWidth"))
    br.close()
