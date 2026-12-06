# v442 マネージャー・後援会長・タニマチ・契約の相手の絵の数とスタッフタブ(3 サイズ)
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
              const N=Array.from({length:300},(_,i)=>'名'+i);const cnt=f=>new Set(N.map(f)).size;
              const out={mgM:cnt(n=>piOfS({role:'sc',n})),mgF:cnt(n=>piOfS({role:'sc',n,fem:1})),shigi:cnt(n=>kaiPic('元市議会議長',n)),ginko:cnt(n=>kaiPic('地方銀行 元頭取',n)),
                it:cnt(n=>tmPic('IT企業 社長',n)),tsuhan:cnt(n=>tmPic('ネット通販会社 社長',n)),unso:cnt(n=>tmPic('運送会社 会長',n))};
              const con={mental:new Set(),bed:new Set(),sleep:new Set(),o2:new Set()};
              for(const hh of G.heya.map(x=>x.n).slice(0,20)){try{localStorage.clear();newGameReal(hh);for(const k in con)con[k].add(conPI(k));}catch(e){}}
              for(const k in con)out[k]=con[k].size;
              localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];go('staff');return out;}""")
            r2={}
            for t in ['人の図','マネージャー・世話人','外部との契約']:
                l=pg.get_by_text(t,exact=False)
                for i in range(await l.count()):
                    try:
                        await l.nth(i).click(timeout=1500);break
                    except Exception: pass
                await pg.wait_for_timeout(300)
                r2[t]=await pg.evaluate("()=>[/undefined|NaN/.test(document.body.innerText),document.documentElement.scrollWidth<=innerWidth+1,document.querySelectorAll('#conpn img').length]")
            print(nm,r,r2,errs[:3])
        await b.close()
asyncio.run(main())
