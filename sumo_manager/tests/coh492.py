# v492 部屋付き親方:決まるまで「雇う」が出ない・話を持ちかける→週の終わりに返事→決まったら雇う(迎える)(4 サイズ)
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
bad=0
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('ipad944',944,630),('ipadL',1180,820),('ipadP',820,1180),('phone',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(1500)
    pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);for(let k=0;k<5;k++){try{closeM()}catch(e){}};go('staff');stTab('hire')}")
    pg.wait_for_timeout(900);shut(pg)
    R={}
    R['noHire']=pg.evaluate("()=>[...document.querySelectorAll('.card.xco')].map(c=>[...c.querySelectorAll('button')].map(x=>x.textContent))")
    R['direct']=pg.evaluate("()=>{const s=G.market.find(x=>x.role==='co');return hireStaff(s.sid).slice(0,10)}")
    # 話を持ちかける(ボタンを押す)
    pg.locator('.card.xco .btn.offer').first.click();pg.wait_for_timeout(300);shut(pg)
    R['wait']=pg.evaluate("()=>{const c=document.querySelector('.card.xco .xst');return c?c.className:''}")
    # 返事:必ず決まるようにして週を進める
    R['ans']=pg.evaluate("""()=>{const s=G.market.find(x=>x.coSt&&x.coSt.t==='w');window._sid=s.sid;const r0=Math.random;Math.random=()=>0;try{coAnswer();}finally{Math.random=r0;}render();return coState(s)}""")
    pg.wait_for_timeout(900);shut(pg)
    R['okCard']=pg.evaluate("()=>{const c=[...document.querySelectorAll('.card.xco')].find(c=>c.querySelector('.xst.ok'));return c?[...c.querySelectorAll('button')].map(x=>x.textContent):null}")
    if nm in ('ipadL','phone'):
      pg.evaluate("()=>{const c=document.querySelector('.card.xco').closest('.pn');c.id='shotpn'}")
      pg.locator('#shotpn').screenshot(path='%s/coh492_%s.png'%(out,nm))
    n0=pg.evaluate("()=>G.staff.filter(x=>x.role==='co').length")
    pg.locator('.btn.hireok').first.click();pg.wait_for_timeout(300);shut(pg)
    R['hired']=pg.evaluate("()=>G.staff.filter(x=>x.role==='co').length")-n0
    # 返事の割合(見込みどおりか)
    R['dist']=pg.evaluate("""()=>{const c={ok:0,s:0,no:0};for(let i=0;i<400;i++){const s=JSON.parse(JSON.stringify(G.market.find(x=>x.role==='co')||{role:'co',n:'仮',sk:{}}));s.sid=90000+i;s.coSt={t:'w',wk:-1};G.market.push(s);const a=coAcc(s);coAnswer();const q=G.market.find(x=>x.sid===s.sid);if(!q)c.no++;else if(q.coSt.t==='ok')c.ok++;else c.s++;G.market=G.market.filter(x=>x.sid!==s.sid);c.p=+a.toFixed(2);}return c}""")
    R['wide']=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    ok=all('雇う' not in ''.join(x) and any('話を持ちかける' in y for y in x) for x in R['noHire']) and R['direct'].startswith('まだ話が') and 'wait' in R['wait'] and R['ans']=='ok' and R['okCard'] and '雇う(迎える)' in R['okCard'] and R['hired']==1 and R['wide'] and not errs
    print(nm,'OK' if ok else 'NG',R,errs[:3]);bad+=0 if ok else 1
    pg.close()
  b.close()
print('BAD',bad);sys.exit(1 if bad else 0)
