# v457 二人相撲:同期の競争・千秋楽の打ち上げ(1 ページ、addPlayer で 2 人)
from playwright.sync_api import sync_playwright
import sys,json
f=sys.argv[1];pre=sys.argv[2] if len(sys.argv)>2 else '/tmp/dk457_'
with sync_playwright() as p:
  br=p.chromium.launch();pg=br.new_page(viewport={'width':1133,'height':744});errs=[];out={}
  pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+f);pg.wait_for_timeout(1200)
  pg.evaluate("""()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];addPlayer(G.heya.findIndex(h=>h.n==='高砂'));}""")
  out['pairs0']=pg.evaluate("(dkTest.dkForm(),(G.dkp||[]).map(x=>[G.R[x.a].n,G.R[x.b].n,x.j,JSON.stringify(x.m)]))")
  pg.evaluate("()=>{UI.view='rikishi';render();try{closeM()}catch(e){}}");pg.wait_for_timeout(300)
  out['panel']=pg.evaluate("(document.querySelector('.dkP')||{}).textContent?.slice(0,200)")
  pg.screenshot(path=pre+'rk.png')
  # 1 場所すすめる → 打ち上げ
  res=pg.evaluate("""()=>{let g=0;while(G.phase!=='post'&&g++<80){forP(()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);});if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else nextCycle();}
    try{closeM()}catch(e){};return [G.phase,JSON.stringify(G.P.map((p,i)=>i===G.PA?G.uch:p.uch))];}""")
  out['uch']=res
  inv=pg.evaluate("(()=>{const H=G.P.map(p=>p.h);const i=G.P.findIndex((p,i)=>{const u=i===G.PA?G.uch:p.uch;return u&&u.from!=null;});return i;})()")
  out['inv']=inv
  if inv>=0:
    pg.evaluate("i=>{pUse(i);UI.view='home';UI.uchSeen=0;render();}",inv);pg.wait_for_timeout(800)
    out['modal']=pg.evaluate("document.getElementById('mdl').classList.contains('on')&&document.querySelector('#mbox h2').textContent")
    pg.screenshot(path=pre+'inv.png')
    pg.evaluate("uchAns(1)");pg.wait_for_timeout(300);pg.screenshot(path=pre+'home.png')
    out['panelH']=pg.evaluate("(document.querySelector('.uchP')||{}).textContent")
    b0=pg.evaluate("i=>{pUse(0);const H=G.P.map(p=>p.h);return [G.P.map((p,k)=>Math.round(pv(p.h,'jin'))),G.P.map(p=>Math.round(pv(p.h,'money'))),G.P.map(p=>pv(p.h,'sup'))];}",inv)
    pg.evaluate("()=>{forP(()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);});nextCycle();}")
    b1=pg.evaluate("()=>[G.P.map((p,k)=>Math.round(pv(p.h,'jin'))),G.P.map(p=>Math.round(pv(p.h,'money'))),G.P.map(p=>pv(p.h,'sup'))]")
    out['eff']=[b0,b1]
    out['news']=pg.evaluate("[].concat(G.log,G.P[1].log||[]).filter(n=>/打ち上げ/.test(n)).slice(0,3)")
  # 同期の段:片方を十両に上げたことにする
  out['ms']=pg.evaluate("""()=>{dkTest.dkForm();const x=(G.dkp||[]).find(x=>!x.m[1]);if(!x)return 'no pair';const A=G.R[x.a];A.d=1;const m0=A.mor;dkTest.dkCheck();return [x.m[1],A.mor-m0,G.log.filter(n=>/同期/.test(n))[0]];}""")
  # 2 年すすめる
  out['run']=pg.evaluate("""()=>{let g=0;const b0=G.bnum;while(G.bnum<b0+12&&g++<1500){forP(()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);});if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else nextCycle();}
    return [G.bnum,(G.dkp||[]).length,G.log.filter(n=>/〔同期〕/.test(n)).slice(0,3),G.log.filter(n=>/〔打ち上げ〕|打ち上げに、/.test(n)).length];}""")
  pg.evaluate("()=>{try{closeM()}catch(e){};UI.view='rikishi';render();}");pg.wait_for_timeout(300);pg.screenshot(path=pre+'rk2.png')
  out['errs']=errs
  print(json.dumps(out,ensure_ascii=False,indent=1))
  br.close()
