# v493 取組の動画:肩から手までの長さが上限(体の半分の幅の 1.6 倍)を超えないか。使い方: python3 tests/te493.py 本体.html 番数
import sys,json
from playwright.sync_api import sync_playwright
f=sys.argv[1];N=int(sys.argv[2])
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+f);pg.wait_for_timeout(1000)
  pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);while(G.phase==='train')doWeek();
   window.ML=[];const d0=dhPose;dhPose=function(g,p,q,st,ph,pu,fa,fx){const r=d0.apply(this,arguments);try{const h=+g.dataset.h;const a=g.querySelector('.a1'),c=g.querySelector('.a2');const sh=(e,sg)=>Math.hypot(+e.getAttribute('x2')-h*.3,+e.getAttribute('y2')-sg*h*.75);const L=(fx&&fx.lie>0)?0:Math.max(sh(a,-1),sh(c,1))/h;const dist=Math.hypot(q[0]-p[0],q[1]-p[1])*135/h;ML.push([st,+L.toFixed(2),+dist.toFixed(2),fx&&fx.slapper?1:0,fx&&fx.mv||'']);}catch(e){}return r;};}""")
  res=[]
  for i in range(N):
    b2=pg.evaluate("""()=>{const R=Object.values(G.R).filter(r=>!r.ret&&r.d<=1);for(let i=0;i<100;i++){const a=R[Math.floor(Math.random()*R.length)],o=R[Math.floor(Math.random()*R.length)];if(a===o)continue;const f=fight(a,o,{day:5,big:false,tA:null,tB:null,nar:true});return {w:f.w.id,l:f.l.id,k:f.k,day:5,nar:f.nar,ev:f.ev,a:a.id,big:false};}}""")
    pg.evaluate("(b)=>{ML.length=0;UI.dhO=[b];fsOpen('o',0);}",b2);pg.wait_for_timeout(16000)
    ml=pg.evaluate("()=>ML.slice()")
    st={}
    for s,L,d,sl,mv in ml:
      k=s+('/'+mv if mv else '')+('/sl' if sl else '')
      e=st.setdefault(k,[0,0,0]);e[0]=max(e[0],L);e[1]+=1;e[2]=max(e[2],d)
    res.append((b2['k'],{k:(round(v[0],2),v[1],round(v[2],1)) for k,v in st.items()}))
    print(b2['k'],res[-1][1],flush=True)
    pg.evaluate("()=>{try{fsClose()}catch(e){};try{closeM()}catch(e){}}")

  mx=max(v[0] for k,d in res for v in d.values())
  print('max',mx,'errs',errs[:2]);bad=1 if mx>1.61 or errs else 0;print('BAD' if bad else 'PASS');sys.exit(bad)
