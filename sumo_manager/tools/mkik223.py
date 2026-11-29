# v223 の見本:育て方の設計(愛弟子)、育成ノート、設計の通信簿、突き抜けた、四股名を付ける。iPad 横・スマホ、漆黒・金
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
SET="""()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;let k=0;while(G.ev.length&&k++<60)resolveEv(G.ev[0].id,0);
 for(let b=0;b<3;b++){if(G.phase==='post'){let n=0;while(G.ev.length&&n++<60)resolveEv(G.ev[0].id,0);nextCycle();}while(G.phase==='train')doWeek();while(G.phase==='basho')advanceDay();}
 let n=0;while(G.ev.length&&n++<60)resolveEv(G.ev[0].id,0);nextCycle();
 const r=own().filter(x=>x.age<=23).sort((a,b)=>a.w-b.w)[0]||own()[0];r.per='繊細';r.ds={m:'butsu'};r.tac=Object.assign({ta:'真',kumi:'任'},r.tac||{});G.oshi=[r.id];
 const h=me();h.law=Object.assign(h.law||{},{makezu:2,hikui:2,chusotsu:1,karui:1});h.lawB={makezu:{b:G.bnum-1,r:r.n},hikui:{b:G.bnum-2,r:'義ノ富士'}};
 doWeek();UI.sample=r.id;return r.n;}"""
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,(w,h) in {'':(1133,744),'_phone':(390,844)}.items():
    pg=b.new_page(viewport={'width':w,'height':h});pe=[];pg.on('pageerror',lambda e:pe.append(str(e)))
    pg.goto('file://'+f);pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');}");pg.goto('file://'+f)
    print(pg.evaluate(SET))
    pg.evaluate("()=>{showR(UI.sample);}");pg.wait_for_timeout(600)
    pg.evaluate("()=>{const e=document.querySelector('.dsp');if(e)e.scrollIntoView({block:'start'});}");pg.wait_for_timeout(300)
    pg.screenshot(path='samples/ik223_ds'+nm+'.png')
    pg.evaluate("()=>{closeM();UI.view='keiko';UI.ntOpen=1;render();window.scrollTo(0,0);const e=document.querySelector('.ntp');if(e)e.scrollIntoView({block:'start'});}");pg.wait_for_timeout(500)
    pg.screenshot(path='samples/ik223_note'+nm+'.png')
    pg.evaluate("""()=>{const r=G.R[UI.sample];me().rpQ=[{id:r.id,n:r.n,d:.14,f:1.21,good:['負けず嫌いは、ぶつかりで鍛えるほど伸びる',null],bad:[]},{id:0,n:'嵐富士',d:.02,f:.96,good:[],bad:[null]}];UI.view='home';render();}""");pg.wait_for_timeout(900)
    pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='あとで読む');if(b)b.click();}");pg.wait_for_timeout(300)
    pg.screenshot(path='samples/ik223_rp'+nm+'.png')
    pg.evaluate("()=>{closeM();me().kakQ=[UI.sample];render();}");pg.wait_for_timeout(700);pg.screenshot(path='samples/ik223_kak'+nm+'.png')
    pg.evaluate("()=>{closeM();const r=own().find(x=>x.d>=4)||own()[0];UI.nmQ=[r.id];r.real='山田 太郎';r.kind='中学';render();}");pg.wait_for_timeout(900);pg.screenshot(path='samples/ik223_name'+nm+'.png')
    print(nm,pe[:3]);pg.close()
  b.close()
