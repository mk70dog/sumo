# v452 引退の道で若者頭・世話人を選べる/図に出る/定員
import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){};
          const ev=()=>({k:'rtPath',n:'テスト山',rk:'幕下3',lv:1,age:30,cash:0,pop:10,w:150,tr:60,id:'t'+Math.random()});
          const out={};out.wkg0=!!G.wkg;out.free=[wkgOthers(),swAll()];
          let e=ev();out.c1=rtPathC(e);out.d1=RT_EVT.rtPath.d(e);
          out.a1=RT_EVT.rtPath.ap(e,out.c1.findIndex(x=>/若者頭/.test(x)));
          e=ev();e.n='テスト海';out.c2=rtPathC(e);out.a2=RT_EVT.rtPath.ap(e,out.c2.findIndex(x=>/世話人/.test(x)));
          e=ev();out.d3=RT_EVT.rtPath.d(e);
          UI.view='staff';render();const t=document.getElementById('app').innerText;
          const oh=orgHTML();out.zu=[/若者頭<\\/b>テスト山/.test(oh),/世話人<\\/b>テスト海/.test(oh),t.includes('テスト山'),t.includes('テスト海')];out.swN=swN();
          const m0=own().filter(r=>r.d>=2).map(r=>r.mor);rtCycle();out.morUp=own().filter(r=>r.d>=2).every((r,i)=>r.mor>=m0[i]);
          return out;}""")
        for k,v in r.items():print(k,v)
        print('errs',errs[:2]);await b.close()
asyncio.run(main())
