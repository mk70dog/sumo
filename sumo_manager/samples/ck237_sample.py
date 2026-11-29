import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
JS=r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;UI.view='scout';render();
 document.querySelectorAll('.cvov').forEach(e=>e.remove());
 const W=document.querySelector('.cards.sc');const cards=[...W.querySelectorAll('.card')];const on=new Set([1,3]);
 cards.forEach((c,i)=>{c.style.position='relative';c.insertAdjacentHTML('afterbegin','<button class="ckb'+(on.has(i)?' on':'')+'">'+(on.has(i)?'✓ チェック中':'☐ チェック')+'</button>');if(on.has(i))c.classList.add('ckd');});
 [...on].reverse().forEach(i=>W.prepend(cards[i]));
 W.insertAdjacentHTML('beforebegin','<div class="ckbar"><b class="on">すべて '+cards.length+'</b><b>✓ チェックだけ 2</b><span class="mute" style="font-size:12px">チェックした候補は上に並び、よその部屋が動いたら知らせます</span></div>');
 document.head.insertAdjacentHTML('beforeend','<style>.ckb{position:absolute;top:6px;right:6px;z-index:2;font-size:12px;padding:3px 9px;border-radius:12px;border:1px solid #c9a24a;background:#fff;color:#7a5a10;font-weight:700}.ckb.on{background:#c9a24a;color:#fff}.card.ckd{box-shadow:0 0 0 3px #c9a24a inset}.ckbar{display:flex;gap:6px;align-items:center;margin:6px 0 8px;flex-wrap:wrap}.ckbar b{padding:4px 12px;border:1px solid #cdbf9f;border-radius:14px;background:#fff;font-size:13px}.ckbar b.on{background:#7a1f1f;color:#fff;border-color:#7a1f1f}</style>');
 document.querySelector('.ckbar').scrollIntoView();return cards.length;}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,820)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);print(pg.evaluate(JS));pg.wait_for_timeout(300)
        pg.screenshot(path=f'/home/claude/ck/ck237_{name}.png')
    print(errs)
