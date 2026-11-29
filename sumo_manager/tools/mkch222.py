# v222 の見本:スタート画面の「挑戦」、挑戦を選ぶまど、部屋の画面の挑戦の行、達成のまど、力士の画面の「部屋の中の人間関係」。iPad 横・スマホ、漆黒・金
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,(w,h) in {'':(1133,744),'_phone':(390,844)}.items():
    pg=b.new_page(viewport={'width':w,'height':h});pe=[];pg.on('pageerror',lambda e:pe.append(str(e)))
    pg.goto('file://'+f);pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');localStorage.setItem('sumoChal',JSON.stringify({tiny:{s:2,b:22}}));}");pg.goto('file://'+f);pg.wait_for_timeout(500)
    pg.screenshot(path='samples/ch222_top'+nm+'.png')
    pg.evaluate("chalOpen()");pg.wait_for_timeout(400);pg.screenshot(path='samples/ch222_list'+nm+'.png')
    pg.evaluate("chalGo('tiny')");pg.wait_for_timeout(900);pg.evaluate("()=>{closeM();const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='あとで読む');if(b)b.click();}");pg.wait_for_timeout(300)
    pg.evaluate("()=>{let k=0;while(G.ev.length&&k++<60)resolveEv(G.ev[0].id,0);nextCycle();UI.view='home';render();setTimeout(()=>{try{closeM()}catch(e){};const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='あとで読む');if(b)b.click();},300);}");pg.wait_for_timeout(900)
    pg.screenshot(path='samples/ch222_home'+nm+'.png')
    pg.evaluate("()=>{UI.chQ={ok:1,t:'小さな部屋から関取を',s:3,u:16};render();}");pg.wait_for_timeout(600);pg.screenshot(path='samples/ch222_done'+nm+'.png')
    pg.evaluate("""()=>{closeM();const o=own();const a=o[0],c=o[1];me().kyo=[{a:a.id,b:c.id,k:'kz',b0:G.bnum,ap:1}];c.tkS=a.id;c.tkN=26;showR(a.id);}""");pg.wait_for_timeout(500)
    pg.evaluate("()=>{const e=document.querySelector('.kyor');if(e)e.scrollIntoView({block:'center'});}");pg.wait_for_timeout(300)
    pg.screenshot(path='samples/ch222_kyo'+nm+'.png');print(nm,pe[:3]);pg.close()
  b.close()
