# 稽古の「まとめて選ぶ」の組み合わせを比べる(6 週の稽古 → 本場所)。伸び・初日の調子・疲れ・けが・勝率
import sys, asyncio, json
from playwright.async_api import async_playwright
PLANS = {
  'おすすめ(しっかり鍛える4+仕上げ2)': ['K:go','K:go','K:go','K:go','K:fin','K:fin'],
  'ずっとふつう': ['K:std']*6,
}
JS = """async ([plan,heya,seed])=>{
 localStorage.clear();newGameReal(heya);UI.title=0;UI.start=0;G.ev=[];try{closeM()}catch(e){}
 const set=(p)=>{if(p.startsWith('K:')){UI.view='keiko';ktPre(p.slice(2));return;}if(typeof kcSetMan==='function')kcSetMan(ownAll().map(r=>r.id));if(G.kch!=null&&typeof G.kch!=='undefined'){}ownAll().forEach(r=>{
  if(p==='go'){r.menu=r.d<=2?'申':'基';r.it=2;r.pm='筋';}
  if(p==='go2'){r.menu='申';r.it=2;r.pm='昼';}
  if(p==='goN'){r.menu=r.d<=2?'申':'基';r.it=2;r.pm='昼';}
  if(p==='std'){r.menu='申';r.it=1;r.pm='昼';}
  if(p==='fin'){r.menu='基';r.it=0;r.pm='昼';}
  if(p==='finS'){r.menu='申';r.it=0;r.pm='昼';}});};
 let g=0;while(G.phase!=='train'&&g++<30){while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();}
 const L0=ownAll();const o0={};L0.forEach(r=>o0[r.id]=ovr(r));
 let w=0,inj=0,mf=0;const ij0=L0.filter(r=>(r.inj&&r.inj.s>=1)).length;
 while(G.phase==='train'&&w<12){while(G.ev.length)resolveEv(G.ev[0].id,0);const p=plan[Math.min(plan.length-1,(G.wk||1)-1)];set(p);const pre=new Set(ownAll().filter(r=>r.inj).map(r=>r.id));doWeek();ownAll().forEach(r=>{if(r.inj&&!pre.has(r.id))inj++;});mf=Math.max(mf,ownAll().reduce((a,r)=>a+r.fat,0)/ownAll().length);w++;}
 const L=ownAll().filter(r=>o0[r.id]!=null);
 const fat=L.reduce((a,r)=>a+r.fat,0)/L.length,cond=L.reduce((a,r)=>a+r.cond,0)/L.length;
 const gr=L.reduce((a,r)=>a+ovr(r)-o0[r.id],0)/L.length;const ij=L.filter(r=>(r.inj&&r.inj.s>=1)).length;
 g=0;while(G.phase==='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);try{advanceDay();}catch(e){break;}}
 let W=0,Lo=0;L.forEach(r=>{const h=(r.hist||[]).slice(-1)[0];if(h){W+=h.w||0;Lo+=h.l||0;}});
 return {fat,maxfat:mf,cond,gr,newinj:inj,wr:W/(W+Lo||1),n:L.length};}"""
async def main():
    f=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 6
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
        for name,plan in PLANS.items():
            acc={}
            for i in range(N):
                r=await pg.evaluate(JS,[plan,'伊勢ヶ濱',i])
                for k,v in r.items():acc[k]=acc.get(k,0)+v/N
            print(name, {k:round(v,3) for k,v in acc.items()})
        await b.close()
asyncio.run(main())
