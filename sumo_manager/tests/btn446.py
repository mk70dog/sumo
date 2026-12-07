# v446 iPad で反応しなかったボタン 2 つ:①注目の選手の帯「明日の作戦を決める」→ たたんだ札がひらいて作戦の欄が見える ②本場所の最中に部屋の画面の「親方の悩みごと N 件」→ 窓で答えられる。944x630(ダルマさんの iPad)と 3 サイズ
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
SET="""(fz)=>{localStorage.clear();localStorage.setItem('sumoFz',fz);newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];let g=0;while(G.phase!=='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else nextCycle();}
  for(let i=0;i<5;i++)UI.bouts=advanceDay();G.ev=[];const o=own();G.ev.push({k:'soudan',rid:o[0].id,tp:'nayami',id:'t3'},{k:'soudan',rid:o[1].id,tp:'nayami',id:'t4'});
  G.oshi=[o.find(r=>G.B.cur.some(p=>p[0]===r.id||p[1]===r.id)).id];UI.view='basho';render();for(let i=0;i<5;i++){try{closeM()}catch(e){}}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad944',944,630),('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
          for fz in ['1','0']:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate(SET,fz);await pg.wait_for_timeout(300);await pg.evaluate("()=>{for(let i=0;i<5;i++){try{closeM()}catch(e){}}}")
            await pg.click('.osbb.tac');await pg.wait_for_timeout(1400)
            a=await pg.evaluate("()=>{const x=document.querySelector('.nx.osfl');if(!x)return 'none';const r=x.getBoundingClientRect();return [!!x.offsetParent,!!x.querySelector('select'),Math.round(r.top),innerHeight]}")
            if nm=='ipad944': await pg.screenshot(path='%s/b446_tac_%s.png'%(out,fz))
            await pg.evaluate("()=>{UI.view='home';render();window.scrollTo(0,0);for(let i=0;i<5;i++){try{closeM()}catch(e){}}}");await pg.wait_for_timeout(300)
            await pg.click('.hbevb');await pg.wait_for_timeout(700)
            m=await pg.evaluate("()=>[document.getElementById('mdl').classList.contains('on'),!!document.querySelector('#mbox .evmw'),document.querySelectorAll('#mbox .evmw .btns button').length]")
            if nm=='ipad944' and fz=='1': await pg.screenshot(path='%s/b446_ev.png'%out)
            await pg.evaluate("()=>{document.querySelector('#mbox .evmw .btns button.ai').click()}");await pg.wait_for_timeout(500)
            m2=await pg.evaluate("()=>[G.ev.length,!!document.querySelector('#mbox .evmw')]")
            await pg.evaluate("()=>{document.querySelector('#mbox .evmw .btns button.ai').click()}");await pg.wait_for_timeout(500)
            m3=await pg.evaluate("()=>[G.ev.length,document.getElementById('mdl').classList.contains('on'),document.documentElement.scrollWidth<=innerWidth+1]")
            print(nm,fz,'tac',a,'ev',m,m2,m3,errs[:3])
            await pg.close()
        await b.close()
asyncio.run(main())
