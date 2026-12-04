# v383 稽古タブの帯・スタッフタブの予定・研修の予定が出発する・番付表の上位の字
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=5000;G.plan={};G.plan[G.bnum]={3:{kd:5,ken:{id:'oy',L:'s',k:'meki'}}};}")
            await pg.evaluate("()=>{syPlan();const co=kenWho().find(x=>x.t==='co');UI.stT='yo';go('staff');syOpen(co.id,2);sySet('on','1');sySet('L','l');sySave();}")
            a=await pg.evaluate("()=>[JSON.stringify(G.splan),[...document.querySelectorAll('#nav button')].filter(b=>b.textContent.trim().startsWith('予定')&&b.style.display!=='none').length,document.querySelectorAll('#sypn .syt tr').length,document.querySelectorAll('#sypn .syk').length,!!document.querySelector('[data-yo].on')]")
            await pg.screenshot(path='%s/sy_staff_%s.png'%(out,nm),full_page=False)
            await pg.evaluate("()=>{UI.kTab='week';go('keiko');}")
            c=await pg.evaluate("()=>[document.querySelectorAll('.kcst .cwk').length,document.querySelectorAll('.kcst .sycs .syk').length,[...document.querySelectorAll('.kcst .sycs')].map(e=>e.textContent).join('|')]")
            el=await pg.query_selector('.kcst');await el.screenshot(path='%s/sy_strip_%s.png'%(out,nm))
            await pg.evaluate("()=>calOpen(G.bnum,4)");d=await pg.evaluate("()=>[document.getElementById('mdl').innerHTML.includes('研修に出す'),document.getElementById('mdl').innerHTML.includes('スタッフタブ')]");await pg.evaluate("()=>closeM()")
            e=await pg.evaluate("()=>{const m0=G.money;for(let i=0;i<3;i++)doWeek();return [JSON.stringify(G.ken),m0-G.money>0,JSON.stringify(G.splan)];}")
            await pg.evaluate("()=>{UI.div=0;go('banzuke');}");await pg.wait_for_timeout(200)
            g=await pg.evaluate("()=>[...document.querySelectorAll('.bzr .bzb')[0].querySelectorAll('.bzc')].slice(0,12).map(c=>c.querySelector('.bzk').textContent+':'+c.querySelector('.bznm').style.fontSize).join(' ')")
            ov=await pg.evaluate("()=>[document.documentElement.scrollWidth,innerWidth]")
            await pg.screenshot(path='%s/sy_bz_%s.png'%(out,nm))
            print(nm,a,c,d,e,g,ov,errs[:3])
        await b.close()
asyncio.run(main())
