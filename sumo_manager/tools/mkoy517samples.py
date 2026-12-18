# v514 見本:おまかせ二人相撲の「独立する親方を選ぶ」画面(oyl1)・札を押したときの窓(oyl2)・詳細(oyl3)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];O=sys.argv[2] if len(sys.argv)>2 else 'samples/img/'
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('L',1180,820),('P',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(1800)
    pg.evaluate("()=>{MPT.mock=1;topMode&&topMode('two');omkOpen();}");pg.wait_for_timeout(600)
    pg.screenshot(path=O+'oyl1_%s.png'%nm)
    print(nm,pg.evaluate("()=>document.querySelectorAll('.omkl .hcard').length"))
    pg.evaluate("()=>omkPick('h','岩友')");pg.wait_for_timeout(500)
    pg.screenshot(path=O+'oyl2_%s.png'%nm)
    pg.evaluate("()=>{closeM();omkOyaDet('h','清見潟')}");pg.wait_for_timeout(400)
    pg.screenshot(path=O+'oyl3_%s.png'%nm)
    print('errs',errs[:3])
    pg.close()
  b.close()
