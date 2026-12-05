# v408:読み込みの途中(最後の script の前)では最初の画面が隠れて「読み込み中」、読み終わったら藍色の帯
import asyncio,sys,re
from playwright.async_api import async_playwright
SRC='/home/claude/sumo/sumo_manager/'+(sys.argv[1] if len(sys.argv)>1 else 'sumo_manager_v408.html')
async def main():
  s=open(SRC,encoding='utf-8').read()
  i=s.find('/* v404(v406 で丈夫に)');i=s.rfind('<script>',0,i)
  cut=s[:i].replace('window.addEventListener("load",function(){document.documentElement.classList.add("c3ready");});','')   # 最後の帯の script の手前で切り、load の保険も外した「読み込み途中」の本体
  open('/tmp/c3cut.html','w',encoding='utf-8').write(cut)
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744})
    # load を起こさないように、DOMContentLoaded までで止めて見る
    await pg.goto('file:///tmp/c3cut.html',wait_until='domcontentloaded');await pg.wait_for_timeout(300)
    print('途中',await pg.evaluate("[document.documentElement.classList.contains('c3ready'),getComputedStyle(document.querySelector('#app>.st-go')||document.body).visibility,getComputedStyle(document.getElementById('app'),'::after').content]"))
    await pg.screenshot(path='/tmp/c3cut.png')
    pg2=await b.new_page(viewport={'width':1133,'height':744})
    await pg2.goto('file://'+SRC);await pg2.wait_for_timeout(800)
    print('全部',await pg2.evaluate("[document.documentElement.classList.contains('c3ready'),!!document.querySelector('.c3side'),getComputedStyle(document.getElementById('app'),'::after').content]"))
    await b.close()
asyncio.run(main())
