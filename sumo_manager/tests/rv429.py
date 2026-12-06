import sys,asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744})
    await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(900)
    await pg.evaluate("""()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];
      const h2=Object.keys(G.heya).map(Number).find(h=>h!==ME()&&!G.heya[h].closed);addPlayer(h2);
      const ot=G.P.find((P,i)=>i!==(G.PA||0));window._ot=ot;ot.pros=(ot.pros||[]).concat(G.pros.slice(0,2).map(p=>JSON.parse(JSON.stringify(p))));
      ot.pros.forEach(q=>q.vlog=[]);go('scout');}""")
    await pg.wait_for_timeout(700)
    a=await pg.evaluate("()=>document.querySelectorAll('.nr.nc .trk').length")
    await pg.evaluate("()=>{const q=_ot.pros[_ot.pros.length-1];q.vlog=[{first:1},{g:'C'}];UI.view='x';go('scout');}")
    await pg.wait_for_timeout(700)
    c=await pg.evaluate("()=>document.querySelectorAll('.nr.nc .trk').length")
    print('未訪問',a,'1人訪問',c)
    await b.close()
asyncio.run(main())
