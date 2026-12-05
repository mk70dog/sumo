# v412:実在の部屋・独立・二人相撲の親で始めると 2027 年初場所の稽古 第 1 週から
import asyncio,sys
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/'+(sys.argv[1] if len(sys.argv)>1 else 'sumo_manager_v412.html')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();err=[]
    pg=await b.new_page(viewport={'width':1133,'height':744});pg.on('pageerror',lambda e:err.append(str(e)))
    await pg.goto(F+'#mpmock');await pg.wait_for_timeout(1500)
    st="[bname(G.bnum),G.phase,G.wk,G.ev.map(e=>e.k),G.log.slice(0,2).map(t=>t.slice(0,70)),own().length,G.log.some(t=>t.includes('番付発表へ進む」を押すと'))]"
    for h in ['木瀬','伊勢ヶ濱','式秀']:
      print('実在',h,await pg.evaluate("(h)=>{localStorage.clear();newGameReal(h);return "+st+";}",h))
    print('画面から',await pg.evaluate("()=>{localStorage.clear();UI.title=true;document.body.insertAdjacentHTML('beforeend','<input id=r_h value=木瀬><input id=r_t value=押>');doStartReal();return "+st+"+'|'+UI.view;}"))
    print('独立',await pg.evaluate("()=>{localStorage.clear();const x=dokList()[0];const ws=dokWs(x).slice(0,2).map(w=>w.n);newGameDok(x.n,ws);return "+st+".concat([G.dok&&G.dok.from]);}"))
    print('二人相撲の親',await pg.evaluate("async()=>{localStorage.clear();UI.mpNew=1;newGameReal('木瀬');await new Promise(r=>setTimeout(r,800));return "+st+".concat([!!G.mp,G.mp&&G.mp.role]);}"))
    print('架空の部屋',await pg.evaluate("()=>{localStorage.clear();newGame('東雲','東雲','東','押',2,40);return [bname(G.bnum),G.phase,G.wk];}"))
    # 1 週進めてみる
    print('1 週',await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');G.ev=[];doWeek();return [bname(G.bnum),G.phase,G.wk];}"))
    print('errors',err);await b.close()
asyncio.run(main())
