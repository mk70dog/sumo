# v503 「こんな親方に来てほしい」(見本 coq1)とアマチュア大会(見本 ama2)の確認
import sys, json
from playwright.sync_api import sync_playwright
f=sys.argv[1];ok=True;res={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,vw in [('ipad_l',(1180,820)),('ipad_p',(820,1180)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();newGameReal('立浪');doWeek();UI.view='staff';UI.stT='hire';render();}")
        r={}
        r['cards']=pg.evaluate("()=>document.querySelectorAll('.cq .cqc').length")
        m0=pg.evaluate("()=>G.money")
        pg.evaluate("()=>{const c=[...document.querySelectorAll('.cq .cqc')].find(e=>e.textContent.includes('技を教えられる'));c.click();}");pg.wait_for_timeout(200)
        r['selWaz']=pg.evaluate("()=>{const c=document.querySelector('.cq .cqc.on');return c?c.textContent.includes('技を教えられる'):false}")
        r['noPayOnPick']=pg.evaluate("()=>G.money")==m0
        r['wide1']=pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth+1")
        pg.evaluate("()=>{const c=document.querySelector('.cq .cqc.on');c.scrollIntoView({block:'center'})}");pg.screenshot(path=f'/tmp/vn/cq_{name}.png')
        pg.evaluate("()=>{[...document.querySelectorAll('.cq .cqgo button')][0].click()}");pg.wait_for_timeout(300)
        r['paid']=round(m0-pg.evaluate("()=>G.money"),3)
        r['req']=pg.evaluate("()=>G.coReq&&G.coReq.k")
        r['st0']=pg.evaluate("()=>{const e=document.querySelector('.cq .cqst');return e?e.innerText:''}")
        pg.evaluate("()=>{G.bnum++;refreshMarket();render();}");pg.wait_for_timeout(200)
        r['st1']=pg.evaluate("()=>{const e=document.querySelector('.cq .cqst');return e?e.innerText:''}")
        r['nreq']=pg.evaluate("()=>G.market.filter(s=>s.req==='waz').length")
        pg.evaluate("()=>{const e=document.querySelector('.cq .cqst');if(e)e.scrollIntoView({block:'start'})}");pg.screenshot(path=f'/tmp/vn/cq_st_{name}.png')
        # アマチュア大会
        pg.evaluate("""()=>{const b0=G.bnum;for(const k of [4,5,6]){G.bnum=k+6*Math.ceil(b0/6);amaBasho();}G.bnum=b0;
            G.pros=G.pros.filter((p,i)=>!(p.src==='大会で注目'&&i%3===0));UI.view='scout';render();}""")
        r['amc']=pg.evaluate("()=>document.querySelectorAll('.amg .amc').length")
        r['candRows']=pg.evaluate("()=>document.querySelectorAll('.amr.c').length")
        r['expect']=pg.evaluate("()=>{const P=new Set(G.pros.map(p=>p.n));let n=0;G.amaRes.slice(0,4).forEach(x=>x.top.slice(0,4).forEach(s=>{const m=s.match(/^(\\S+) (.+)\\((.+)\\)$/);if(m&&P.has(m[2]))n++;}));return n}")
        r['wide2']=pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth+1")
        pg.evaluate("()=>{const h=[...document.querySelectorAll('h3')].find(e=>e.textContent==='アマチュア大会');h.scrollIntoView({block:'start'})}");pg.wait_for_timeout(200)
        pg.screenshot(path=f'/tmp/vn/ama_{name}.png')
        if r['candRows']:
            pg.evaluate("()=>document.querySelector('.amr.c .amgo').click()");pg.wait_for_timeout(400)
            r['jump']=pg.evaluate("()=>!!document.querySelector('.nr.nc.amfl')")
        r['errs']=errs;res[name]=r
        ok&= r['cards']==6 and r['selWaz'] and r['noPayOnPick'] and r['paid']==20 and r['req']=='waz' and 'いま探している' in r['st0'] and ('候補' in r['st1']) and r['amc']==4 and r['candRows']==r['expect'] and r['candRows']>0 and r.get('jump') and not r['wide1'] and not r['wide2'] and not errs
        pg.close()
print(json.dumps(res,ensure_ascii=False,indent=0));print('OK' if ok else 'NG')
