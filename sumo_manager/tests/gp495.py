# v495 新しい架空の力士の絵 p219〜p238:顔の表・体つきの表・歩みの絵(新弟子・ちょんまげ・化粧まわし)に入ったか。新弟子の候補に使われるか。
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp'
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+f);pg.wait_for_timeout(1500)
  R=pg.evaluate("""()=>{localStorage.clear();newGame('岩友','岩友','std','四',0,45);UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);
    const ids=[];for(let i=219;i<=238;i++)ids.push('p'+i);const F=window.__GPF||{},M=window.__GPM||{};
    const inF=ids.filter(k=>F[k]).length,inM=ids.filter(k=>M[k]).length;
    /* 候補をたくさん作って、顔が付くか */
    const seen=new Set();for(let k=0;k<40;k++){G.pros=[];for(let i=0;i<15;i++)G.pros.push(mkProspect(i%6));G.pros.forEach(p=>{pzFace(p);if(p.r.gp)seen.add(p.r.gp);});}
    const hit=ids.filter(k=>seen.has(k)).length;
    const r=Object.values(G.R).find(x=>x.h===ME()&&!x.ret);r.gp='p230';const pic=typeof gpPic==='function'?[gpPic(r,'1'),gpPic(r,'2'),gpPic(r,'k')].map(x=>!!x):null;
    G.pros=[];return {inF,inM,hit,pic,rid:r.id,seen:seen.size,s2:[...seen].filter(k=>+k.slice(1)>100).length,meta:Object.keys(window.__GPM).length};}""")
  pg.evaluate("(id)=>{go('rikishi');showR(id)}",R['rid']);pg.wait_for_timeout(800)
  pg.screenshot(path=out+'/gp495.png')
  print(R,errs[:2]);R['ratio']=0;ok=R['inF']==20 and R['inM']==20 and R['hit']>=10 and R['pic']==[True,True,True] and not errs
  print('PASS' if ok else 'BAD');sys.exit(0 if ok else 1)
