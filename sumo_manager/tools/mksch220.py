# v220 の見本:新弟子の画面の説明(閉じたとき・開いたとき)。iPad 横・スマホ、漆黒・金
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,(w,h) in {'':(1133,744),'_phone':(390,844)}.items():
    pg=b.new_page(viewport={'width':w,'height':h});pe=[];pg.on('pageerror',lambda e:pe.append(str(e)))
    pg.goto('file://'+f);pg.evaluate("()=>{localStorage.clear();localStorage.setItem('sumoSkin','urushik');}");pg.goto('file://'+f)
    pg.evaluate("()=>{newGameReal('伊勢ヶ濱');UI.title=false;UI.start=null;UI.view='scout';render();}");pg.wait_for_timeout(500)
    pg.screenshot(path='samples/sch220_close'+nm+'.png')
    pg.evaluate("()=>{document.querySelector('.schelp details').open=true;}");pg.wait_for_timeout(300)
    pg.screenshot(path='samples/sch220_open'+nm+'.png');print(nm,pe[:2]);pg.close()
  b.close()
