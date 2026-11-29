import sys,json
from playwright.sync_api import sync_playwright
f=sys.argv[1]
JS=r"""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;render();
 const t=()=>{const e=document.querySelector('.dsf');return e?e.innerText.replace(/\s+/g,' ').slice(0,40):null;};
 const r=own().find(x=>['負けず嫌い','繊細','冷静','真面目','明るい'].includes(x.per))||own()[0];
 r.per='繊細';UI.view='rikishi';render();showR(r.id);const out=[r.n,r.per,'始め '+t()];
 for(const m of ['kiso','butsu','std']){dsSet(r.id,'m',m);out.push(m+' → '+t()+' 計算 '+dsF(r).toFixed(2)+' 数 '+document.querySelectorAll('.dsf').length);}
 return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1180,'height':820});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_timeout(400);print(json.dumps(pg.evaluate(JS),ensure_ascii=False));print(errs[:3])
