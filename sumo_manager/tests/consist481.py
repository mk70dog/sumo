# 食いちがいのチェック(v481〜毎回):同じことを出している場所どうしが合っているか。
# 留守:親方が新弟子に会いに行く/部屋付き親方が海外スカウト → 名札掛け・稽古タブの手薄の帯・新弟子タブの予定(v483 から部屋付き親方の行も)・予定表のます目がそろって「不在」、次の週にそろって戻る。
import sys, asyncio, json
from playwright.async_api import async_playwright
f=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();bad=[]
        for nm,w,h in [('ipadL',1180,820),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const ev=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);};ev();G.money+=1000;
              const co=G.staff.find(s=>s.role==='co');const cn=co.n.replace(/^元・/,'');
              const look=()=>{const o={};for(let k=0;k<5;k++){try{closeM()}catch(e){}}
                go('home');for(let k=0;k<5;k++){try{closeM()}catch(e){}}const nf=[...document.querySelectorAll('.nf')];o.nfOy=!!(nf[0]&&nf[0].classList.contains('out'));const nc=nf.find(e=>e.textContent.indexOf(cn)>=0);o.nfCo=!!(nc&&nc.classList.contains('out'));
                go('keiko');const bd=(document.querySelector('.tkband')||{}).textContent||'';o.bandOy=/親方が(不在|外出)/.test(bd);o.bandCo=/部屋付き親方/.test(bd);
                UI.view='scout';render();const sd=document.querySelector('.sdb');const ro=sd&&(sd.querySelector('.pr.oy')||sd);o.sdOy=!!(ro&&ro.querySelector('.d i.o, .d i.f'));const rc=sd&&[...sd.querySelectorAll('.pr.co')].find(e=>e.textContent.indexOf(cn)>=0);o.sdCo=sd&&sd.querySelector('.pr.co')?!!(rc&&rc.querySelector('.d i.o, .d i.f')):null;
                o.cellOy=typeof syCell==='function'?!!syCell({id:'oy',t:'oy'},G.bnum,G.wk)[1]:null;o.cellCo=typeof syCell==='function'?!!syCell({id:'s'+co.sid,t:'co'},G.bnum,G.wk)[1]:null;return o;};
              const out={};out.before=look();
              const pr=G.pros.find(p=>!p.r.fr&&p.lastV!==vWk());if(pr)trackPros(pr.cid);out.oy=look();
              fsUI('mn',String(co.sid));fsGo();try{closeM()}catch(e){}out.both=look();
              ev();doWeek();ev();out.next=look();return out;}""")
            want={'before':(False,False),'oy':(True,False),'both':(True,True),'next':(False,False)}
            for k,(oy,cv) in want.items():
                o=r[k]
                for key in ['nfOy','bandOy','sdOy','cellOy']:
                    if o[key] is not None and o[key]!=oy: bad.append('%s %s %s=%s(期待 %s)'%(nm,k,key,o[key],oy))
                for key in ['nfCo','bandCo','cellCo','sdCo']:
                    if o[key] is not None and o[key]!=cv: bad.append('%s %s %s=%s(期待 %s)'%(nm,k,key,o[key],cv))
            if errs: bad.append(nm+' errors '+str(errs[:3]))
            await pg.close()
        # v488 場所ごとの伸び:稽古タブの「この場所」の先場所の合計(G.kbP)と、力士の窓の「この 1 年の伸び」(r.kbY)の最後の場所が同じ
        pg=await b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{if(typeof kbyHTML!=='function')return {skip:1};localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;
          for(let i=0;i<70;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}}
          const P=G.kbP;if(!P)return {np:1};const out=[];own().forEach(r=>{const y=(r.kbY||[]).find(x=>x.b===P.bn);const t=P.t[r.id];if(t==null||!y)return;
           if(Math.abs(Math.round(t*100)/100-y.t)>0.011)out.push(r.n+' kbP '+t.toFixed(3)+' kbY '+y.t);
           const d=document.createElement('div');d.innerHTML=kbyHTML(r);const lab=[...d.querySelectorAll('.kbyb>b')].pop();if(!lab||Math.abs(parseFloat(lab.textContent)-y.t)>0.011)out.push(r.n+' 札 '+(lab&&lab.textContent));});
          return {n:own().length,out};}""")
        if r.get('np'): bad.append('kby: 先場所の合計がない')
        elif not r.get('skip'):
            bad+= ['kby '+x for x in r['out']]
        if errs: bad.append('kby errors '+str(errs[:3]))
        await pg.close()
        # v494 学校との関係:メディアの学生の記事の札(.msi)と新弟子タブの「学校とのつきあい」の数字が G.rel と同じ
        pg=await b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
        r=await pg.evaluate("""()=>{if(typeof mSchHTML!=='function')return {skip:1};localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);if(!G.ama)amaInit();
          const L=G.ama.filter(a=>a.kind!=='社').slice(0,3);L.forEach((a,i)=>{G.rel[a.sch]=3+i*9;mAdd('sp',schLabel(a.sch)+'の'+a.n+'の話。',{k:'amaT',aid:a.id,n:a.n,due:G.bnum+6},'');mSchAct(a.sch,'aisatsu');});
          UI.krT='med';go('kiroku');const out=[];document.querySelectorAll('.msi').forEach(e=>{const n=e.querySelector('.n').textContent,v=+e.querySelector('b').textContent;const k=Object.keys(G.rel).find(x=>schLabel(x)===n);if(Math.round(G.rel[k]||0)!==v)out.push('記事 '+n+' '+v+' G.rel '+G.rel[k]);});
          UI.view='scout';render();document.querySelectorAll('.skc .cd').forEach(e=>{const n=e.querySelector('.nmx').textContent,v=+e.querySelector('.num').textContent;const k=Object.keys(G.rel).find(x=>schLabel(x)===n);if(k&&Math.round(G.rel[k]||0)!==v)out.push('一覧 '+n+' '+v);});
          L.forEach(a=>{if(![...document.querySelectorAll('.skc .nmx')].some(e=>e.textContent===schLabel(a.sch)))out.push('一覧にない '+schLabel(a.sch));});return {out};}""")
        if not r.get('skip'): bad+=['rel '+x for x in r['out']]
        if errs: bad.append('rel errors '+str(errs[:3]))
        await pg.close()
        await b.close()
        print('consist OK' if not bad else 'consist NG\n'+'\n'.join(bad))
asyncio.run(main())
