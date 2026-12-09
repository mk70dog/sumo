# v491 海外スカウトで会った子に見立ての記録と「親方が会った回数」が残るか。前の版の保存データの子にも足されるか
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp'
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+f);pg.wait_for_timeout(1500)
  R=pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;
    const step=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}};
    let got=[],tries=0;
    while(got.length<2&&tries<40){tries++;while(G.phase!=='train')step();while(G.ev.length)resolveEv(G.ev[0].id,0);
      G.money=99999;if(G.tmp){G.tmp.oyD=0;G.tmp.away=0;}G.pros=G.pros.filter(p=>!/^海外/.test(p.src||''));
      fsGo2();if(!G.fsT){step();continue;}step();
      got=G.pros.filter(p=>/^海外スカウト/.test(p.src||''));}
    const p=got[0];
    const ok=got.every(p=>p.vlog&&p.vlog.length===1&&p.vlog[0].who==='親方'&&p.visOyN===1&&p.vlog[0].g);
    /* 古い保存データのまね */
    const q=got[1]||got[0];delete q.vlog;delete q.visOyN;delete q.visOy;
    vLog(q.cid);const txt=document.body.innerText;
    return {tries:tries,n:got.length,ok:ok,e:p&&p.vlog[0],mig:!!(q.vlog&&q.vlog.length===1),migOy:q.visOyN,
      tbl:txt.indexOf('まだ会いに行っていません')<0&&txt.indexOf('親方が会った回数 1')>=0,cid:q.cid};}""")
  pg.wait_for_timeout(400);pg.screenshot(path=out+'/v491_vlog.png')
  print(R);print('errs',errs)
  # 2 回目に国内で会いに行くと、記録が 2 行になる
  R2=pg.evaluate("""(cid)=>{closeM();const p=G.pros.find(x=>x.cid===cid);p.lastV=-1;G.money=99999;if(G.tmp){G.tmp.oyD=0;G.tmp.away=0;}
    while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();while(G.phase!=='train'){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}}
    p.lastV=-1;trackPros(cid,'oy');return [p.vlog.length,p.vlog.map(v=>v.who),p.visOyN];}""",R['cid'])
  print('second',R2)
  bad=0 if (R['ok'] and R['mig'] and R['migOy']==1 and R['tbl'] and not errs and R2[0]>=2) else 1
  print('BAD' if bad else 'PASS');b.close();sys.exit(bad)
