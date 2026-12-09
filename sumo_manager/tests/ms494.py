# v494 メディアの学生の記事の札に学校とのつきあい(関係の帯・挨拶・出稽古)(4 サイズ)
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
    R=pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);for(let k=0;k<5;k++){try{closeM()}catch(e){}}
      if(!G.ama)amaInit();const top=SCH.map(x=>x[0]).sort((a,b)=>(G.rel[b]||0)-(G.rel[a]||0)).slice(0,12);
      const U=G.ama.filter(a=>a.kind==='大'&&a.yr<=2&&!top.includes(a.sch))[0]||G.ama.find(a=>a.kind==='大');G.rel[U.sch]=6;
      const H=G.ama.filter(a=>a.kind==='高'&&a.yr>=3&&a.sch!==U.sch)[0];
      const D=G.ama.filter(a=>a.kind==='高'&&a.yr>=3&&a.sch!==U.sch&&a!==H)[0];
      mAdd('loc','近所の'+schLabel(U.sch)+'の'+U.n+'は伸びる。',{k:'amaT',aid:U.id,n:U.n,due:G.bnum+6},'答え合わせは 1 年のうち');
      mAdd('sp',schLabel(H.sch)+'の'+H.n+'、角界入りに前向き。',{k:'ama',aid:H.id,c:1},'答え合わせは卒業のとき');
      mAdd('sp',schLabel(D.sch)+'の'+D.n+'、就職が決まった。',{k:'ama',aid:D.id,c:0},'答え合わせは卒業のとき');G.media.L[0].res='miss';
      window._U=U;UI.krT='med';go('kiroku');
      return {u:U.sch,inTop:top.includes(U.sch),n:document.querySelectorAll('.msi').length,m0:G.money,r0:G.rel[U.sch]};}""")
    pg.wait_for_timeout(600);shut(pg)
    R['n']=pg.evaluate("()=>document.querySelectorAll('.msi').length")
    if nm in ('ipadL','phone'):
      pg.evaluate("()=>{const e=document.querySelector('.msi');if(e)e.closest('.mit').scrollIntoView({block:'center'})}")
      pg.screenshot(path='%s/ms494_%s.png'%(out,nm))
    card=pg.locator('.mit',has_text=R['u'] if False else '伸びる').first
    card.locator('.msi button').first.click();pg.wait_for_timeout(500);shut(pg)
    R2=pg.evaluate("""()=>{const U=window._U;const c=[...document.querySelectorAll('.mit')].find(x=>x.textContent.includes('伸びる'));const v=c&&c.querySelector('.msi b');
      UI.view='scout';render();const sp=[...document.querySelectorAll('.skc .cd')].find(x=>x.textContent.includes(schLabel(U.sch)));
      return {rel:G.rel[U.sch],pin:!!(G.relPin&&G.relPin[U.sch]),card:v?+v.textContent:null,panel:sp?+sp.querySelector('.num').textContent:null,money:G.money,wide:document.documentElement.scrollWidth<=innerWidth+1};}""")
    pg.evaluate("()=>{UI.krT='med';go('kiroku')}");pg.wait_for_timeout(300)
    wide2=pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
    ok=R['n']==2 and R2['rel']==R['r0']+5 and R2['pin'] and R2['card']==R2['rel'] and R2['panel']==R2['rel'] and abs(R['m0']-R2['money']-5)<0.01 and R2['wide'] and wide2 and not errs
    print(nm,'OK' if ok else 'NG',R,R2,errs[:2]);bad+=0 if ok else 1
    pg.close()
  b.close()
print('BAD',bad);sys.exit(1 if bad else 0)
