import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
JS=r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 const r=own().find(x=>x.d>=2)||own()[0];const pre=me().pre||'';const S=[shikona(me().pre),shikona(me().pre),shikona()];
 openM('<h2>四股名を変える<span class="sub" style="margin-left:10px">'+esc(r.n)+'('+esc(r.rkS)+')</span></h2>'+
 '<p class="kaku" style="font-size:13px">改名届は、場所が終わってから番付編成会議までに出し、会議で認められると<b>次の番付から</b>新しい四股名になります。いまは「2027年 初場所」の番付から変わります。</p>'+
 '<label class="kmL">新しい四股名<input class="kmI" value="'+esc(S[0])+'" maxlength="6"></label>'+
 '<div class="kmS"><span class="mute">候補:</span>'+S.map(x=>'<button class="pc">'+esc(x)+'</button>').join('')+'<button class="pc">ほかの候補</button></div>'+
 '<div class="kmS"><span class="mute">ゆかりの四股名:</span><button class="pc">師匠の四股名「安芸乃島」を継ぐ</button><button class="pc">引退した部屋の先輩の四股名を継ぐ</button></div>'+
 '<div class="kmS"><span class="mute">冠字(部屋の字):</span><b>'+esc(pre||'(なし)')+'</b><span class="mute" style="font-size:12px">を入れると部屋らしい名前になります</span></div>'+
 '<div class="kmN">・本人の気持ちが少し上がります(気力 +4)。<br>・名前が知られた関取ほど、しばらく人気が少し下がります(験担ぎの改名は下がりません)。<br>・番付・星取表・記録には「(旧 '+esc(r.n)+')」と並べて出ます。<br>・いま土俵にいるほかの力士と同じ名前、実在の力士の名前は使えません。</div>'+
 '<div class="btns"><button class="btn main">改名届を出す</button><button class="btn">やめる</button></div>');
 document.head.insertAdjacentHTML('beforeend','<style>.kmL{display:block;font-weight:700;margin:8px 0}.kmI{display:block;margin-top:4px;font-size:22px;padding:6px 10px;width:220px;font-family:"Hiragino Mincho ProN",serif}.kmS{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:6px 0}.kmN{font-size:12px;line-height:1.7;margin:10px 0;padding:8px 10px;border-radius:6px;background:rgba(201,162,74,.12)}</style>');
 return [r.n,pre,S];}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,820)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);print(pg.evaluate(JS));pg.wait_for_timeout(300)
        pg.locator('#mbox').screenshot(path=f'/home/claude/km/km238_{name}.png')
    print(errs)
