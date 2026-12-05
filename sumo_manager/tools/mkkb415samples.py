# 見本 kb415:g=f+本場所の札(赤み)も藍色、h=f+本場所の札の赤みをなくしてほかの週と同じ色(本場所中はいまの週なので藍色)(ダルマさん「赤みの場所表示」)。kb414:f=選んでいる小さなタブと、いまの週の札だけ藍色(ダルマさん「選択中のボタンのみ」)。もとは kb413(kb412 の続き。ダルマさん「この先の予定はボタンのみ青にする サンプル」):d=予定の枠はそのまま・週の札だけ藍色、e=d+「1 年の予定」ボタンも藍色。もとは kb412:稽古タブの茶色の所を、最初の画面と同じ藍色に(ダルマさん 12-05「ブラウンの部分をトップページと同じ青にする サンプル」)
# usage: python3 tools/mkkb412samples.py → samples/kb412{0,a,b,c}_mini.png
import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/sumo_manager_v408.html'
I='18,32,58'
BASE=('html body .ktabs button.on{background:rgb(I)!important}'
 'html body .kcst{background:rgba(I,.6)!important;border-color:#3a5078!important}'
 'html body .kcst .cwk{background:rgba(I,.35)!important;border-color:#3a5078!important}'
 'html body .kcst .cwk.bs{background:rgba(60,40,80,.5)!important}'
 'html body .kenv,html body .kwho{background:rgb(I)!important;border-color:#3a5078!important}')
BASE2=BASE.replace('html body .kcst{background:rgba(I,.6)!important;border-color:#3a5078!important}','').replace('html body .kcst .cwk{background:rgba(I,.35)!important','html body .kcst .cwk{background:rgb(I)!important').replace('html body .kcst .cwk.bs{background:rgba(60,40,80,.5)!important}','html body .kcst .cwk.bs{background:linear-gradient(rgba(224,88,60,.18),rgba(224,88,60,.18)),rgb(I)!important}html body .kcst .cwk.past{opacity:.55}')
V={'0':'',
 'd':BASE2,
 'f':'html body .ktabs button.on{background:rgb(I)!important}html body .kcst .cwk.now{background:rgb(I)!important;opacity:1!important}',
 'g':'html body .ktabs button.on{background:rgb(I)!important}html body .kcst .cwk.now{background:rgb(I)!important;opacity:1!important}html body .kcst .cwk.bs{background:rgb(I)!important}',
 'h':'html body .ktabs button.on{background:rgb(I)!important}html body .kcst .cwk.now{background:rgb(I)!important;opacity:1!important}html body .kcst .cwk.bs:not(.now){background:var(--paper)!important}',
 'e':BASE2+'html body .kcst .btn{background:rgb(I)!important;border-color:#3a5078!important}',
 'a':BASE,
 'b':BASE+'html body #app>.pn,html body #app .ktabs~.pn{background:linear-gradient(180deg,rgba(I,.55),rgba(I,.35))!important;border-color:#3a5078!important}',
 'c':BASE.replace('rgb(I)','rgb(36,58,98)').replace('rgba(I,.6)','rgba(36,58,98,.6)').replace('rgba(I,.35)','rgba(36,58,98,.35)'),
}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,css in [(k,v) for k,v in V.items() if k in ('g','h')]:
      pg=await b.new_page(viewport={'width':1133,'height':744})
      await pg.goto(F);await pg.wait_for_timeout(1200)
      await pg.evaluate("()=>{newGameReal('木瀬');G.phase='train';G.wk=3;UI.title=false;UI.start=null;UI.view='keiko';G.ev=[];render();try{closeM()}catch(e){}}")
      if css: await pg.evaluate("(c)=>document.head.insertAdjacentHTML('beforeend','<style>'+c+'</style>')",css.replace('I',I) if True else css)
      await pg.wait_for_timeout(400)
      await pg.screenshot(path='samples/kb415%s_mini.png'%k);await pg.close()
    await b.close()
asyncio.run(main())
