# v497 注目の選手の「おすすめ作戦」スイッチ(4 サイズ):押すとオン・その日の作戦がおすすめに・次の日も・自分で変えたらその日はそのまま・オフで止まる・次の場所も続く
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp'
SET="""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;window._st=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}};
 while(G.phase!=='basho')_st();const L=Object.values(G.R).filter(r=>r.h===ME()&&!r.ret).sort((a,b)=>(a.rk||0)-(b.rk||0));G.oshi=L.slice(0,3).map(r=>r.id);_st();while(G.ev.length)resolveEv(G.ev[0].id,0);
 for(let k=0;k<5;k++){try{closeM()}catch(e){}}go('basho');window.scrollTo(0,0);return G.oshi;}"""
def shut(pg):
  for _ in range(8):
    bt=pg.locator('button:visible',has_text='わかった')
    if bt.count()==0: bt=pg.get_by_role('button',name='OK',exact=True)
    if bt.count()==0: break
    try: bt.first.click(timeout=2000)
    except Exception: break
    pg.wait_for_timeout(200)
bad=0
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(1500)
    ids=pg.evaluate(SET);pg.wait_for_timeout(600);shut(pg)
    n0=pg.locator('.ossw').count()
    # 札に明日の取組がある人を選ぶ
    k=pg.evaluate("(ids)=>{const B=G.B;return ids.findIndex(id=>(B.cur||[]).some(x=>x[0]===id||x[1]===id));}",ids)
    if k<0: k=0
    pg.locator('.ossw').nth(k).click();pg.wait_for_timeout(500);shut(pg)
    R=pg.evaluate("""(id)=>{const B=G.B,a=G.R[id];const o=(B.cur||[]).find(x=>x[0]===id||x[1]===id);let best=null,cur=null;if(o){const R=adSim(a,G.R[o[0]===id?o[1]:o[0]]);best=R.best;cur=adCur(a);}
      const sw=document.querySelectorAll('.ossw')[%d];const card=sw.closest('.osbc');const nm=card.querySelector('.osbh b').getBoundingClientRect(),sr=sw.getBoundingClientRect();
      return {on:a.recT,best,cur,note:!!card.querySelector('.osrn'),overlap:!(nm.right<=sr.left||nm.bottom<=sr.top),day:B.day,recD:B.recD&&B.recD[id]};}"""%k,ids[k])
    if nm in ('ipadL','phone'): pg.locator('.osband').screenshot(path='%s/os497_%s.png'%(out,nm))
    # 次の日
    R2=pg.evaluate("""(id)=>{const a=G.R[id];_st();while(G.ev.length)resolveEv(G.ev[0].id,0);const B=G.B;const o=(B.cur||[]).find(x=>x[0]===id||x[1]===id);let ok=null;
      if(o){const R=adSim(a,G.R[o[0]===id?o[1]:o[0]]);ok=adCur(a)===R.best;
        /* 自分で変える */const other=['真','受','Y'].find(t=>t!==R.best);adSet(id,other);render();const kept=adCur(a)===other;return {ok,kept,day:B.day};}
      return {ok:'nobout',day:B.day};}""",ids[k])
    # オフにして次の日
    R3=pg.evaluate("""(id)=>{osRecTog(id);const a=G.R[id];const before=JSON.stringify(G.B.tac[id]||null);_st();while(G.ev.length)resolveEv(G.ev[0].id,0);return {off:!a.recT,recD:G.B.recD[id],day:G.B.day};}""",ids[k])
    # 次の場所まで(オンにして)
    R4=pg.evaluate("""(id)=>{const a=G.R[id];a.recT=1;let g=0;while(G.phase==='basho'&&g<40){_st();g++;}g=0;while(G.phase!=='basho'&&g<60){_st();g++;}if(G.phase==='basho'&&G.B.day<1){_st();}while(G.ev.length)resolveEv(G.ev[0].id,0);
      const B=G.B;const o=(B.cur||[]).find(x=>x[0]===id||x[1]===id);if(!o)return {nb:1};const R=adSim(a,G.R[o[0]===id?o[1]:o[0]]);return {ok:adCur(a)===R.best,bn:G.bnum};}""",ids[k])
    wide=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    ok=n0==3 and R['on']==1 and (R['best'] is None or R['cur']==R['best']) and R['note'] and not R['overlap'] and R2.get('ok') in (True,'nobout') and R2.get('kept',True) and R3['off'] and R3['recD']!=R3['day']+1 and R4.get('ok',True) and wide and not errs
    print(nm,'OK' if ok else 'NG',n0,R,R2,R3,R4,errs[:2]);bad+=0 if ok else 1
    pg.close()
  b.close()
print('BAD',bad);sys.exit(1 if bad else 0)
