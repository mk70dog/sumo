# v489 ①記録タブの新着の帯と「新 n」②場所中は新弟子に会いに行けない(4 サイズ)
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
      G.money+=500;const pr=G.pros.find(p=>p.lastV!==vWk());const v0=pr&&pr.vc||0;const m=pr?trackPros(pr.cid,'oy'):'nopros';const ok=pr&&(pr.vc||0)===v0;go('scout');for(let k=0;k<5;k++){try{closeM()}catch(e){}}
      const bt=[...document.querySelectorAll('button[onclick*="doTrack("]')];return {phase:G.phase,blocked:ok&&/協会の仕事/.test(m),btns:bt.length,dis:bt.every(x=>x.disabled),note:!!document.querySelector('.bsno')};}""")
    shut(pg)
    if nm=='ipadL':pg.screenshot(path='%s/krn489_basho_%s.png'%(out,nm))
    R['post']=pg.evaluate("""()=>{let g=0;while(G.phase==='basho'&&g++<30){while(G.ev.length)resolveEv(G.ev[0].id,0);advanceDay();}while(G.ev.length)resolveEv(G.ev[0].id,0);
      const pr=G.pros.find(p=>p.lastV!==vWk());if(!pr)return 'nopros';const v0=pr.vc||0;trackPros(pr.cid,'oy');return [G.phase,(pr.vc||0)>v0];}""")
    ov=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    B=R['basho']
    ok=R['badge']>0 and R['strip']==R['badge'] and R['mbtn']=='新 %d'%R['badge'] and R['afterGo']==['med',False,True] and not R['again'] and B['blocked'] and B['dis'] and B['note'] and R['post'][1] and ov and not errs
    bad+=0 if ok else 1;print('OK' if ok else 'NG',nm,R,ov,errs[:3]);pg.close()
  b.close();print('bad',bad)
