import sys, asyncio
from playwright.async_api import async_playwright
V={
'sw1':"""<b class="tA2" style="font-size:44px!important;letter-spacing:0!important">SUMO'S</b><b class="tA3" style="font-size:34px!important">WORLD</b><i>力士育成 × 部屋経営</i>""",
'sw2':"""<b class="tA2" style="font-size:52px;text-transform:none;letter-spacing:0">sumo's</b><b class="tA3" style="font-size:44px;text-transform:none;letter-spacing:.02em">world</b><i>力士育成 × 部屋経営</i>""",
'sw3':"""<b class="tA2" style="font-size:52px;text-transform:none;letter-spacing:0">sumo's</b><b class="tA3" style="font-size:30px;letter-spacing:.32em">WORLD</b><span style="display:block;margin:8px 0 6px;color:#f0d78a;font:400 24px 'Potta One',serif;letter-spacing:.35em">すもうの世界</span><i>力士育成 × 部屋経営</i>""",
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for k,h in V.items():
          for nm,w,hh in [('ipad',1180,820),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':hh});await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(2500)
            await pg.evaluate("h=>{}",h)
            await pg.wait_for_timeout(300);await pg.screenshot(path=f'/tmp/t438/{k}_{nm}.png')
            await pg.close()
        await b.close()
asyncio.run(main())
