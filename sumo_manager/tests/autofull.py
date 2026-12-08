# v470 自動プレイ(ページ全体)。tests/auto.js は本体の前半しか読み込まないので、後から足した機能も動かすためにページ全体で回す。
# 使い方: python3 tests/autofull.py 本体.html 年数 種 [出力.json]
import sys,json,time
from playwright.sync_api import sync_playwright
F=sys.argv[1];YRS=int(sys.argv[2]) if len(sys.argv)>2 else 40;SEED=int(sys.argv[3]) if len(sys.argv)>3 else 1;OUT=sys.argv[4] if len(sys.argv)>4 else None
JS=r"""
window.AF={};
AF.init=function(seed,heya){let x=(seed>>>0)||1;Math.random=()=>{x=(x*1103515245+12345)%2147483648;return x/2147483648;};AF.rnd=Math.random;
 localStorage.clear();newGameReal(heya||'高田川');UI.title=0;try{closeM()}catch(e){}
 window.render=function(){};window.save=function(){};/* 画面と保存は省く(速さのため) */
 AF.s={err:0,errs:[],yoko:[],own:[],tr:[],atmo:[],jin:[],sek:[],ev:{},scand:0,top:99,yu:0,b:0,mk:[]};};
AF.basho=function(){const rnd=AF.rnd,s=AF.s;
 try{let g=G;
  if(g.phase==='train'){for(let w=0;w<6&&G.phase==='train';w++){g=G;
    if(g.wk===2&&g.pros&&g.pros.length){for(const p of g.pros.slice(0,4)){if(ownAll().length<cap()-1)offerPros(p.cid,1);}}
    G.ev=G.ev||[];let k=0;while(G.ev.length&&k++<20){const e=G.ev[0];s.ev[e.k]=(s.ev[e.k]||0)+1;const E=EVT[e.k];let n=2;try{const c=E&&(typeof E.c==='function'?E.c(e):E.c);n=c?c.length:2;}catch(x){}resolveEv(e.id,e.k==='shokei'?0:Math.floor(rnd()*n));}
    doWeek();}}
  let k=0;while(G.phase==='basho'&&k++<40)advanceDay();
  g=G;let guard=0;
  while(g.ev.length&&guard++<50){const e=g.ev[0];s.ev[e.k]=(s.ev[e.k]||0)+1;if(e.k==='scand')s.scand++;const E=EVT[e.k];let n=2;try{const c=E&&(typeof E.c==='function'?E.c(e):E.c);n=c?c.length:2;}catch(x){}resolveEv(e.id,e.k==='shokei'?0:Math.floor(rnd()*n));}
  const o=own();s.own.push(o.length);s.atmo.push(atmo());if(g.jin!=null)s.jin.push(g.jin);o.forEach(r=>s.tr.push(r.tr));
  s.yoko.push(g.order.filter(id=>g.R[id].t==='Y').length);s.sek.push(o.filter(r=>r.d<=1).length);
  o.forEach(r=>{if(r.d===0)s.top=Math.min(s.top,r.pos);});s.b++;
  if(!nextCycle()){G.ev=[];nextCycle();}
 }catch(e){s.err++;if(s.errs.length<5)s.errs.push(String(e&&e.stack||e).slice(0,400));try{if(G.phase==='post'){G.ev=[];nextCycle();}}catch(x){}}
 return G.over?1:0;};
AF.out=function(){const s=AF.s,g=G;const mean=a=>a.reduce((x,y)=>x+y,0)/Math.max(1,a.length);
 const hist=a=>{const h=[0,0,0,0,0];a.forEach(x=>h[Math.min(4,Math.floor(x/20))]++);return h.map(x=>Math.round(x*100/Math.max(1,a.length)));};
 const R=Object.values(g.R);const mine=R.filter(r=>r.h===ME()||(r.ret&&r.hh===ME()));
 return {err:s.err,errs:s.errs,b:s.b,yokoAvg:+mean(s.yoko).toFixed(2),yoko0:Math.round(s.yoko.filter(x=>x===0).length*100/Math.max(1,s.yoko.length)),
  ownAvg:+mean(s.own).toFixed(1),sekAvg:+mean(s.sek).toFixed(2),trAvg:+mean(s.tr).toFixed(1),trHist:hist(s.tr),atmo:+mean(s.atmo).toFixed(1),jin:s.jin.length?+mean(s.jin).toFixed(1):null,
  scand:s.scand,ev:s.ev,heyaN:g.heya.length,total:g.order.length,money:Math.round(g.money),over:!!g.over,
  tkAvg:+mean(own().map(r=>tkOf(r).v)).toFixed(1),kyMd:own().reduce((a,r)=>{const m=tkOf(r).md||'-';a[m]=(a[m]||0)+1;return a;},{}),
  myYu:own().reduce((a,r)=>a+((r.yu&&r.yu[0])||0),0)};};
"""
with sync_playwright() as p:
  br=p.chromium.launch();pg=br.new_page();errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
  pg.goto('file://'+F);pg.wait_for_timeout(1500);t0=time.time()
  pg.evaluate("(a)=>{(0,eval)(a[0]);AF.init(a[1]);}",[JS,SEED])
  for y in range(YRS):
    ov=pg.evaluate("()=>{let o=0;for(let i=0;i<6;i++){o=AF.basho();if(o)break;}return o;}")
    if ov:break
  out=pg.evaluate("AF.out()");out['sec']=round(time.time()-t0);out['file']=F.split('/')[-1];out['yrs']=YRS;out['seed']=SEED;out['pageerrors']=errs[:5]
  br.close()
s=json.dumps(out,ensure_ascii=False);print(s)
if OUT:open(OUT,'w').write(s)
