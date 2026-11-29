# v221 の見本:土俵で見る(懸賞旗・物言い・懸賞を受け取る・座布団)、結果の札、番付編成会議の日。iPad 横・スマホ、漆黒・金
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,(w,h) in {'':(1133,744),'_phone':(390,844)}.items():
    pg=b.new_page(viewport={'width':w,'height':h});pe=[];pg.on('pageerror',lambda e:pe.append(str(e)))
    pg.goto('file://'+f);pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');window.alert=()=>{};window.confirm=()=>false;}");pg.goto('file://'+f)
    pg.evaluate("""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let k=0;while(G.ev.length&&k++<60)resolveEv(G.ev[0].id,0);nextCycle();while(G.phase==='train')doWeek();UI.bouts=[];go('basho');stepDay();go('basho');
      const b=UI.bouts.find(x=>x.ksn&&(G.R[x.w].h===ME()||G.R[x.l].h===ME()))||UI.bouts.find(x=>x.ksn);b.mono='s';b.zab=1;UI.dhO=[b];dhOpen('o',0);}""")
    pg.wait_for_timeout(1500);pg.screenshot(path='samples/cm221_ksf'+nm+'.png')
    pg.wait_for_timeout(4200);pg.screenshot(path='samples/cm221_mono'+nm+'.png')
    pg.wait_for_timeout(2700);pg.screenshot(path='samples/cm221_mono2'+nm+'.png')
    pg.wait_for_timeout(1400);pg.screenshot(path='samples/cm221_zab'+nm+'.png')
    pg.wait_for_timeout(1500);pg.screenshot(path='samples/cm221_ksg'+nm+'.png')
    pg.evaluate("()=>{closeM();fzAll();const e=[...document.querySelectorAll('.pn h2')].find(x=>/日目の結果/.test(x.textContent));if(e)e.scrollIntoView({block:'start'});}");pg.wait_for_timeout(400)
    pg.screenshot(path='samples/cm221_res'+nm+'.png')
    # 番付編成会議
    pg.evaluate("""()=>{stepAll();closeM();UI.fzEnd=0;let k=0;while(G.ev.length&&k++<60)resolveEv(G.ev[0].id,0);
      const r=own().find(x=>x.d===2)||own()[0];const c=G.lastB.rec[r.id]||{};if(G.lastB.rec[r.id]){G.lastB.rec[r.id].w=5;G.lastB.rec[r.id].l=2;G.lastB.rec[r.id].ab=0;}
      UI.view='home';render();doNext();}""");pg.wait_for_timeout(1200)
    pg.screenshot(path='samples/cm221_wait'+nm+'.png')
    pg.wait_for_timeout(2600)
    pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='あとで読む');if(b)b.click();}");pg.wait_for_timeout(600)
    pg.screenshot(path='samples/cm221_bk'+nm+'.png');print(nm,pe[:3]);pg.close()
  b.close()
