# v402 立ち合い 8 種類の勝つ割合・指導力・おまかせの合い具合
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f);await pg.wait_for_timeout(900)
        print(await pg.evaluate("""()=>{newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();let k=0;while(G.phase==='train'&&k++<10)doWeek();
          const sek=G.order.map(i=>G.R[i]).filter(r=>r.d<=1&&!r.ret);const W={},n0={};const T=Object.keys(TT);T.forEach(t=>{W[t]=0;});let n=0;G._adSim=1;
          for(let i=0;i<500;i++){const a=sek[Math.floor(Math.random()*sek.length)],o=sek[Math.floor(Math.random()*sek.length)];if(a===o)continue;n++;T.forEach(t=>{const f=fight(a,o,{day:5,big:false,tA:{ta:TT[t][0],kumi:TT[t][1]},tB:null,nar:false});if(f.w===a)W[t]++;});}
          delete G._adSim;const out={};T.forEach(t=>out[TN[t]||t]=Math.round(W[t]/n*100));return JSON.stringify(out);}"""))
        # AI の立ち合いの散らばり
        print(await pg.evaluate("""()=>{const c={};G.order.map(i=>G.R[i]).filter(r=>r.d<=1&&!r.ret&&!isPH(r.h)).forEach(r=>{for(let i=0;i<20;i++){const t=tacOf(r,null).ta;c[t]=(c[t]||0)+1;}});return JSON.stringify(c);}"""))
        print(await pg.evaluate("""()=>{const out=[];for(const h of ['伊勢ヶ濱','木瀬','式秀']){newGameReal(h);UI.title=0;UI.start=0;G.ev=[];nextCycle();const o=own();const q=o.map(r=>coachQ(r));const f=o.map(r=>dsF0(r));
          out.push(h+' 指導力 平均'+(q.reduce((a,b)=>a+b,0)/q.length).toFixed(2)+' 最小'+Math.min(...q).toFixed(2)+' 最大'+Math.max(...q).toFixed(2)+' おまかせの合い具合 平均'+(f.reduce((a,b)=>a+b,0)/f.length).toFixed(3));}return out.join('\\n');}"""))
        print(errs[:3])
        await b.close()
asyncio.run(main())
