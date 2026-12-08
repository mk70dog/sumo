# v486 チェックしていた子によその部屋が声をかけ始めた → 部屋タブに藍色の札(4 サイズ)。入門したら声かけの札は消えて入門の札だけ。
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp'
with sync_playwright() as p:
  b=p.chromium.launch();bad=0
  for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(1200)
    r=pg.evaluate("""(nm)=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;if(nm==='ipadP'||nm==='phone')G.staff=G.staff.filter(s=>s.role!=='sc');
      let i=0;for(;i<120&&!(G.ckN||[]).some(x=>x.t==='riv');i++){(G.pros||[]).forEach(p=>{p.ck=1;});while(G.ev.length)resolveEv(G.ev[0].id,0);
        if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}}
      while(G.ev.length)resolveEv(G.ev[0].id,0);go('home');for(let k=0;k<5;k++){try{closeM()}catch(e){}}
      const x=(G.ckN||[]).find(x=>x.t==='riv');const c=document.querySelectorAll('.cknw .ckn.ckr');
      return {i,riv:!!x,cards:c.length,who:x&&x.who.k,img:!!(c[0]&&c[0].querySelector('img')),q:c[0]&&c[0].querySelector('.q').textContent.slice(0,70),s:c[0]&&c[0].querySelector('.s').textContent.slice(0,90)};}""",nm)
    if nm in('ipadL','phone'):
      el=pg.query_selector('.cknw')
      if el: el.screenshot(path='%s/ckr489_%s.png'%(out,nm))
    r2=pg.evaluate("""()=>{const x=G.ckN.find(x=>x.t==='riv');const p=G.pros.find(p=>String(p.cid)===String(x.pcid));
      /* その子がよその部屋に入門したことにする */
      const other=G.heya.findIndex((h,i)=>i!==ME()&&h&&!h.closed);const snapN=G.ckN.length;
      G.pros=G.pros.filter(q=>q!==p);p.r.h=other;G.R[p.r.id]=p.r;G.ckN.push({cid:String(p.cid),rid:p.r.id,n:p.n,home:'',age:15,kind:'',riv:p.riv,heya:G.heya[other].n,b:G.bnum,wk:1,ph:'train',who:{k:'ki'},v:0});
      G.pros.push({cid:-999,ck:0,n:'x',r:p.r});G.pros.pop();
      doWeek();go('home');for(let k=0;k<5;k++){try{closeM()}catch(e){}}
      return {rivLeft:G.ckN.some(y=>y.t==='riv'&&String(y.pcid)===String(p.cid)),join:G.ckN.some(y=>y.t!=='riv'&&String(y.cid)===String(p.cid)),cards:document.querySelectorAll('.cknw .ckn').length};}""")
    ov=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    ok=r['riv'] and r['cards']>=1 and r2['join'] and not r2['rivLeft'] and ov and not errs
    bad+=0 if ok else 1
    print('OK' if ok else 'NG',nm,r,r2,ov,errs[:3]);pg.close()
  b.close();print('bad',bad)
