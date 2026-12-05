import asyncio,sys
from playwright.async_api import async_playwright
F=sys.argv[1];LS=sys.argv[2] if len(sys.argv)>2 else '.12em'
JS=r"""()=>{const W=innerWidth;const out=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>W+1&&r.width>0&&getComputedStyle(e).position!=='fixed'){out.push((e.id?'#'+e.id:'')+'.'+String(e.className).slice(0,30)+'<'+e.tagName+'> '+Math.round(r.left)+'-'+Math.round(r.right));}});return [document.documentElement.scrollWidth,out.slice(0,6)];}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h in [(1133,744),(820,1180),(390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.goto('file://'+F);await pg.wait_for_timeout(900)
            await pg.evaluate("(ls)=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();document.head.insertAdjacentHTML('beforeend','<style>body *{letter-spacing:'+ls+' !important}</style>');}",LS)
            for v in ['home','rikishi','keiko','basho','banzuke','scout','staff','keiei','kiroku']:
                await pg.evaluate("(v)=>{try{go(v)}catch(e){}}",v);await pg.wait_for_timeout(120)
                r=await pg.evaluate(JS)
                if r[0]>w+1: print(w,v,r)
        await b.close()
asyncio.run(main())
