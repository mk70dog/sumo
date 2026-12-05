# 見本 tr401:二人相撲の弟子の取り合い(札の「取り合い」行・窓の「大事にしていること」「最後のひと押し」・決め手の知らせ)
import asyncio
from playwright.async_api import async_playwright
CSS="""<style>.trr .sg{display:flex;gap:3px;flex:1;max-width:88px}.trr .sg i{flex:1;height:7px;border-radius:2px;background:#2a2218}.trr .sg i.on{background:#5a8fd0}.trr em{color:#9cc3f0!important;font-style:normal;font-weight:700}
.trk{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:8px;background:#1d3a5a;color:#cfe3ff;font-size:11px;font-weight:700}
.trbox{margin:10px 0;padding:10px 12px;border:1px solid #3a4f6a;border-radius:10px;background:#0f1620}.trbox h4{margin:0 0 6px;font-size:14px;color:#9cc3f0}
.trw{display:flex;gap:6px;flex-wrap:wrap}.trw span{padding:3px 9px;border-radius:12px;border:1px solid #4a5a70;color:#8a9ab0;font-size:13px}.trw span.on{background:#c9a24a;color:#1d1a16;border-color:#c9a24a;font-weight:700}.trw span.mb{border-style:dashed;color:#cbd8e8}
.trp{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin-top:6px}.trp button{background:#1a2330;color:#eadfc8;border:1px solid #4a5a70;border-radius:8px;padding:8px 6px;font-size:13px;text-align:left}.trp button small{display:block;color:#8a9ab0;font-size:11px;margin-top:2px}.trp button.no{opacity:.4}
.trvs{display:flex;align-items:center;gap:10px;margin:6px 0;font-size:13px}.trvs b{min-width:70px}.trvs .sg{display:flex;gap:3px;width:70px}.trvs .sg i{flex:1;height:7px;border-radius:2px;background:#2a2218}.trvs .sg i.me{background:#d06a4a}.trvs .sg i.rv{background:#5a8fd0}
.trres h2{font-size:19px}.trres .who{display:flex;gap:12px;align-items:center;margin:8px 0}.trres .who .w{font:900 26px serif;color:#f3c64a}
.trtb{width:100%;border-collapse:collapse;font-size:13px;margin-top:8px}.trtb td,.trtb th{border-bottom:1px solid #3a2f20;padding:5px 6px;text-align:left}.trtb th{color:#8a7a5a;font-weight:400}.trtb .win{color:#f3c64a;font-weight:700}.trtb .lose{color:#8a7a5a}
.kime{margin-top:8px;padding:8px 12px;border-left:3px solid #c9a24a;background:#1f1810;font-size:14px}</style>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1133,'height':744})
        await pg.goto('file:///home/claude/sumo/sumo_manager/sumo_manager_v397.html');await pg.wait_for_timeout(900)
        await pg.evaluate("(css)=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];nextCycle();document.head.insertAdjacentHTML('beforeend',css);go('scout');}",CSS)
        l=pg.get_by_text('あとで読む')
        if await l.count(): await l.first.click()
        # ① 札に取り合いの行
        await pg.evaluate("""()=>{const cs=[...document.querySelectorAll('.nl.ncg>.nr.nc')];cs.slice(0,3).forEach((c,i)=>{const row=c.querySelector('.njr')||[...c.querySelectorAll('.row')][0];const lv=[1,2,3][i];
          row.insertAdjacentHTML('afterend','<div class="row trr"><span>取り合い</span><div class="sg">'+[1,2,3].map(k=>'<i class="'+(k<=lv?'on':'')+'"></i>').join('')+'</div><em>'+['高砂部屋','高砂部屋','高砂部屋'][i]+'</em></div>');
          c.querySelector('.t b').insertAdjacentHTML('afterend','<span class="trk">'+['取り合い','取り合い','勧誘中・返事は週末'][i]+'</span>');});}""")
        el=await pg.query_selector('.nl.ncg');await el.scroll_into_view_if_needed();await pg.wait_for_timeout(200)
        await pg.screenshot(path='samples/tr401a.png')
        # ② 窓:大事にしていること・最後のひと押し
        await pg.evaluate("""()=>{const h='<h2>山内 大輝 <small class="mute" style="font-size:12px">鳥取・高校 3 年・18 歳</small></h2>'+
         '<div class="trbox"><h4>取り合い:高砂部屋も通っています</h4>'+
         '<div class="trvs"><b>式秀部屋</b><span class="sg"><i class="me"></i><i class="me"></i><i></i></span>なじみ 通って少し・会った 2 回</div>'+
         '<div class="trvs"><b>高砂部屋</b><span class="sg"><i class="rv"></i><i class="rv"></i><i class="rv"></i></span>なじみ 打ち解けた・親方が 2 回</div>'+
         '<div class="mute" style="font-size:12px">両方が勧誘したら、その週の終わりに本人が選びます。</div></div>'+
         '<div class="trbox"><h4>本人が大事にしていること</h4><div class="trw"><span class="on">親方の人柄</span><span>関取が多い</span><span>同じ県の兄弟子</span><span>学校の先輩</span><span>稽古の厳しさ</span></div>'+
         '<div style="font-size:13px;margin-top:6px">普天王親方「家族は、親方がどんな人かをいちばん気にしていました」</div>'+
         '<div class="mute" style="font-size:12px">1 回会うと 2 つにしぼれ(点線)、2 回会うとはっきりします。</div></div>'+
         '<div class="trbox"><h4>最後のひと押し(この子に 1 回だけ・相手には見えません)</h4><div class="trp">'+
         '<button>親方が直接頼む<small>人柄の子に強い・親方が 1 週部屋を空ける</small></button>'+
         '<button>後援会の口添え<small>30 万円・関取が多い子に強い</small></button>'+
         '<button class="no">同じ学校の弟子から<small>同じ学校の弟子がいません</small></button></div></div>'+
         '<div class="btns" style="margin-top:10px"><button class="btn main">勧誘する(支度金 50 万円)</button><button class="btn" onclick="closeM()">閉じる</button></div>';openM(h);}""")
        await pg.wait_for_timeout(200)
        await (await pg.query_selector('#mbox')).screenshot(path='samples/tr401b.png')
        # ③ 決め手の知らせ
        await pg.evaluate("""()=>{const h='<div class="trres"><h2>取り合いの結果</h2><div class="who"><span class="w">山内 大輝</span><span>は <b style="color:#f3c64a;font-size:18px">式秀部屋</b> を選びました</span></div>'+
         '<div class="kime">決め手は「親方の人柄」。家族は「親方が何度も来てくださった」と話していました。</div>'+
         '<table class="trtb"><tr><th></th><th>式秀部屋</th><th>高砂部屋</th></tr><tr><td>なじみ</td><td>通って少し</td><td class="win">打ち解けた</td></tr><tr><td>支度金</td><td>50 万円</td><td>50 万円</td></tr><tr><td>本人の大事なこと(親方の人柄)</td><td class="win">◎</td><td>○</td></tr><tr><td>最後のひと押し</td><td class="win">親方が直接頼む</td><td>なし</td></tr></table>'+
         '<p class="mute" style="font-size:12px;margin-top:8px">取り合いの戦績:式秀部屋 3 勝 2 敗(記録タブの「勝負」に残ります)</p>'+
         '<div class="btns"><button class="btn main" onclick="closeM()">OK</button></div></div>';openM(h);}""")
        await pg.wait_for_timeout(200)
        await (await pg.query_selector('#mbox')).screenshot(path='samples/tr401c.png')
        await b.close()
asyncio.run(main())
