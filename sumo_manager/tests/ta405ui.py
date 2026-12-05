# v402 画面:力士の設計の欄に「おまかせの腕前」、立ち合いの選び 8 種類、明日の一番の勝ち目
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1];out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];nextCycle();go('rikishi');showR(own()[0].id);}");await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{const t=[...document.querySelectorAll('#mbox button, #mbox .tab, #mbox [onclick]')].find(e=>/育て方|設計|成長/.test(e.textContent));if(t)t.click();}");await pg.wait_for_timeout(300)
            r=await pg.evaluate("()=>[document.querySelectorAll('.omk').length,(document.querySelector('.omk')||{}).textContent,[...document.querySelectorAll('.dsp select')].map(s=>s.options.length).join(',')]")
            el=await pg.query_selector('.dsp')
            if el and nm=='mini': await el.screenshot(path='%s/omk.png'%out)
            await pg.evaluate("()=>{closeM();let k=0;while(G.phase==='train'&&k++<10)doWeek();go('basho');}");await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{try{closeM()}catch(e){}}")
            r2=await pg.evaluate("()=>[...document.querySelectorAll('#app select')].filter(s=>/立ち合い/.test(s.textContent)).map(s=>s.options.length).slice(0,2).join(',')")
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,r,r2,ov,errs[:3])
        await b.close()
asyncio.run(main())
