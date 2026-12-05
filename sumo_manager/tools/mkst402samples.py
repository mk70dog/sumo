# 見本 st402:二人相撲の部屋付き親方・スタッフの取り合い(雇う札・取り合いの窓・移籍の申し入れ・申し入れが届いた知らせ)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1133,'height':744})
        await pg.goto('file:///home/claude/sumo/sumo_manager/sumo_manager_v398.html');await pg.wait_for_timeout(900)
        await pg.evaluate("()=>{newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();const s=mkStaff('co',12);s.from='春日野';s.n='元・栃煌山';G.market.unshift(s);UI.stT='hire';go('staff');}")
        l=pg.get_by_text('あとで読む')
        if await l.count(): await l.first.click()
        await pg.evaluate("()=>{const h=[...document.querySelectorAll('.kacc')].find(e=>/雇える人/.test(e.textContent));if(h){const t=h.querySelector('summary,.kh,h2,div')||h;t.click();}}");await pg.wait_for_timeout(300)
        await pg.evaluate("""()=>{const c=[...document.querySelectorAll('.pn .cards .card, .kacc .cards .card')].find(x=>/栃煌山/.test(x.textContent));if(!c)return;
          c.style.outline='2px solid #5a8fd0';
          c.querySelector('.nm').insertAdjacentHTML('afterend','<div><span class="trk">取り合い</span> <span style="font-size:12px;color:#9cc3f0">高砂部屋も声をかけています</span></div>');
          const bt=c.querySelector('.btns');bt.innerHTML='<button class="btn sm">取り合いのようす</button><button class="btn sm ai">声をかける</button>';}""")
        await pg.evaluate("()=>{const c=[...document.querySelectorAll('.card')].find(x=>/栃煌山/.test(x.textContent));if(c)c.scrollIntoView();window.scrollBy(0,-200);}")
        await pg.evaluate("""()=>{const pn=[...document.querySelectorAll('.kacc')].find(e=>/雇える人/.test(e.textContent));pn.insertAdjacentHTML('afterend','<div class="pn"><h2>移籍の申し入れ<span class="sub">同じ一門のプレイヤーの部屋付き親方に</span></h2>'+
          '<div class="cards"><div class="card" style="display:block;cursor:default"><div class="rk">高砂部屋の部屋付き親方</div><div class="nm">元・朝赤龍 <span class="mute" style="font-size:12px">45歳・最高位 関脇</span></div><div class="cot">四つ指導 14・人柄 12</div>'+
          '<div class="btns" style="margin-top:6px"><button class="btn sm">移籍を申し入れる</button></div></div></div>'+
          '<p class="mute" style="font-size:12px">相手の部屋が「受ける」と、次の場所の前に理事会で承認されて移ります。断られたら移りません。黙って引き抜くことはできません(本物でも、部屋の移籍は師匠どうしの合意と理事会の承認が要ります)。</p></div>');}""")
        await pg.wait_for_timeout(200)
        await pg.screenshot(path='samples/st402a.png',full_page=False)
        await pg.evaluate("""()=>{openM('<h2>元・栃煌山 <small class="mute" style="font-size:12px">部屋付き親方・48 歳</small></h2>'+
          '<div class="trbox"><h4>取り合い:高砂部屋も声をかけています</h4>'+
          '<div class="trvs"><b>式秀部屋</b><span class="sg"><i class="me"></i><i></i><i></i></span>話した 1 回</div><div class="trvs"><b>高砂部屋</b><span class="sg"><i class="rv"></i><i class="rv"></i><i></i></span>話した 2 回</div>'+
          '<div class="mute" style="font-size:12px">両方が声をかけたら、その週の終わりに本人が選びます。</div></div>'+
          '<div class="trbox"><h4>本人が気にしていること</h4><div class="trw"><span class="on">部屋の勢い(関取の数) △</span><span>弟子の数</span><span>指導を任せてもらえるか</span><span>迎える支度</span><span>師匠との縁</span></div>'+
          '<div class="mute" style="font-size:12px;margin-top:4px">会って話すとわかってきます。◎○△ は、いまの部屋が合っているか。</div></div>'+
          '<div class="trbox"><h4>口説く</h4><div class="trp"><button>会って話す<small>1 週に 1 回・会食 5 万円</small></button><button>一門の親方に口添え<small>1 回だけ・相手には見えません</small></button></div>'+
          '<div style="margin-top:8px;font-size:13px">迎える支度:<b>ふつう</b> / 手厚く(30 万円) / 最高(60 万円)</div></div>'+
          '<div class="btns" style="margin-top:10px"><button class="btn main">声をかける</button><button class="btn">閉じる</button></div>');}""")
        await pg.wait_for_timeout(200)
        await (await pg.query_selector('#mbox')).screenshot(path='samples/st402b.png')
        await pg.evaluate("""()=>{openM('<div class="ev"><div class="sdh">できごと ・ 移籍の申し入れ</div><div class="sdq">式秀部屋から「部屋付きの朝赤龍親方を、うちに迎えたい」と申し入れがありました。本人も前向きなようです。</div></div>'+
          '<div class="btns" style="margin-top:10px"><button class="btn main">受ける(次の場所の前に移る)</button><button class="btn">断る(本人は少し残念がる)</button></div>');}""")
        await pg.wait_for_timeout(200)
        await (await pg.query_selector('#mbox')).screenshot(path='samples/st402c.png')
        await b.close()
asyncio.run(main())
