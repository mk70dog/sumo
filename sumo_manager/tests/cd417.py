# v410 二人相撲の知らせと数え下げ(1 台の中でまねる)
import asyncio,sys
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/'+(sys.argv[1] if len(sys.argv)>1 else 'sumo_manager_v410.html')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();err=[]
    pg=await b.new_page(viewport={'width':1133,'height':744});pg.on('pageerror',lambda e:err.append(str(e)))
    await pg.goto(F+'#mpmock');await pg.wait_for_timeout(1500)
    print('mock',await pg.evaluate("!!MPT.mock"))
    # --- 親:子が先に準備 ---
    r=await pg.evaluate("""()=>{newGameReal('木瀬');G.phase='train';G.wk=3;UI.title=false;UI.start=null;G.ev=[];UI.view='home';render();try{closeM()}catch(e){}
      const gh=G.heya.findIndex((h,i)=>i>0&&!h.closed);G.mp={role:'host',id:'T1',gh:gh,n:3,hReady:0,act:null};
      window.__hr=[];mpHostReady=function(k){__hr.push(k);G.mp.hReady=1;};
      MP.peer={n:3,ready:1,since:Date.now()-2000,act:'doWeekUI'};cdTick();
      const box=document.querySelector('.cdm'),bd=document.querySelector('.cda');
      return [!!box,box&&box.textContent.slice(0,60),!!bd,bd&&bd.textContent,mpWaitMs()/60000];}""")
    print('親 知らせ',r)
    await pg.screenshot(path='/tmp/cd_host.png')
    r=await pg.evaluate("""()=>{cdClose();G.mp.gSeen=Date.now()-6*60000;MP.peer.since=Date.now()-6*60000;cdTick();return [__hr,!!document.querySelector('.cdm'),G.news?G.news.slice(-1):(G.ev||[]).length];}""")
    print('親 5 分たった',r)
    r=await pg.evaluate("""()=>{cdTick();return [!!document.querySelector('.cda')];}""")
    print('親 準備したら丸が消える',r)
    # --- 書き込みに since・wait が入るか ---
    r=await pg.evaluate("""async()=>{G.mp.hReady=1;G.mp.since=12345;await MPT.write('T9',{'host.json':JSON.stringify({n:3,ready:1})});return localStorage.getItem('mpmock_T9_host.json');}""")
    print('host.json',r)
    # --- 子:親が先に準備 ---
    r=await pg.evaluate("""()=>{G.mp=null;UI.mpGuest=1;MPG.id='T2';MPG.n=5;MPG.ready=0;mpIsP=()=>true;window.__gr=[];
      MPG.host={n:5,ready:1,since:Date.now()-65000,wait:300000,act:'doToBasho'};CD417.shown='';cdTick();
      const box=document.querySelector('.cdm'),bd=document.querySelector('.cda');return [!!box,box&&box.textContent.slice(0,80),bd&&bd.textContent];}""")
    print('子 知らせ',r)
    await pg.screenshot(path='/tmp/cd_guest.png')
    r=await pg.evaluate("""async()=>{const g0=mpGuestReady;document.querySelector('.cdm .s').click();await new Promise(r=>setTimeout(r,300));return [MPG.ready,MPG.act,!!document.querySelector('.cdm'),MPG.rSince>0];}""")
    print('子 準備完了',r)
    r=await pg.evaluate("""async()=>{await MPT.write('T8',{'guest.json':JSON.stringify({gh:3,n:5,ready:1})});return localStorage.getItem('mpmock_T8_guest.json');}""")
    print('guest.json',r)
    r=await pg.evaluate("""()=>{MPG.ready=0;MPG.host.wait=0;CD417.shown='';cdTick();return [!!document.querySelector('.cda'),!!document.querySelector('.cdm')];}""")
    print('待たない→出ない',r)
    print('errors',err);await b.close()
asyncio.run(main())
