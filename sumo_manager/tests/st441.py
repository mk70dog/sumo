# v441 管理栄養士・後援会長の絵:数・女性の旅館の主人・部屋の人の図で undefined なし(3 サイズ)
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();
              const k={};KAIJOB.forEach(j=>{k[j]=new Set(Array.from({length:40},(_,i)=>kaiPic(j,'人'+i))).size;});
              let fem=0,ry=0;for(let i=0;i<600;i++){const x=mkKai();if(/旅館/.test(x.job)){ry++;if(x.fem)fem++;}}
              const P=spInit();P.kai={n:'森 久子',job:'老舗旅館の主人',age:66,face:10,cl:70,fem:1};const fp=kaiPic(P.kai.job)===ST6.ryokanF[0];
              const di=new Set();for(const hh of ['式秀','高砂','伊勢ヶ濱','木瀬','二所ノ関','大島']){try{localStorage.clear();newGameReal(hh);di.add(conPI('diet'));}catch(e){}}
              localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];spInit().kai={n:'森 久子',job:'老舗旅館の主人',age:66,face:10,cl:70,fem:1};go('staff');
              return {k,ry,fem,fp,diet:di.size,sp:conPI('diet','sp')===ST4.con.diet.sp};}""")
            await pg.wait_for_timeout(300);await pg.get_by_text('人の図').first.click();await pg.wait_for_timeout(300)
            r2=await pg.evaluate("()=>[document.querySelectorAll('.spi').length,/undefined|NaN/.test(document.body.innerText),document.documentElement.scrollWidth<=innerWidth+1]")
            if nm=='mini': await pg.screenshot(path='/tmp/t438/sp441.png',clip={'x':0,'y':250,'width':560,'height':300})
            print(nm,r,r2,errs[:3])
        await b.close()
asyncio.run(main())
