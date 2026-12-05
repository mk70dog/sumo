# 見本 mn407(mn406 の c・e の大きさ・色違い)。もとは mn406:最初の画面(メニュー)を作り直す 5 案(背景の錦絵はそのまま)+ 部屋の画面の上の段に「アプリを更新」
# usage: python3 tools/mkmn406samples.py  → samples/mn406{a..e}_{mini,phone}.png・samples/hd406_mini.png
import asyncio
from playwright.async_api import async_playwright
F = 'file:///home/claude/sumo/sumo_manager/sumo_manager_v403.html'
CSS = """<style>
.mn{position:fixed;inset:0;z-index:5;color:#f3ead8;font-family:var(--min)}
.mn button{font:inherit;color:inherit;cursor:pointer}
.mn .logo b{display:block;font-family:Dela,sans-serif;background:linear-gradient(180deg,#f6d77a,#b8862c);-webkit-background-clip:text;color:transparent;line-height:1}
.mn .logo i{display:block;font-style:normal;font-family:Dela,sans-serif;color:#e7c165}
/* A 名札掛け */
.mnA .logo{position:absolute;left:28px;top:22px;background:rgba(20,15,10,.82);padding:14px 22px;border:1px solid #c9a24a}
.mnA .logo b{font-size:64px}.mnA .logo i{font-size:15px;margin-top:6px}
.mnA .board{position:absolute;right:26px;bottom:26px;top:22px;display:flex;flex-direction:row-reverse;gap:10px;padding:16px 16px 14px;background:linear-gradient(180deg,#5a3b22,#3b2614);border:3px solid #24170c;border-radius:4px;box-shadow:0 8px 30px rgba(0,0,0,.6)}
.mnA .board:before{content:'';position:absolute;left:10px;right:10px;top:8px;height:3px;background:#24170c}
.mnA .pl{writing-mode:vertical-rl;width:84px;background:linear-gradient(90deg,#efe2c2,#e2d0a6 60%,#d6c08f);color:#1b140c;border:2px solid #24170c;border-radius:3px;padding:18px 0;display:flex;align-items:center;gap:10px;box-shadow:2px 3px 0 rgba(0,0,0,.4)}
.mnA .pl b{color:#1b140c;font-family:Dela,sans-serif;font-size:40px;letter-spacing:6px}.mnA .pl small{font-size:13px;letter-spacing:2px;color:#5a4a30}
.mnA .pl.chal{background:#1b140c;color:#f0c75e}.mnA .pl.chal b{color:#f0c75e}.mnA .pl.chal small{color:#c9b58a}
.mnA .sub{display:flex;flex-direction:column;gap:8px;justify-content:flex-end}
.mnA .sub button{writing-mode:vertical-rl;width:40px;padding:12px 0;background:#2a1c10;border:1px solid #c9a24a;color:#f0c75e;border-radius:3px;font-size:14px;letter-spacing:2px}
/* B 番付表 */
.mnB .logo{position:absolute;left:50%;top:18px;transform:translateX(-50%);text-align:center}
.mnB .logo b{font-size:86px;filter:drop-shadow(0 3px 0 #1a120a) drop-shadow(0 0 12px rgba(0,0,0,.8))}.mnB .logo i{font-size:17px;margin-top:6px;color:#fff3cf;text-shadow:0 0 6px #000,0 0 3px #000}
.mnB .paper{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);width:min(760px,92vw);background:#f2e8cf url() ;color:#1b140c;border:2px solid #1b140c;box-shadow:0 10px 30px rgba(0,0,0,.6);padding:10px 14px 12px}
.mnB .paper h3{margin:0 0 6px;text-align:center;font-family:Dela,sans-serif;font-size:15px;letter-spacing:10px;border-bottom:2px solid #1b140c;padding-bottom:4px}
.mnB .cols{display:grid;grid-template-columns:1fr 1fr 1fr;border-left:1px solid #1b140c}
.mnB .cols button{background:none;border:0;border-right:1px solid #1b140c;padding:8px 6px 10px;display:flex;flex-direction:column;align-items:center;gap:4px}
.mnB .cols button b{font-family:Dela,sans-serif;font-size:36px;color:#1b140c}.mnB .cols button.chal b{color:#a3241c}
.mnB .cols button small{font-size:13px;color:#4a3c28}
.mnB .foot{display:flex;justify-content:center;gap:10px;margin-top:8px;border-top:1px solid #1b140c;padding-top:8px}
.mnB .foot button{background:#1b140c;color:#f0c75e;border:0;border-radius:2px;padding:6px 16px;font-size:14px}
/* C 左の帯 */
.mnC .side{position:absolute;left:0;top:0;bottom:0;width:min(400px,40vw);background:linear-gradient(90deg,rgba(14,10,6,.95) 0%,rgba(14,10,6,.9) 75%,rgba(14,10,6,0));padding:34px 60px 24px 36px;display:flex;flex-direction:column}
.mnC .logo b{font-size:72px}.mnC .logo i{font-size:15px;margin-top:8px}
.mnC .list{margin-top:auto;display:flex;flex-direction:column}
.mnC .list button{background:none;border:0;border-top:1px solid rgba(201,162,74,.35);text-align:left;padding:12px 4px;display:flex;align-items:baseline;gap:14px}
.mnC .list button:before{content:'';width:8px;height:8px;background:#c9a24a;transform:rotate(45deg);align-self:center;flex:none}
.mnC .list button b{font-family:Dela,sans-serif;font-size:30px;color:#f0c75e;white-space:nowrap}.mnC .list button small{font-size:12px;color:#c9b58a}
.mnC .list .sm{display:flex;gap:8px;border-top:1px solid rgba(201,162,74,.35);padding-top:12px}
.mnC .list .sm button{border:1px solid #c9a24a;border-radius:16px;padding:6px 12px;font-size:13px;color:#f0c75e}.mnC .list .sm button:before{display:none}
/* D のれん */
.mnD .logo{position:absolute;left:50%;top:16px;transform:translateX(-50%);background:rgba(20,15,10,.85);border:1px solid #c9a24a;padding:10px 26px;text-align:center}
.mnD .logo b{font-size:60px}.mnD .logo i{font-size:14px;margin-top:4px}
.mnD .noren{position:absolute;left:50%;bottom:24px;transform:translateX(-50%);width:min(880px,94vw)}
.mnD .bar{height:14px;background:linear-gradient(180deg,#8a6a3a,#4a3219);border-radius:7px;margin:0 -12px;box-shadow:0 3px 6px rgba(0,0,0,.5)}
.mnD .cl{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px}
.mnD .cl button{height:236px;border:0;border-radius:0 0 4px 4px;background:linear-gradient(180deg,#1d2c4a,#13203a);color:#f3ead8;display:flex;flex-direction:column;align-items:center;padding-top:22px;gap:10px;box-shadow:inset 0 10px 10px -8px rgba(0,0,0,.6);position:relative}
.mnD .cl button:nth-child(2){background:linear-gradient(180deg,#6a1e1a,#4f1512)}.mnD .cl button:nth-child(3){background:linear-gradient(180deg,#2a2520,#1a1612)}
.mnD .cl button:after{content:'';position:absolute;left:50%;top:170px;bottom:0;width:4px;margin-left:-2px;background:rgba(0,0,0,.35)}
.mnD .cl button b{color:#f3ead8;writing-mode:vertical-rl;font-family:Dela,sans-serif;font-size:32px;letter-spacing:8px;border:3px solid #f3ead8;border-radius:50%;padding:0}
.mnD .cl button b{border:0}
.mnD .cl button small{font-size:12px;color:#d8cdb4;background:rgba(0,0,0,.35);padding:3px 0;position:absolute;bottom:10px;left:8px;right:8px}
.mnD .tr{position:absolute;right:16px;top:16px;display:flex;gap:8px}.mnD .tr button,.mnD .gh{background:rgba(20,15,10,.85);border:1px solid #c9a24a;border-radius:16px;color:#f0c75e;padding:6px 14px;font-size:13px}
.mnD .gh{position:absolute;left:16px;top:16px}
/* E 下の帯 */
.mnE .logo{position:absolute;left:30px;top:22px;text-shadow:none}
.mnE .logo b{font-size:70px;filter:drop-shadow(0 3px 0 #1a120a) drop-shadow(0 0 14px rgba(0,0,0,.9))}.mnE .logo i{font-size:15px;margin-top:6px;color:#fff3cf;text-shadow:0 0 6px #000,0 0 4px #000}
.mnE .band{position:absolute;left:0;right:0;bottom:0;padding:70px 34px 22px;background:linear-gradient(180deg,rgba(10,7,4,0),rgba(10,7,4,.88) 45%,rgba(10,7,4,.95));display:flex;align-items:flex-end;gap:0}
.mnE .band .m{flex:1;background:none;border:0;border-left:1px solid rgba(201,162,74,.5);padding:4px 18px;text-align:left}
.mnE .band .m:first-child{border-left:0;padding-left:0}
.mnE .band .m b{display:block;font-family:Dela,sans-serif;font-size:34px;color:#f0c75e}.mnE .band .m small{font-size:13px;color:#d8cdb4}
.mnE .band .m b:after{content:' →';font-size:20px;color:#c9a24a}
.mnE .tr{position:absolute;right:20px;top:20px;display:flex;flex-direction:column;gap:8px;align-items:flex-end}
.mnE .tr button{background:rgba(10,7,4,.75);border:1px solid rgba(201,162,74,.7);border-radius:3px;color:#f3ead8;padding:7px 14px;font-size:13px;min-width:170px;text-align:left}
.st-credit{z-index:6}
@media(max-width:700px){
 .mnA .logo{left:14px;top:14px;padding:10px 14px}.mnA .logo b{font-size:44px}.mnA .board{top:auto;left:14px;right:14px;height:58vh;justify-content:center}.mnA .pl{width:64px}.mnA .pl b{font-size:30px}
 .mnB .logo b{font-size:60px}.mnB .cols{grid-template-columns:1fr}.mnB .cols button{border-right:0;border-bottom:1px solid #1b140c}.mnB .cols button b{font-size:28px}
 .mnC .side{width:100%;background:linear-gradient(0deg,rgba(14,10,6,.95) 55%,rgba(14,10,6,.2));padding:24px 22px}
 .mnD .cl button{height:300px}.mnD .cl button b{font-size:28px}.mnD .logo b{font-size:44px}.mnD .logo{top:60px}
 .mnE .band{flex-direction:column;align-items:stretch;gap:12px;padding:90px 20px 30px}.mnE .band .m{border-left:0;border-top:1px solid rgba(201,162,74,.5);padding:10px 0 0}.mnE .tr{top:auto;bottom:auto;right:14px;top:150px}.mnE .tr button{min-width:0}.mnE .logo{left:16px}
}
/* 色・大きさ違い(c1〜c3・e1〜e3) */
.xc1 .side{width:min(470px,44vw);padding-left:40px}.xc1 .logo b{font-size:84px}.xc1 .list button{padding:15px 4px}.xc1 .list button b{font-size:40px}.xc1 .list button small{font-size:14px}.xc1 .list .sm button{font-size:15px;padding:8px 16px}
.xc2 .side{background:linear-gradient(90deg,rgba(120,24,18,.96) 0%,rgba(120,24,18,.92) 75%,rgba(120,24,18,0))}.xc2 .list button{border-top-color:rgba(255,240,210,.35)}.xc2 .list button b{color:#fff6e0;font-size:36px}.xc2 .list button small{color:#f3d9b8;font-size:13px}.xc2 .list button:before{background:#fff6e0}.xc2 .list .sm button{border-color:#fff6e0;color:#fff6e0}
.xc3 .side{background:linear-gradient(90deg,rgba(18,32,58,.96) 0%,rgba(18,32,58,.92) 75%,rgba(18,32,58,0))}.xc3 .list button{border-top-color:rgba(220,230,255,.3)}.xc3 .list button b{color:#fff;font-size:36px}.xc3 .list button small{color:#c8d3ea;font-size:13px}.xc3 .list button:before{background:#e7c165}.xc3 .list .sm button{border-color:#c8d3ea;color:#fff}
.xe1 .logo b{font-size:86px}.xe1 .band{padding:110px 40px 30px}.xe1 .band .m b{font-size:46px}.xe1 .band .m small{font-size:15px}.xe1 .tr button{font-size:15px;padding:9px 16px;min-width:200px}
.xe2 .band{background:linear-gradient(180deg,rgba(120,24,18,0),rgba(120,24,18,.9) 40%,rgba(100,18,14,.97));padding-top:90px}.xe2 .band .m{border-left-color:rgba(255,240,210,.5)}.xe2 .band .m b{color:#fff6e0;font-size:40px}.xe2 .band .m b:after{color:#f3d9b8}.xe2 .band .m small{color:#f3d9b8;font-size:14px}.xe2 .tr button{background:rgba(100,18,14,.85);border-color:#f3d9b8}
.xe3 .band{background:#f2e8cf;padding:16px 34px 30px;border-top:3px solid #1b140c;box-shadow:0 -6px 20px rgba(0,0,0,.4)}.xe3 .band .m{border-left-color:#1b140c}.xe3 .band .m b{color:#1b140c;font-size:38px}.xe3 .band .m b:after{color:#a3241c}.xe3 .band .m small{color:#4a3c28;font-size:14px}.xe3 .tr button{background:#f2e8cf;color:#1b140c;border-color:#1b140c}
.xe3~.st-credit{color:#4a3c28;text-shadow:none}
@media(max-width:700px){.xc1 .side{width:100%;padding-left:22px}.xc1 .list button b{font-size:32px}.xe1 .band .m b{font-size:36px}.xe3 .band{padding:14px 20px 30px}}
</style>"""
M = {'one': ('一人相撲', 'ひとりで部屋を見守る'), 'two': ('二人相撲', 'ふたりで別々の部屋を見守り、同じ番付で戦う'), 'chal': ('挑戦', '期限つきの目標に挑む(5 つ)')}
JS = r"""(vv)=>{const v=vv[0];const app=document.getElementById('app');const bg=app.querySelector('.st-bg1').outerHTML;const cr=app.querySelector('.st-credit').outerHTML;
 const M={one:['一人相撲','ひとりで部屋を見守る'],two:['二人相撲','ふたりで別々の部屋を見守り、同じ番付で戦う'],chal:['挑戦','期限つきの目標に挑む(5 つ)']};
 const logo='<div class="logo"><b>sumo</b><i>相撲部屋経営 × 力士育成</i></div>';const up='アプリを更新(v'+APPV+')';const gh='☁ GitHub から続きを選ぶ';
 let h='';
 if(v==='a')h=logo+'<div class="board">'+['one','two','chal'].map(k=>'<button class="pl '+k+'"><b>'+M[k][0]+'</b><small>'+M[k][1]+'</small></button>').join('')+'<div class="sub"><button>'+gh.replace('☁ ','')+'</button><button>⚙ 設定</button><button>'+up+'</button></div></div>';
 if(v==='b')h=logo+'<div class="paper"><h3>本日の取組</h3><div class="cols">'+['one','two','chal'].map(k=>'<button class="'+k+'"><b>'+M[k][0]+'</b><small>'+M[k][1]+'</small></button>').join('')+'</div><div class="foot"><button>'+gh+'</button><button>⚙ 設定</button><button>'+up+'</button></div></div>';
 if(v==='c')h='<div class="side">'+logo+'<div class="list">'+['one','two','chal'].map(k=>'<button><b>'+M[k][0]+'</b><small>'+M[k][1]+'</small></button>').join('')+'<button><b style="font-size:20px">続きを選ぶ</b><small>GitHub に置いた保存データから</small></button><div class="sm"><button>⚙ 設定</button><button>'+up+'</button></div></div></div>';
 if(v==='d')h=logo+'<button class="gh">'+gh+'</button><div class="tr"><button>⚙ 設定</button><button>'+up+'</button></div><div class="noren"><div class="bar"></div><div class="cl">'+['one','two','chal'].map(k=>'<button><b>'+M[k][0]+'</b><small>'+M[k][1]+'</small></button>').join('')+'</div></div>';
 if(v==='e')h=logo+'<div class="tr"><button>'+gh+'</button><button>⚙ 設定</button><button>'+up+'</button></div><div class="band">'+['one','two','chal'].map(k=>'<button class="m"><b>'+M[k][0]+'</b><small>'+M[k][1]+'</small></button>').join('')+'</div>';
 app.innerHTML=bg+'<div class="mn mn'+v.toUpperCase()+' x'+vv+'">'+h+'</div>'+cr;}"""
HD = r"""()=>{localStorage.clear();newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];render();try{closeM()}catch(e){}
 const g=document.querySelector('#hdr .hbtn.gear');g.insertAdjacentHTML('afterend','<button class="hbtn">アプリを更新(v'+APPV+')</button>');}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for v in ['c1','c2','c3','e1','e2','e3']:
            for nm, w, h in [('mini', 1133, 744), ('phone', 390, 844)]:
                pg = await b.new_page(viewport={'width': w, 'height': h})
                await pg.goto(F); await pg.wait_for_timeout(1500)
                await pg.evaluate("(c)=>document.head.insertAdjacentHTML('beforeend',c)", CSS)
                await pg.evaluate(JS, v); await pg.wait_for_timeout(500)
                await pg.screenshot(path='samples/mn407%s_%s.png' % (v, nm)); await pg.close()
        return
        pg = await b.new_page(viewport={'width': 1133, 'height': 744})
        await pg.goto(F); await pg.wait_for_timeout(1200); await pg.evaluate(HD); await pg.wait_for_timeout(400)
        await pg.screenshot(path='samples/hd406_mini.png', clip={'x': 0, 'y': 0, 'width': 1133, 'height': 160})
        await b.close()
asyncio.run(main())
