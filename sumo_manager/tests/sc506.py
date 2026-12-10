# v506 同じ画面を描き直してもスクロールが戻されない(絵の読みこみで一瞬ページが短くなるのをまねる)
import sys, json
from playwright.sync_api import sync_playwright
f=sys.argv[1];ok=True;res={}
CLAMP="()=>{const a=document.getElementById('app');a.style.display='none';void document.body.offsetHeight;setTimeout(()=>{a.style.display='';},120);}"
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,vw in [('ipad_l',(1180,820)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();newGameReal('立浪');go('rikishi');}");pg.wait_for_timeout(500)
        r={}
        pg.evaluate("()=>window.scrollTo(0,900)");pg.wait_for_timeout(100)
        pg.evaluate("()=>{render();}");pg.evaluate(CLAMP);pg.wait_for_timeout(700);r['keep']=pg.evaluate("Math.round(scrollY)")
        pg.evaluate("()=>window.scrollTo(0,900)");pg.wait_for_timeout(100)
        pg.evaluate("()=>{render();dispatchEvent(new Event('touchstart'));}");pg.evaluate(CLAMP);pg.wait_for_timeout(700);r['touch']=pg.evaluate("Math.round(scrollY)")
        pg.evaluate("()=>window.scrollTo(0,900)");pg.wait_for_timeout(100)
        pg.evaluate("()=>{go('banzuke');}");pg.wait_for_timeout(500);r['go']=pg.evaluate("Math.round(scrollY)")
        pg.evaluate("()=>{go('rikishi');}");pg.wait_for_timeout(300);pg.evaluate("()=>window.scrollTo(0,900)");pg.wait_for_timeout(100)
        pg.evaluate("()=>{render();const d=document.createElement('div');d.style.height='5px';const L=[...document.querySelectorAll('#app .pn')];const t=L.find(e=>e.getBoundingClientRect().top+scrollY<500)||L[0];t.before(d);d.scrollIntoView({block:'start'});}");pg.wait_for_timeout(600);r['siv']=pg.evaluate("Math.round(scrollY)")
        r['errs']=errs;res[name]=r
        ok&= abs(r['keep']-900)<=2 and r['touch']<900 and r['go']==0 and not errs
        pg.close()
print(json.dumps(res));print('OK' if ok else 'NG')
