# v219 の見本:今場所の目標(悩みごとで選ぶ)・目標とライバルの欄、本場所の見せ場の札と早送り、決断の出来事、1 年の章。iPad 横・スマホ、漆黒・金
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
INIT="""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let k=0;while(G.ev.length&&k++<60)resolveEv(G.ev[0].id,0);nextCycle();
 const h=me();h.rvT=[3,2,1];h.rvL={b:G.bnum-1,a:57,o:40,t:0,d:[1,0]};h.mokH=[{b:1,t:'a',ok:1,lv:'n'},{b:2,t:'b',ok:0,lv:'h'},{b:3,t:'c',ok:1,lv:'e'}];
 UI.view='home';render();setTimeout(()=>{try{closeM();}catch(e){}},300);return G.ev.map(e=>e.k);}"""
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,(w,h) in {'':(1133,744),'_phone':(390,844)}.items():
    pg=b.new_page(viewport={'width':w,'height':h});pe=[];pg.on('pageerror',lambda e:pe.append(str(e)))
    pg.goto('file://'+f);pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');window.alert=()=>{};window.confirm=()=>false;}");pg.goto('file://'+f)
    print(pg.evaluate(INIT));pg.wait_for_timeout(900);pg.evaluate('()=>{try{closeM();}catch(e){}const b=[...document.querySelectorAll("button")].find(x=>x.textContent.trim()==="あとで読む");if(b)b.click();}');pg.wait_for_timeout(400)
    pg.screenshot(path='samples/om219_home'+nm+'.png')
    pg.evaluate("()=>{const e=[...document.querySelectorAll('.ev,.pn')].find(x=>/今場所の目標/.test(x.textContent)&&/選びます/.test(x.textContent));if(e)e.scrollIntoView({block:'center'});}");pg.wait_for_timeout(300)
    pg.screenshot(path='samples/om219_mok'+nm+'.png')
    # 目標を選んで、場所へ
    pg.evaluate("()=>{const e=G.ev.find(x=>x.k==='mok');if(e)resolveEv(e.id,1);while(G.phase==='train')doWeek();UI.bouts=[];go('basho');omSkipD();}");pg.wait_for_timeout(900)
    pg.screenshot(path='samples/om219_basho'+nm+'.png')
    pg.evaluate("()=>{const e=[...document.querySelectorAll('.pn h2')].find(x=>/日目の取組/.test(x.textContent));if(e)e.scrollIntoView({block:'start'});fzAll();}");pg.wait_for_timeout(400)
    pg.screenshot(path='samples/om219_next'+nm+'.png')
    # 決断の出来事
    pg.evaluate("""()=>{stepAll();closeM();const r=own()[0];const yo=G.order.map(i=>G.R[i]).find(x=>x.t==='Y');G.ev.push(omEvId({k:'deg',rid:r.id,yo:yo.id}));UI.view='home';render();
      const e=[...document.querySelectorAll('.ev,.pn')].find(x=>/胸を借りる/.test(x.textContent));if(e)e.scrollIntoView({block:'center'});}""");pg.wait_for_timeout(500)
    pg.screenshot(path='samples/om219_deg'+nm+'.png')
    pg.evaluate("""()=>{const h=me();h.yrQ={yr:2027,ok:4,n:6,sek:0,nj:2,rv:{n:'高砂',t:[4,1,1]},kk:[31,58],mem:['2027年 春場所、花の海:初白星(押し出し、山田に)','2027年 名古屋場所、白鷹:今場所の目標「勝ち越させる」を果たす','2027年 九州場所、ライバルの高砂部屋に 3 場所続けて勝つ']};G.ev=[];render();}""");pg.wait_for_timeout(700)
    pg.screenshot(path='samples/om219_year'+nm+'.png');print(nm,pe[:3]);pg.close()
  b.close()
