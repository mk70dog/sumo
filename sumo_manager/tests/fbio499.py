# v499 二人相撲の同期の欄の「設定ファイルに書き出す・読み込む」:書き出し → 消す → 読み込みで元に戻る(試しの値だけ使う。本物の鍵は使わない)
import sys, asyncio, json, os
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipadL',1180,820),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h},accept_downloads=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;fbSet('url','https://test-dummy.example.firebasedatabase.app');fbSet('key','TEST_KEY_DUMMY');fbSet('room','abcdefghijklmnopqrstuvwxyz012345'.slice(0,Math.max(16,32)));try{localStorage.setItem('gsmSyncMode','fb')}catch(e){}
              if(typeof openSettings==='function')openSettings();}""")
            await pg.evaluate("()=>{if(typeof setBody==='function'){const h=setBody();if(!document.querySelector('.fbio'))openM(h);}}")
            await pg.wait_for_timeout(300)
            n=await pg.evaluate("()=>document.querySelectorAll('.fbio button, .fbio label').length")
            room0=await pg.evaluate("()=>fbGet('room')")
            async with pg.expect_download() as dl:
                await pg.click('.fbio button')
            d=await dl.value; path='/tmp/fbio_%s.json'%nm; await d.save_as(path)
            o=json.load(open(path))
            await pg.evaluate("()=>{fbSet('url','');fbSet('key','');fbSet('room','');}")
            await pg.set_input_files('.fbio input[type=file]', path)
            await pg.wait_for_timeout(500)
            r=await pg.evaluate("()=>[fbGet('url'),fbGet('key'),fbGet('room')]")
            el=await pg.query_selector('.fbio')
            if el: await el.screenshot(path='%s/fbio499_%s.png'%(out,nm))
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,n,o.get('type'),o.get('fbUrl'),o.get('fbKey'),o.get('fbRoom')==room0,r,r[2]==room0,ov,errs[:3]);os.remove(path);await pg.close()
        await b.close()
asyncio.run(main())
