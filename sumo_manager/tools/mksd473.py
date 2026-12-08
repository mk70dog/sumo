import sys, asyncio
from playwright.async_api import async_playwright
BAND="""<div class="pn" id="sdb" style="padding:10px 14px;display:flex;align-items:center;gap:14px;flex-wrap:wrap">
<b style="color:#e7b94a;font-size:15px">今週の親方の予定</b>
<span style="display:inline-flex;gap:4px">%s</span>
<span style="font-size:14px">外に出られるのは <b style="font-size:17px;color:#f2d27a">あと 2 日</b>(週 4 日まで)</span>
<span class="mute" style="font-size:12px;flex-basis:100%%">火 福岡の鈴木くんに会いに行く(2 日)・稽古の伸び −1.4%%(留守 2 日)。部屋付き親方 立浪:あと 4 日</span></div>"""
DOTS=''.join('<i style="width:30px;height:22px;border-radius:5px;display:inline-flex;align-items:center;justify-content:center;font-style:normal;font-size:11px;%s">%s</i>'%(st,t) for st,t in [('background:#c9a24a;color:#1d1a16','外'),('background:#c9a24a;color:#1d1a16','外'),('background:#2a3648;color:#9cc3f0','稽'),('background:#2a3648;color:#9cc3f0','稽'),('background:#2a3648;color:#9cc3f0','稽'),('background:#2a3648;color:#9cc3f0','稽')])
MOD="""<h2>手がかりを確かめに行く</h2><p class="kaku" style="font-size:14px">「福岡の高校 2 年に、背の高い子がいるらしい。もう 185cm はあるとか」(マネージャー 中村 大樹の人脈)</p>
<div style="display:grid;gap:8px">%s</div><div class="btns" style="margin-top:10px"><button class="btn">あとで</button></div>"""
OPT=[('親方','2 日・留守','うわさが本当か・どれくらいの子か、両方わかる。今週の稽古が少し手薄に(−1.4%)'),
     ('部屋付き親方 立浪','2 日・立浪が留守','目利き 12 で両方わかる。親方は部屋に残る。立浪の指導が少し減る'),
     ('マネージャー 中村 大樹','5 万円・親方は留守にならない','人脈 14 で、うわさが本当かだけ調べる。力の見立ては「?」のまま')]
OPTH=''.join('<button class="btn" style="text-align:left;padding:10px 14px;display:block;width:100%%"><b style="font-size:16px">%s</b> <small style="color:#e7b94a;margin-left:8px">%s</small><div style="font-size:12px;opacity:.8;margin-top:3px">%s</div></button>'%o for o in OPT)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in [('ipad',1180,820),('phone',390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h});await pg.goto('file://'+sys.argv[1]);await pg.wait_for_timeout(1500)
            await pg.evaluate("""()=>{localStorage.clear();newGameReal('式秀');UI.title=0;UI.start=0;G.ev=[];for(let i=0;i<3;i++){while(G.ev.length)resolveEv(G.ev[0].id,0);doWeek();}for(let i=0;i<5;i++){try{closeM()}catch(e){}};go('scout');for(let i=0;i<5;i++){try{closeM()}catch(e){}}}""")
            await pg.wait_for_timeout(500)
            info=await pg.evaluate("""(a)=>{const [band]=a;const app=document.querySelector('#app');const first=app.querySelector('.pn');first.insertAdjacentHTML('beforebegin',band);
              let n=0;document.querySelectorAll('[onclick*="doTrack("]').forEach((bt,i)=>{const far=i%3===2;bt.innerHTML='会いに行く<small style="display:block;font-size:11px">'+(far?'遠方 3 日':i%3===1?'2 日':'近場 1 日')+'・'+bt.textContent.replace(/^.*\\(|\\)$/g,'')+'</small>';n++;});
              document.querySelectorAll('.vwhy').forEach(e=>{if(/今週はもう/.test(e.textContent))e.textContent='今週はもう会いに行きました(来週また行けます)';});
              return n;}""",[BAND%DOTS])
            await pg.screenshot(path=f'/tmp/t438/sd1_{nm}.png')
            await pg.evaluate("h=>openM(h)",MOD%OPTH);await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/tmp/t438/sd2_{nm}.png')
            print(nm,info);await pg.close()
        await b.close()
asyncio.run(main())
