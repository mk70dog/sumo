import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1]
JS=r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 const co=G.staff.filter(s=>s.role==='co');const r=own().find(x=>x.d>=2&&x.age<24)||own()[0];r.per='繊細';
 const c=co[0];const pic=c?piOfS(c):null;const cn=c?c.n.replace(/^元・/,'')+'親方':'師匠';
 const sp=(G.heya[ME()].oy&&G.heya[ME()].oy.n)||'師匠';
 showR(r.id);const d=document.querySelector('#mbox .dsf');
 const face=(src,n,role)=>'<div class="mtf">'+(src?'<img src="'+src+'">':'<div class="mtn">親</div>')+'<div><b>'+n+'</b><small>'+role+'</small></div></div>';
 const box=(lab,inner)=>'<div class="mtc"><div class="mtl">'+lab+'</div>'+inner+'</div>';
 const num=(t,cls,w,note)=>'<div class="mtv">合い具合 <b class="'+cls+'">'+t+'</b><span class="dsbar mtb"><i style="width:'+w+'%;'+(cls==='q'?'filter:blur(3px);opacity:.5':'')+'"></i></span><span class="mute" style="font-size:12px">'+note+'</span></div>';
 const say=t=>'<div class="mts">「'+t+'」</div>';
 const h=box('① 方針を「基礎で土台」に変えた直後',face(pic,cn,'担当・部屋付き親方 目利き 14')+say('あの子に荒っぽい稽古は向かんと思っとった。基礎なら合いそうですな。')+num('×?.??','q',50,'まだ手応えは見えない(稽古を重ねると見えてくる)'))+
  box('② 2 週あと',face(pic,cn,'担当・部屋付き親方')+say('四股の踏み方が変わってきました。悪くない。')+num('×1.1 前後','g',47,'あと 2 週ではっきりする'))+
  box('③ 1 場所あと(はっきりした)',face(pic,cn,'担当・部屋付き親方')+say('やはり基礎が合っとる。この子はこのまま行きましょう。')+num('×1.12','kin',49,'確か。育成ノートに「繊細な子は基礎」と書ける'))+
  box('④ 見立てが分かれたとき(目利きの低い親方は外れることも)',face(pic,cn,'担当・部屋付き親方 目利き 14')+say('基礎で合っとると思います。')+face(null,sp,'師匠 目利き 8')+say('もっとぶつからせた方が伸びるんじゃないか?')+num('×?.??','q',50,'どちらが正しいかは、稽古を重ねるとわかる'));
 d.outerHTML='<div class="mtw">'+h+'</div>';
 document.head.insertAdjacentHTML('beforeend','<style>.mtw{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}.mtc{border:1px solid rgba(201,162,74,.5);border-radius:8px;padding:8px 10px;background:rgba(255,255,255,.03)}.mtl{font-size:12px;color:#c9a24a;font-weight:700;margin-bottom:6px}.mtf{display:flex;gap:8px;align-items:center}.mtf img{width:44px;height:44px;border-radius:50%;object-fit:cover;object-position:top;border:2px solid #c9a24a}.mtn{width:44px;height:44px;border-radius:50%;background:#7a1f1f;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800}.mtf b{display:block;font-size:14px}.mtf small{font-size:11px;opacity:.75}.mts{font-size:13px;margin:4px 0 6px 52px;line-height:1.5}.mtv{display:flex;gap:8px;align-items:center;flex-wrap:wrap;font-size:14px}.mtv b{font-size:20px}.mtv b.q{color:#999;letter-spacing:1px}.mtv b.g{color:#e6d39a}.mtv b.kin{color:#f0c75e}@media(max-width:600px){.mtw{grid-template-columns:1fr}}</style>');
 document.querySelector('.mtw').scrollIntoView();return [cn,!!pic,sp,co.length];}"""
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('ipad',(1180,820)),('phone',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]},device_scale_factor=2);pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f);pg.wait_for_timeout(400);print(pg.evaluate(JS));pg.wait_for_timeout(300)
        pg.locator('.mtw').screenshot(path=f'/home/claude/mt/mt236_{name}.png')
    print(errs)
