# v490 ①記録タブの新着の帯と「新 n」(v489)②場所中は本場所の土地の近くの子だけ会いに行ける・行くと徳が少し下がる(4 サイズ)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else '/tmp'
def shut(pg):
  for _ in range(8):
    bt=pg.locator('button:visible',has_text='わかった')
    if bt.count()==0: bt=pg.get_by_role('button',name='OK',exact=True)
    if bt.count()==0: break
    try: bt.first.click(timeout=2000)
    except Exception: break
    pg.wait_for_timeout(200)
with sync_playwright() as p:
  b=p.chromium.launch();bad=0
  for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(1500);R={}
    R['badge']=pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;go('kiroku');go('home');
      for(let i=0;i<30;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}}
      while(G.ev.length)resolveEv(G.ev[0].id,0);go('home');for(let k=0;k<5;k++){try{closeM()}catch(e){}}
      const b=[...document.querySelectorAll('#nav button')].find(x=>x.getAttribute('onclick')==="go('kiroku')");const s=b&&b.querySelector('.bd');return s?+s.textContent:0;}""")
    pg.evaluate("()=>{UI.krT='heya';go('kiroku')}");pg.wait_for_timeout(500);shut(pg)
    R['strip']=pg.evaluate("()=>{const e=document.querySelector('.krnw b');return e?parseInt(e.textContent):0}")
    R['mbtn']=pg.evaluate("()=>{const e=document.querySelector('.krt .krnn');return e?e.textContent:''}")
    if nm in('ipadL','phone'):
      el=pg.query_selector('.krnw')
      if el: el.scroll_into_view_if_needed();pg.screenshot(path='%s/krn489_%s.png'%(out,nm))
    pg.locator('.krnw button').first.click();pg.wait_for_timeout(500);shut(pg)
    R['afterGo']=pg.evaluate("()=>[UI.krT,!!document.querySelector('.krnw'),document.body.innerText.indexOf('新しい情報はありません')<0]")
    pg.evaluate("()=>{go('home');go('kiroku')}");pg.wait_for_timeout(400);shut(pg)
    R['again']=pg.evaluate("()=>!!document.querySelector('.krnw')")
    # ② 場所中
    R['basho']=pg.evaluate("""()=>{go('home');let g=0;while(G.phase!=='basho'&&g++<40){while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else{G.ev=[];nextCycle();}}
      G.money+=500;const L=G.pros.filter(p=>p.lastV!==vWk()&&!p.r.fr);if(L.length<2)return {err:'pros'};const v=bsVenue();const nearH={東京:'埼玉',大阪:'兵庫',名古屋:'愛知',福岡:'熊本'}[v];const farH=v==='福岡'?'北海道':'鹿児島';
      const A=L[0],B=L[1];A.r.home=nearH;B.r.home=farH;const t0=G.toku;
      const vb=B.vc||0;const mb=trackPros(B.cid,'oy');const farBlocked=(B.vc||0)===vb&&/近くの子だけ/.test(mb);
      go('scout');for(let k=0;k<5;k++){try{closeM()}catch(e){}}
      const bt=[...document.querySelectorAll('button[onclick*="doTrack("]')];const bA=bt.find(x=>x.getAttribute('onclick').indexOf(A.cid)>=0),bB=bt.find(x=>x.getAttribute('onclick').indexOf(B.cid)>=0);
      const va=A.vc||0;const ma=trackPros(A.cid,'oy');const nearOk=(A.vc||0)>va&&G.toku<t0;
      return {phase:G.phase,v,farBlocked,nearOk,toku:[+t0.toFixed(2),+G.toku.toFixed(2)],btnA:bA?!bA.disabled:null,btnB:bB?bB.disabled:null,notes:document.querySelectorAll('.bsno').length};}""")
    shut(pg)
    if nm=='ipadL':pg.screenshot(path='%s/krn489_basho_%s.png'%(out,nm))
    R['post']=pg.evaluate("""()=>{let g=0;while(G.phase==='basho'&&g++<30){while(G.ev.length)resolveEv(G.ev[0].id,0);advanceDay();}while(G.ev.length)resolveEv(G.ev[0].id,0);
      const pr=G.pros.find(p=>p.lastV!==vWk());if(!pr)return 'nopros';const v0=pr.vc||0;trackPros(pr.cid,'oy');return [G.phase,(pr.vc||0)>v0];}""")
    ov=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    B=R['basho']
    ok=R['badge']>0 and R['strip']==R['badge'] and R['mbtn']=='新 %d'%R['badge'] and R['afterGo']==['med',False,True] and not R['again'] and B.get('farBlocked') and B.get('nearOk') and B.get('btnA') is not False and B.get('btnB') is not False and B.get('notes',0)>0 and R['post'][1] and ov and not errs
    bad+=0 if ok else 1;print('OK' if ok else 'NG',nm,R,ov,errs[:3]);pg.close()
  b.close();print('bad',bad)
