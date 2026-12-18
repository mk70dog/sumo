# v512 見本:おまかせ二人相撲の親方選び(oy1=始める窓 / oy2=親方の詳細)と、独立の窓に取り口の欄がない形(oy3)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];O=sys.argv[2] if len(sys.argv)>2 else 'samples/img/'
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('L',1180,820),('P',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(1800)
    n=pg.evaluate("()=>{MPT.mock=1;omkOpen();const L=REALH.map(h=>[h[0],TOSHI.filter(t=>t[2]===h[0]&&t[3]!==1&&realAge(t[6])<64&&!REALH.some(x=>x[0]===t[0])).length]).sort((a,b)=>b[1]-a[1]);omkSel(L[0][0]);return L.slice(0,3);}")
    print(nm,n)
    pg.wait_for_timeout(500);pg.screenshot(path=O+'oy1_%s.png'%nm,full_page=False)
    pg.evaluate("()=>{const m=document.querySelector('.omk');if(m)m.closest('.in,.mbox,div').scrollTop=0}")
    pg.locator('.omk').first.screenshot(path=O+'oy1full_%s.png'%nm)
    pg.evaluate("()=>{const c=UI.omk.plan.oyas[1]||UI.omk.plan.oyas[0];omkOyaDet('h',c.en)}");pg.wait_for_timeout(400)
    pg.screenshot(path=O+'oy2_%s.png'%nm)
    pg.evaluate("()=>{const c=UI.omk.plan.oyas[1]||UI.omk.plan.oyas[0];omkOya('h',c.en)}");pg.wait_for_timeout(300)
    pg.locator('.omk').first.screenshot(path=O+'oy1b_%s.png'%nm)
    pg.evaluate("()=>{closeM();goStart('dok');render()}");pg.wait_for_timeout(500)
    pg.evaluate("()=>{dokSheet(dokOK()[0].n)}");pg.wait_for_timeout(500)
    pg.screenshot(path=O+'oy3_%s.png'%nm)
    print('r_t',pg.evaluate("()=>{const e=document.getElementById('r_t');return e&&e.tagName+':'+e.value}"),'errs',errs[:3])
    pg.close()
  b.close()
