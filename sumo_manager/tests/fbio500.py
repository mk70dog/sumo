# v500 Firebase だけの設定ファイル:書き出しの中身(GitHub の鍵なし)→ 消す → 読み込みで戻る。全部入りのファイルからも Firebase の分だけ読める(試しの値だけ使う)
import sys, asyncio, json, os
from playwright.async_api import async_playwright
f=sys.argv[1]; out=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipadL',1180,820),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h},accept_downloads=True);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+f);await pg.wait_for_timeout(1200)
            await pg.evaluate("""()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;fbSet('url','https://test-dummy.example.firebasedatabase.app');fbSet('key','TEST_KEY_DUMMY');fbSet('room','abcdefghijklmnopqrstuvwxyz012345');openM(setBody());}""")
            await pg.wait_for_timeout(300)
            async with pg.expect_download() as dl:
                await pg.click('.fbio1 button')
            d=await dl.value; path='/tmp/fb_%s.json'%nm; await d.save_as(path); o=json.load(open(path))
            await pg.evaluate("()=>{fbSet('url','');fbSet('key','');fbSet('room','');openM(setBody());}")
            await pg.set_input_files('.fbio1 input[type=file]', path); await pg.wait_for_timeout(500)
            r=await pg.evaluate("()=>[fbGet('url'),fbGet('key'),fbGet('room'),(document.querySelector('#mbox h2')||{}).textContent]")
            # 全部入りのファイルを Firebase だけの読み込みで
            json.dump({'type':'gsm_gist_settings','fbUrl':'https://test2.example.firebasedatabase.app','fbKey':'TEST_KEY2','fbRoom':'zyxwvutsrqponmlkjihgfedcba543210','gistToken':'ghp_dummydummy'},open(path,'w'))
            await pg.evaluate("()=>{try{closeM()}catch(e){}openM(setBody());}")
            await pg.set_input_files('.fbio1 input[type=file]', path); await pg.wait_for_timeout(500)
            r2=await pg.evaluate("()=>[fbGet('url'),fbGet('key'),fbGet('room'),typeof mpTok==='function'?mpTok():'']")
            await pg.evaluate("()=>{try{closeM()}catch(e){}openM(setBody());}")
            el=await pg.query_selector('.fbio1 >> xpath=..')
            if el: await el.screenshot(path='%s/fbio500_%s.png'%(out,nm))
            ov=await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1")
            print(nm,o.get('type'),sorted(o.keys()),'gistToken' in o,r,r2,ov,errs[:3]);os.remove(path);await pg.close()
        await b.close()
asyncio.run(main())
