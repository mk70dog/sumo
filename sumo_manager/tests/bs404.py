# v401 本場所タブの札:札の数・押すと開く・作戦を変える・幕内上位が 1 行・横あふれ
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();let k=0;while(G.phase==='train'&&k++<10)doWeek();k=0;while(G.phase==='basho'&&G.B.day<8&&k++<12)advanceDay();go('basho');}")
            await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{try{closeM()}catch(e){}}")
            r=await pg.evaluate("()=>[document.querySelectorAll('.bxp .br').length,document.querySelectorAll('.bxg').length,document.querySelectorAll('.bxh').length,document.querySelectorAll('.bxk').length]")
            jh=await pg.evaluate("()=>{const j=document.querySelector('.jor');return j?j.offsetHeight:0}")
            await pg.screenshot(path='%s/bs_%s.png'%(out,nm),full_page=True)
            await pg.click('.bxp .br >> nth=1');await pg.wait_for_timeout(300)
            op=await pg.evaluate("()=>[...document.querySelectorAll('.bxp .bopen')].filter(e=>e.offsetHeight>0).length")
            if nm=='mini':
                el=await pg.query_selector('.bxp .bopen:visible')
                if el: await pg.screenshot(path='%s/bs_open.png'%out,full_page=False)
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            hgt=await pg.evaluate("()=>document.documentElement.scrollHeight")
            print(nm,r,'jor高さ',jh,'開いた',op,'横あふれなし',ov,hgt,errs[:3])
        await b.close()
asyncio.run(main())
