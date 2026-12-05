# v394 会いに行った知らせ:はじめて=幅の等級・2 回目から変化・口ぶり・文の重なり
import sys, asyncio
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('mini',1133,744),('ipadP',820,1180),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();G.money=9000;go('scout');}")
            res=[]
            for i,who in enumerate(["'oy'","visitors()[2].k","visitors()[1].k"]):
                await pg.evaluate("()=>{const p=G.pros.filter(p=>!vqFar(p))[0];UI.__cid=p.cid;const s=document.getElementById('vis_'+p.cid);if(s){s.value=String(%s);}doTrack(p.cid);}"%who)
                await pg.wait_for_timeout(200)
                t=await pg.evaluate("()=>{const m=document.getElementById('mbox');return [m.querySelector('h2')?m.querySelector('h2').textContent:'',(m.querySelector('.vrgr')||{}).textContent,(m.querySelector('.vrsay')||{}).textContent]}")
                res.append(t)
                if nm=='mini': await (await pg.query_selector('#mbox')).screenshot(path='%s/vr_%d.png'%(out,i))
                await pg.evaluate("()=>{closeM();doWeek();}")
            for r in res: print(nm,r)
            # 文のばらつき
            v=await pg.evaluate("()=>{const S=new Set();for(let i=0;i<40;i++){const p=G.pros[i%G.pros.length];p.lastV=null;G.vq=null;G.money=9999;doTrack(p.cid);const q=document.querySelector('#mbox .vrsay .q');if(q)S.add(q.textContent);closeM();}return S.size;}")
            print(nm,'ちがう文',v,errs[:3])
        await b.close()
asyncio.run(main())
