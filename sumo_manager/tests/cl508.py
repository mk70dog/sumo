# v508 システムログ → Claude のテスト(GitHub はまね:api.github.com を横どり)
import sys,asyncio,json,base64
from playwright.async_api import async_playwright
f=sys.argv[1];out=sys.argv[2];img=sys.argv[3]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nm,w,h in [('ipad',1133,744),('ipadP',820,1180),('phone',390,844)]:
      pg=await b.new_page(viewport={'width':w,'height':h});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
      puts=[];state={'push':True}
      async def api(route):
        rq=route.request;u=rq.url
        if rq.method=='PUT' and '/contents/' in u:
          j=json.loads(rq.post_data);puts.append((u.split('/contents/')[1],j['branch'],len(j['content'])))
          if not state['push']: return await route.fulfill(status=403,body='{}')
          return await route.fulfill(status=201,body='{}')
        if u.split('?')[0].endswith('/repos/mk70dog/sumo'):
          return await route.fulfill(status=200,body=json.dumps({'permissions':{'push':state['push']}}))
        return await route.fulfill(status=404,body='{}')
      await pg.route('https://api.github.com/**',api)
      await pg.goto('file://'+f);await pg.wait_for_timeout(900)
      await pg.evaluate("()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];go('sys');}")
      await pg.wait_for_timeout(600)
      r={}
      r['band0']=await pg.evaluate("()=>document.querySelector('.clband').textContent")
      await pg.fill('#cltok','github_pat_TESTTOKEN1234abcd')
      await pg.evaluate("()=>clTokSave()");await pg.wait_for_timeout(500)
      r['band1']=await pg.evaluate("()=>document.querySelector('.clband').textContent")
      # 画像を選ぶ(ファイル)
      async with pg.expect_file_chooser() as fc: await pg.evaluate("()=>clPick()")
      ch=await fc.value; await ch.set_files(img); await pg.wait_for_timeout(1200)
      r['img']=await pg.evaluate("()=>UI.lgImg&&[UI.lgImg.w,UI.lgImg.h]")
      await pg.fill('.clcm','テストのコメント');await pg.evaluate("()=>document.querySelector('.clcm').dispatchEvent(new Event('input'))")
      r['send']=await pg.evaluate("()=>document.querySelector('.clsend').textContent")
      await pg.evaluate("()=>document.querySelector('.clbox').scrollIntoView()");await pg.wait_for_timeout(200)
      await pg.screenshot(path='%s/cl508_%s.png'%(out,nm))
      await pg.evaluate("()=>sysSendGH()");await pg.wait_for_timeout(1500)
      r['puts']=puts[:];r['alert']=await pg.evaluate("()=>{const m=document.querySelector('#mbox');return m?m.textContent.slice(0,60):''}")
      r['wide']=await pg.evaluate("()=>document.documentElement.scrollWidth>innerWidth")
      # 書けないトークン
      await pg.evaluate("()=>{try{closeM()}catch(e){}}");state['push']=False;puts.clear()
      await pg.evaluate("()=>clCheck(1)");await pg.evaluate("()=>render()");await pg.wait_for_timeout(300)
      r['band2']=await pg.evaluate("()=>document.querySelector('.clband').textContent")
      await pg.evaluate("()=>sysSendGH()");await pg.wait_for_timeout(800)
      r['alert2']=await pg.evaluate("()=>{const m=document.querySelector('#mbox');return m?m.textContent.slice(0,80):''}")
      for k,v in r.items(): print(nm,k,v)
      print(nm,'errs',errs[:3])
      await pg.close()
    await b.close()
asyncio.run(main())
