# v455 二人相撲の本場所(部屋対抗戦・部屋対決・読み合い・予想合戦・判官びいき・千秋楽の褒美)の通しテスト(1 ページ、addPlayer で 2 人)
# usage: python3 tp455.py 本体.html [写真の前置き]
from playwright.sync_api import sync_playwright
import sys,json
f=sys.argv[1];pre=sys.argv[2] if len(sys.argv)>2 else '/tmp/tp455_'
SETUP="""()=>{localStorage.clear();newGameReal('伊勢ヶ濱');UI.title=0;UI.start=0;G.ev=[];const hi=G.heya.findIndex(h=>h.n==='高砂');addPlayer(hi);
 let g=0;while(G.phase!=='basho'&&g++<40){forP(()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);});if(G.phase==='train')doWeek();else nextCycle();}
 return hi;}"""
FORCE="""()=>{const B=G.B;const H=[G.P[0].h,G.P[1].h];const fr=h=>B.cur.map(p=>p.find(id=>G.R[id].h===h&&G.R[id].d===0)).find(x=>x!=null);
 const a=fr(H[0]),b=fr(H[1]);if(a==null||b==null)return null;const pa=B.cur.find(p=>p.includes(a)),pb=B.cur.find(p=>p.includes(b));if(pa===pb)return [a,b];
 const oa=pa[0]===a?pa[1]:pa[0],ob=pb[0]===b?pb[1]:pb[0];B.cur=B.cur.filter(p=>p!==pa&&p!==pb);B.cur.push([a,b]);B.cur.push([oa,ob]);return [a,b];}"""
with sync_playwright() as p:
  br=p.chromium.launch();pg=br.new_page(viewport={'width':1133,'height':744});errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file://'+f);pg.wait_for_timeout(1200)
  out={}
  out['hi']=pg.evaluate(SETUP)
  out['tpy_in_PKEYS']=pg.evaluate("PKEYS.includes('tpy')")
  # 読み合いの判定
  out['rd']=pg.evaluate("""()=>{const B=G.B;const a=G.order.find(id=>G.R[id].h===G.P[0].h),b=G.order.find(id=>G.R[id].h===G.P[1].h);const T=tpTest;const r=[];
   for(const [x,y] of [['真','張'],['張','変'],['変','真'],['張','真'],['変','張'],['真','変'],['真','真'],['任','変']]){B.tac[a]={ta:x,kumi:'任'};B.tac[b]={ta:y,kumi:'任'};const v=T.rdAdv(a,b);r.push(x+y+':'+(v===a?'A':v===b?'B':'-'));}delete B.tac[a];delete B.tac[b];return r.join(' ');}""")
  # 読み合いの効き目(同じ力の力士 2 人で 1500 回)
  out['eff']=pg.evaluate("""()=>{G._adSim=1;const ids=G.order.filter(id=>G.R[id].d===0);const A=G.R[ids[10]],B2=G.R[ids[11]];
   const run=(ta,tb,x)=>{let w=0;for(let i=0;i<1500;i++){const f=x?tpTest.withX(x,()=>fight(A,B2,{tA:{ta:ta,kumi:'任'},tB:{ta:tb,kumi:'任'}})):fight(A,B2,{tA:{ta:ta,kumi:'任'},tB:{ta:tb,kumi:'任'}});if(f.w===A)w++;}return Math.round(w/15);};
   const X=(adv,t)=>({adv:adv,t:t});const r={};
   r.真張_なし=run('真','張');r.真張_あり=run('真','張',X(A.id,{[A.id]:'真',[B2.id]:'張'}));
   r.変真_なし=run('変','真');r.変真_あり=run('変','真',X(A.id,{[A.id]:'変',[B2.id]:'真'}));
   r.変張_なし=run('変','張');r.変張_あり=run('変','張',X(B2.id,{[A.id]:'変',[B2.id]:'張'}));delete G._adSim;return r;}""")
  # 部屋対決を作って 1 日進める
  pair=pg.evaluate(FORCE);out['pair']=pair
  pg.evaluate("()=>{UI.view='basho';render();}")
  out['band']=pg.evaluate("document.querySelectorAll('#app .tpband').length")
  out['top']=pg.evaluate("!!document.querySelector('#app .tpP')")
  pg.evaluate("()=>{tpTac(%d,'張')}"%pair[0]);out['tac']=pg.evaluate("G.B.tac[%d].ta"%pair[0])
  pg.evaluate("()=>{tpPick('○')}");out['pred']=pg.evaluate("JSON.stringify(G.tpy)")
  pg.evaluate("()=>{const t=tpTest.tpTarget();window._tg=t&&t.id;}")
  pg.screenshot(path=pre+'top.png')
  pg.evaluate("tpGoNx()");pg.wait_for_timeout(500);pg.screenshot(path=pre+'nx.png')
  pg.evaluate("()=>{stepDay();try{closeM()}catch(e){};UI.view='basho';render();try{closeM()}catch(e){}}")
  out['vsB']=pg.evaluate("(G.B.last||[]).filter(b=>b.tp).map(b=>[b.w,b.l,b.rdA,b.rdB,b.adv])")
  out['news']=pg.evaluate("G.log.filter(n=>/部屋対決/.test(n)).slice(0,2)")
  out['newsP1']=pg.evaluate("G.P[1].log.filter(n=>/部屋対決/.test(n)).length")
  out['resbox_hidden']=pg.evaluate("[...document.querySelectorAll('#app .tpres .tpt')].map(e=>e.textContent.slice(0,60))")
  pg.evaluate("fzAll()");pg.wait_for_timeout(1500)
  out['resbox']=pg.evaluate("[...document.querySelectorAll('#app .tpres .tpt')].map(e=>e.textContent.slice(0,160))")
  out['score']=pg.evaluate("document.querySelector('#app .tpP .tpk').textContent")
  out['score_calc']=pg.evaluate("[tpTest.wTo(G.P[0].h,G.B.day),tpTest.wTo(G.P[1].h,G.B.day)]")
  out['predrec']=pg.evaluate("tpTest.predRec(G.P[0].h,G.B.day)")
  pg.evaluate("document.querySelector('#app .tpres').scrollIntoView({block:'center'})");pg.screenshot(path=pre+'res.png')
  # 判官びいき:相手の部屋の勝ちを消して差をつける
  out['hb']=pg.evaluate("""()=>{const B=G.B,h=G.P[1].h;for(const id in B.rec)if(G.R[id].h===h)B.rec[id].res=B.rec[id].res.map(x=>x&&x.r==='○'?{o:x.o,r:'●',k:x.k}:x);
   const r=G.order.map(i=>G.R[i]).find(x=>x.h===h&&!B.rec[x.id].ky);const m0=r.mor=50;stepDay();try{closeM()}catch(e){};return [B.tpHb===h,r.mor>m0-5];}""")
  # 千秋楽
  r0=pg.evaluate("[G.rep,G.money,G.P[1].rep,G.P[1].money]")
  pg.evaluate("()=>{let g=0;while(G.phase==='basho'&&g++<20){stepDay();try{closeM()}catch(e){}}}")
  out['end']=pg.evaluate("[G.phase,JSON.stringify(G.last.tp),G.log.filter(n=>/部屋対抗戦|予想合戦/.test(n)).slice(0,3)]")
  out['rew']=[r0,pg.evaluate("[G.rep,G.money,G.P[1].rep,G.P[1].money]")]
  pg.evaluate("()=>{try{closeM()}catch(e){};bashoEndModal()}");pg.wait_for_timeout(300)
  out['modal']=pg.evaluate("(document.querySelector('#mbox .tpe')||{}).textContent||null")
  pg.screenshot(path=pre+'end.png')
  out['errs']=errs
  print(json.dumps(out,ensure_ascii=False,indent=1))
  br.close()
