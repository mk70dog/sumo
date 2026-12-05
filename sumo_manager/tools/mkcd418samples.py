# 見本 cd418(cd417 の知らせを小さく):二人相撲で、どちらかが「次の週へ」(準備できた)を押したら、もう片方に「残り 5 分」の知らせと、画面のはしに数え下げを出す
# (ダルマさん 12-05「2人相撲 どちらかが次の週を選択したら もう片方に 残り5分のメッセージを表示 画面はじにカウンドダウンを表示 サンプル」)
# usage: python3 tools/mkcd418samples.py → samples/cd418{m1,m2,m3}_mini.png(知らせを小さく 3 段階。ボタンは「了解」「準備完了」)
import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/sumo/sumo_manager/sumo_manager_v409.html'
CSS='''<style>
.cdm{position:fixed;inset:0;z-index:300;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center}
.cdm .bx{width:min(460px,90vw);background:rgb(18,32,58);border:2px solid #c9a24a;border-radius:12px;padding:20px 22px;color:#fff;font-family:var(--min);box-shadow:0 10px 40px #000a}
.cdm h3{margin:0 0 8px;color:#f6d77a;font-size:20px}.cdm p{margin:6px 0;line-height:1.7;font-size:15px}.cdm .big{font-size:40px;font-family:Dela,sans-serif;color:#f6d77a;text-align:center;margin:8px 0}
.cdm .bt{display:flex;gap:10px;justify-content:center;margin-top:12px}.cdm button{font:inherit;font-size:15px;padding:8px 18px;border-radius:8px;border:1px solid #c9a24a;background:#c9a24a;color:#1a1408;cursor:pointer}.cdm button.s{background:none;color:#f6d77a}
.cda{position:fixed;right:16px;bottom:16px;z-index:250;width:118px;height:118px;border-radius:50%;background:rgb(18,32,58);border:3px solid #c9a24a;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 20px #000a;font-family:var(--min)}
.cda small{font-size:11px;color:#c8d3ea}.cda b{font-family:Dela,sans-serif;font-size:30px;color:#f6d77a;line-height:1.1}.cda i{font-style:normal;font-size:11px;color:#c8d3ea}
.cdb{position:fixed;right:0;top:120px;z-index:250;background:rgb(18,32,58);border:2px solid #c9a24a;border-right:0;border-radius:10px 0 0 10px;padding:8px 14px 8px 16px;color:#fff;font-family:var(--min);box-shadow:0 6px 20px #000a}
.cdb small{display:block;font-size:11px;color:#c8d3ea}.cdb b{display:block;font-family:Dela,sans-serif;font-size:26px;color:#f6d77a}.cdb{min-width:150px}.cdb .bar{height:4px;background:#ffffff22;border-radius:2px;margin-top:4px}.cdb .bar i{display:block;height:100%;width:62%;background:#c9a24a;border-radius:2px}
.cdc{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:250;background:rgb(18,32,58);border:2px solid #c9a24a;border-radius:24px;padding:8px 18px;color:#fff;font-family:var(--min);display:flex;align-items:center;gap:12px;box-shadow:0 6px 20px #000a;white-space:nowrap}
.cdc b{font-family:Dela,sans-serif;font-size:22px;color:#f6d77a}.cdc span{font-size:13px;color:#c8d3ea}.cdc button{font:inherit;font-size:13px;padding:4px 12px;border-radius:14px;border:1px solid #c9a24a;background:#c9a24a;color:#1a1408}
.m1 .bx{width:min(360px,88vw);padding:14px 16px}.m1 h3{font-size:16px}.m1 p{font-size:13px;line-height:1.6}.m1 .big{font-size:30px;margin:4px 0}.m1 button{font-size:13px;padding:6px 14px}
.m2{background:none!important;align-items:flex-start;justify-content:flex-end;padding:120px 16px 0 0;pointer-events:none}.m2 .bx{pointer-events:auto;width:300px;padding:12px 14px}.m2 h3{font-size:14px}.m2 p{font-size:12px;line-height:1.55}.m2 .big{font-size:26px;margin:2px 0}.m2 button{font-size:12px;padding:5px 12px}
.m3{background:none!important;align-items:flex-end;justify-content:center;padding-bottom:14px;pointer-events:none}.m3 .bx{pointer-events:auto;width:min(620px,94vw);padding:10px 14px;display:grid;grid-template-columns:auto 1fr auto;gap:4px 14px;align-items:center}.m3 h3{grid-column:2;font-size:14px;margin:0}.m3 .big{grid-column:1;grid-row:1/span 2;font-size:26px;margin:0}.m3 p{grid-column:2;font-size:12px;margin:0;line-height:1.5}.m3 p:first-of-type{display:none}.m3 .bt{grid-column:3;grid-row:1/span 2;margin:0;flex-direction:column;gap:6px}.m3 button{font-size:12px;padding:5px 12px}
</style>'''
M='<div class="cdm"><div class="bx"><h3>相手が次の週へ進む準備をしました</h3><p>相撲部屋 B(子)が「1 週間を過ごす」を押しました。</p><div class="big">残り 5:00</div><p>5 分たつと、こちらの部屋は<b>今の稽古・作戦のまま</b>次の週へ進みます。決めることがあれば、今のうちにどうぞ。</p><div class="bt"><button>了解</button><button class="s">準備完了</button></div></div></div>'
A='<div class="cda"><small>次の週まで</small><b>3:07</b><i>相手は準備できた</i></div>'
B='<div class="cdb"><small>相手は準備できた・次の週まで</small><b>3:07</b><div class="bar"><i></i></div></div>'
C='<div class="cdc"><span>相手は準備できた</span><b>残り 3:07</b><button>準備できた</button></div>'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for k,h in [('m1',M.replace('class="cdm"','class="cdm m1"')),('m2',M.replace('class="cdm"','class="cdm m2"')),('m3',M.replace('class="cdm"','class="cdm m3"'))]:
      pg=await b.new_page(viewport={'width':1133,'height':744})
      await pg.goto(F);await pg.wait_for_timeout(1200)
      await pg.evaluate("()=>{newGameReal('木瀬');G.phase='train';G.wk=3;UI.title=false;UI.start=null;G.ev=[];UI.view='home';render();try{closeM()}catch(e){}}")
      await pg.evaluate("(x)=>{document.head.insertAdjacentHTML('beforeend',x[0]);document.body.insertAdjacentHTML('beforeend',x[1]);}",[CSS,h])
      await pg.wait_for_timeout(300)
      await pg.screenshot(path='samples/cd418%s_mini.png'%k);await pg.close()
    await b.close()
asyncio.run(main())
