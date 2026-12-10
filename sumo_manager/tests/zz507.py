# v507 使っていないとき・裏にいるときに CSS の動きを止め、触ると戻す
import sys, json
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':944,'height':656});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.add_init_script("window.zzMs=6000")
    pg.goto('file://'+f);pg.wait_for_timeout(1500)
    pg.evaluate("()=>{localStorage.clear();newGameReal('立浪');UI.view='home';render();}")
    cdp=pg.context.new_cdp_session(pg);cdp.send('Performance.enable')
    def rate():
        a={x['name']:x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}['RecalcStyleCount'];pg.wait_for_timeout(2000)
        c={x['name']:x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}['RecalcStyleCount'];return (c-a)/2
    r={}
    r['active']=rate()
    pg.wait_for_timeout(9000);r['idle']=rate();r['zz']=pg.evaluate("document.body.classList.contains('zz')")
    pg.mouse.click(5,300);pg.wait_for_timeout(300);r['woke']=not pg.evaluate("document.body.classList.contains('zz')");r['after']=rate()
    pg.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'));}")
    r['hidden']=pg.evaluate("document.body.classList.contains('zz')")
    pg.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>false});document.dispatchEvent(new Event('visibilitychange'));}")
    r['back']=not pg.evaluate("document.body.classList.contains('zz')")
    r['errs']=errs
    ok=r['active']>20 and r['idle']<2 and r['zz'] and r['woke'] and r['after']>20 and r['hidden'] and r['back'] and not errs
    print(json.dumps(r));print('OK' if ok else 'NG')
