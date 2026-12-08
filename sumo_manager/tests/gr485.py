# v485 素質の段の区切りが、候補の札(gradeOf 数字)と見守りの名簿(grade・gradeOf 候補)でそろう
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');const bad=[];for(let v=1;v<=20;v+=.25){const a=gradeOf(v);
          // 見守りの名簿の札は名簿の画面で出す。ここでは名簿の札と同じ式を、名簿の札の HTML から読む
          }
          G.money+=1000;UI.view='scout';render();
          const out=[];(G.mimi||[]).forEach(m=>{const g1=gradeOf(m.p.ep);out.push(g1);});
          return [out.length,errs=0];}""")
        # 名簿の札と候補の札を同じ子で比べる(名簿の子の ep を動かして札を描きなおす)
        r2=await pg.evaluate("""()=>{const res=[];for(let i=0;i<60&&!(G.mimiOf||[]).length&&!(G.mimi||[]).length;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho'){while(G.phase==='basho')advanceDay();}else nextCycle();}if(!(G.mimi||[]).length){mmInit();const o=mmNew();G.mimiOf.unshift(o);mmAdd(o.id);}const m=(G.mimi||[])[0];if(!m)return 'no mimi '+(G.mimiOf||[]).length;const ep0=m.p.ep,e0=m.p.err;m.p.err=0.01;
          for(const v of [8,9,10.9,11,12,13,13.4,13.6,15,16.2]){m.p.ep=v;m.nosee=0;UI.view='scout';UI.scT='mm';render();for(let k=0;k<3;k++){try{closeM()}catch(e){}}
            const box=[...document.querySelectorAll('.mmc')].find(e=>e.textContent.indexOf(m.p.n)>=0);const g=box?((box.querySelector('.gk')||box.querySelector('.yr'))||{}).textContent:'(none)';res.push(v+':'+gradeOf(v)+'/'+g);}
          m.p.ep=ep0;m.p.err=e0;return res;}""")
        print(r,r2,errs[:3]);await b.close()
asyncio.run(main())
