# v455 二人相撲:部屋対決を「一緒に土俵で見る」の通しテスト(2 ページ、#mpmock)
# 親が部屋対決の「土俵で見る」を押す → 子に「一緒に見ますか?」→ 子が「一緒に見る」→ 10 秒後に 2 台同時に再生が始まるか。
# 2 回目:子が返事をしないとき、30 秒で親だけ再生。子の予想が親の世界に届くか。
from playwright.sync_api import sync_playwright
import sys,json,time
f=sys.argv[1];pre=sys.argv[2] if len(sys.argv)>2 else '/tmp/tp455mp_'
WATCH="""()=>{window._pl=0;const t=setInterval(()=>{if(document.getElementById('fsov')||document.querySelector('#mdl.on #mbox .dhbox')){window._pl=Date.now();clearInterval(t);}},50);}"""
with sync_playwright() as p:
  b=p.chromium.launch();ctx=b.new_context(viewport={'width':1133,'height':744});errs=[];out={}
  host=ctx.new_page();host.on('pageerror',lambda e:errs.append('H:'+str(e)))
  host.goto('file://'+f+'#mpmock');host.evaluate("localStorage.clear()");host.reload();host.wait_for_timeout(800)
  host.evaluate("()=>{UI.mpNew=1;newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;UI.view='home';render();}")
  host.wait_for_function("()=>G&&G.mp&&G.mp.id",timeout=15000);code=host.evaluate("G.mp.id");hi=host.evaluate("G.heya.findIndex(h=>h.n==='高砂')")
  guest=ctx.new_page();guest.on('pageerror',lambda e:errs.append('G:'+str(e)))
  guest.goto('file://'+f+'#mpmock');guest.wait_for_timeout(800)
  guest.evaluate("id=>mpJoin(id)",code);guest.wait_for_function("()=>UI.mpGuest&&MPG.id",timeout=15000);guest.evaluate("i=>mpPick(i)",hi)
  host.wait_for_function("()=>G.mp.gh>0&&G.P&&G.P.length===2",timeout=15000)
  guest.wait_for_function("()=>mpIsP()",timeout=20000)
  n=host.evaluate("G.mp.n")
  for i in range(8):
    if host.evaluate("G.phase==='basho'"):break
    guest.evaluate("closeM&&closeM();while(G.ev.length)resolveEv(G.ev[0].id,0);doToBasho()");host.evaluate("closeM&&closeM();while(G.ev.length)resolveEv(G.ev[0].id,0);doToBasho()")
    n+=1;host.wait_for_function("()=>G.mp.n>=%d"%n,timeout=20000);guest.wait_for_function("()=>MPG.n>=%d"%n,timeout=20000)
  out['phase']=host.evaluate("G.phase")
  # 子の予想と作戦
  out['gpick']=guest.evaluate("(()=>{UI.view='basho';render();tpPick('●');return JSON.stringify(G.tpy);})()")
  for d in range(4):
    guest.evaluate("stepDay()");host.evaluate("stepDay()");n+=1
    host.wait_for_function("()=>G.mp.n>=%d"%n,timeout=20000);guest.wait_for_function("()=>MPG.n>=%d"%n,timeout=20000)
    if host.evaluate("(G.B.last||[]).some(b=>b.tp&&!b.fus)"):break
  out['day']=host.evaluate("G.B.day")
  out['host_sees_guest_pred']=host.evaluate("JSON.stringify(G.P[pI(G.mp.gh)].tpy||null)")
  for pg in (host,guest):pg.evaluate("()=>{try{closeM()}catch(e){};try{localStorage.setItem('sumoFz','0')}catch(e){};UI.view='basho';render();}")
  out['vs']=host.evaluate("(G.B.last||[]).filter(b=>b.tp&&!b.fus).length")
  host.screenshot(path=pre+'host_basho.png')
  # 1 回目:一緒に見る
  for pg in (host,guest):pg.evaluate(WATCH)
  ix=host.evaluate("(()=>{const L=UI.dhO||[];return L.findIndex(b=>b&&b.tp&&!b.fus);})()");out['ix']=ix
  if ix<0:
    host.evaluate("(()=>{const b=G.B.last.find(b=>b.tp&&!b.fus);UI.dhO=(UI.dhO||[]).concat([b]);})()");ix=host.evaluate("UI.dhO.length-1")
  host.evaluate("dhOpen('o',%d)"%ix)
  out['asked']=host.evaluate("!!tpTest.MPW.out&&document.querySelector('#mbox').textContent.slice(0,40)")
  guest.wait_for_function("()=>/一緒に土俵で見ますか/.test(document.querySelector('#mbox').textContent)&&document.getElementById('mdl').classList.contains('on')",timeout=15000)
  guest.screenshot(path=pre+'guest_invite.png')
  guest.evaluate("mpwYes()");guest.wait_for_timeout(1500);guest.screenshot(path=pre+'guest_cd.png')
  host.wait_for_function("()=>!!document.getElementById('mpwc')&&/同時/.test(document.querySelector('#mbox').textContent)",timeout=10000);host.screenshot(path=pre+'host_cd.png')
  host.wait_for_function("()=>window._pl>0",timeout=20000);guest.wait_for_function("()=>window._pl>0",timeout=20000)
  t1,t2=host.evaluate("window._pl"),guest.evaluate("window._pl");out['sync_ms']=abs(t1-t2)
  host.wait_for_timeout(800);host.screenshot(path=pre+'host_play.png');guest.screenshot(path=pre+'guest_play.png')
  out['same_bout']=[host.evaluate("(document.querySelector('#fsov')||document.querySelector('#mbox')).textContent.slice(0,30)"),guest.evaluate("(document.querySelector('#fsov')||document.querySelector('#mbox')).textContent.slice(0,30)")]
  for pg in (host,guest):pg.evaluate("()=>{try{fsClose()}catch(e){};try{closeM()}catch(e){}}")
  # 2 回目:子が返事をしない → 30 秒で親だけ
  for pg in (host,guest):pg.evaluate(WATCH)
  t0=time.time();host.evaluate("mpwAsk(G.B.last.find(b=>b.tp&&!b.fus))")
  guest.wait_for_function("()=>/一緒に土俵で見ますか/.test(document.querySelector('#mbox').textContent)",timeout=15000)
  host.wait_for_function("()=>window._pl>0",timeout=40000);out['solo_after_s']=round(time.time()-t0,1)
  guest.wait_for_timeout(1500);out['guest_after_solo']=[guest.evaluate("window._pl"),guest.evaluate("document.getElementById('mdl').classList.contains('on')")]
  out['errs']=errs
  print(json.dumps(out,ensure_ascii=False,indent=1))
  b.close()
