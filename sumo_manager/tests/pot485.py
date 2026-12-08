# 入門後の素質の変わり方を確かめる(ダルマさん「C でも、よい部屋で合った育て方をすれば上に化ける。よい素質でも環境が悪ければ伸び切らない…テストできる?」)。
# 同じ部屋(高田川)に、同じ新弟子(素質 C 相当 16 人・A 相当 8 人。JSON で同じ子を写す)を入れ、条件だけ変えて 6 年(36 場所)進める。
#  よい:施設 5・医務室 5・食堂 5・トレーナーと栄養の契約、親方の教える力 16、稽古は「ふつう」、育て方の設計の合い具合 1.25(設計は画面の設定が多いので、合い具合の数字を固定)
#  悪い:施設 1・契約なし、親方の教える力 7、稽古は「休養多め」、合い具合 0.85
# 見るもの:素質(上限の力 potOf)の入門時→6 年後、6 年で届いたいちばん上の地位(幕下上位=幕下 15 枚目以内・十両以上)。それぞれ 3 回。
import sys, asyncio, json
from playwright.async_api import async_playwright
f=sys.argv[1]
SETUP="""(cond)=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const ev=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);};ev();
 const good=cond==='good';
 G.fac.keiko=good?5:1;G.fac.iryo=good?5:1;G.fac.shoku=good?5:1;G.con=good?{gym:1,diet:1,clinic:1}:{};
 ['tai','osh','yot','waz','sei'].forEach(k=>{me().oy[k]=good?16:7;});
 window.dsF0=function(){return good?1.25:.85;};
 // 同じ子を入れる(素質 C=8.5〜11、A=13.5〜16 の帯。gradeOf と同じ物差し)
 const mk=(lo,hi,n)=>{const L=[];let g=0;while(L.length<n&&g++<4000){const p=mkProspect(RI(0,5));const v=potOf(p.r);if(v>=lo&&v<hi&&p.age<=18)L.push(p);}return L;};
 if(!window.__KIDS){Math.seedrandom&&0;}
 return 1;}"""
async def run(b,cond,kids):
    pg=await b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file://'+f);await pg.wait_for_timeout(1000)
    await pg.evaluate(SETUP,cond)
    r=await pg.evaluate("""([kids,cond])=>{const ids=[];kids.forEach((k,i)=>{const r=JSON.parse(JSON.stringify(k.r));r.id=100000+i;r.h=ME();r.join=G.bnum;r.n='試'+i;r.menu=cond==='good'?'申':'休';r.it=1;r.kind='高校';G.R[r.id]=r;G.pend.push(r.id);ids.push([r.id,k.g]);});
      const p0={};ids.forEach(([id])=>{p0[id]=potOf(G.R[id]);});const best={};
      const ev=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);};
      for(let bi=0;bi<36;bi++){while(G.phase==='train'){ev();ids.forEach(([id])=>{const r=G.R[id];if(r&&!r.ret){r.menu=cond==='good'?(G.wk%3===0?'三':'申'):(G.wk%2?'休':'基');r.it=cond==='good'?1:0;}});doWeek();}
        while(G.phase==='basho')advanceDay();ev();try{if(!nextCycle()){G.ev=[];nextCycle();}}catch(e){G.ev=[];try{nextCycle()}catch(x){}}
        ids.forEach(([id])=>{const r=G.R[id];if(!r||r.ret||r.d==null)return;const lv=r.d<=1?0:(r.d===2&&r.pos<DIVS[0].sz+DIVS[1].sz+30)?1:r.d===2?2:3;best[id]=Math.min(best[id]==null?9:best[id],lv);});}
      const out={};ids.forEach(([id,g])=>{const r=G.R[id];const o=out[g]=out[g]||{n:0,dp:0,sek:0,mkj:0,ret:0,p1:0,p0:0};o.n++;o.p0+=p0[id];const p1=r?potOf(r):p0[id];o.p1+=p1;o.dp+=p1-p0[id];if(best[id]===0)o.sek++;if(best[id]<=1)o.mkj++;if(!r||r.ret)o.ret++;});
      return out;}""",[kids,cond])
    await pg.close();return r,errs
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page();await pg.goto('file://'+f);await pg.wait_for_timeout(1000)
        kids=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');const L=[];const add=(lo,hi,n,g)=>{let c=0,t=0;while(c<n&&t++<6000){const p=mkProspect(RI(0,5));const v=potOf(p.r);if(v>=lo&&v<hi&&p.age<=18){L.push({g:g,r:p.r});c++;}}};add(8.5,11,16,'C');add(13.5,16,8,'A');return L;}""")
        await pg.close()
        tot={}
        for rep in range(3):
            for cond in ['good','bad']:
                r,errs=await run(b,cond,kids)
                for g,o in r.items():
                    t=tot.setdefault(cond+'/'+g,{k:0 for k in o})
                    for k in o: t[k]+=o[k]
                if errs: print(cond,'errors',errs[:2])
        for key,t in sorted(tot.items()):
            n=t['n'];print(key,'人数',n,'素質 入門時 %.1f → 6 年後 %.1f(%+.2f)'%(t['p0']/n,t['p1']/n,t['dp']/n),'幕下上位以上 %d%%'%(t['mkj']*100/n),'関取 %d%%'%(t['sek']*100/n),'引退 %d%%'%(t['ret']*100/n))
        await b.close()
asyncio.run(main())
