# 見本 scr12:力士タブに相撲部屋の宿舎(大部屋)の雰囲気(ダルマさん「力士タブ 殺風景なので相撲部屋宿舎のような雰囲気を出したい」→ ジェミニの絵 img/rk/oobeya_src.jpg)
# scr12a=上に横長の絵 / scr12b=「弟子たち」の欄の後ろにうすく敷く / scr12c=上に絵+札を木札風・見出しを名札掛け風
# 使い方: python3 tools/mkscr12samples.py → samples/scr12a〜c.html
import io, base64
from PIL import Image
im = Image.open('img/rk/oobeya_src.jpg').convert('RGB'); w, h = im.size
im = im.crop((int(w*.03), int(h*.04), int(w*.97), int(h*.96))); im = im.resize((1600, round(1600*im.size[1]/im.size[0])), Image.LANCZOS)
bio = io.BytesIO(); im.save(bio, 'JPEG', quality=74, optimize=True); IMG = 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
base = open('sumo_manager_v376.html', encoding='utf-8').read()
BAN = ".rkban{display:block;width:100%;height:clamp(150px,24vw,260px);object-fit:cover;object-position:center 58%;border-radius:10px;margin:0 0 12px;border:1px solid #6b5432;box-shadow:0 4px 14px #0008}"
WOOD = (".card:has(.fuda.rk8){background:linear-gradient(180deg,#3b2a1a,#2a1d12)!important;border:1px solid #7a5a34!important;box-shadow:inset 0 0 0 1px #00000055,0 2px 8px #0007}"
        "details.kacc:has(.card){background:#1a120b!important;border-color:#6b4a28!important}"
        "details.kacc:has(.card)>summary{background:repeating-linear-gradient(90deg,#6e4c2b 0 2px,#7a5633 2px 9px,#6a482a 9px 11px,#7d5936 11px 18px);border-radius:8px 8px 0 0;border-bottom:2px solid #3d2a17}"
        "details.kacc:has(.card)>summary b{color:#fff3d6;text-shadow:0 1px 2px #000}details.kacc:has(.card)>summary small,details.kacc:has(.card)>summary::after{color:#f0dcb0!important}")
BG = ("#app .pn.rkbg{background:linear-gradient(rgba(16,11,7,.78),rgba(16,11,7,.86)),url(__IMG__) center 55%/cover!important}"
      "#app .pn.rkbg details.kacc{background:rgba(18,13,9,.55)!important}")
V = {'scr12a': ('上に大部屋の絵', BAN, 1, 0), 'scr12b': ('欄の後ろにうすく敷く', BG, 0, 1), 'scr12c': ('上に絵+札を木札風・見出しを名札掛け風', BAN + WOOD, 1, 0)}
for k, (n, css, ban, bg) in V.items():
    js = ("<script>(function(){const IMG='" + IMG + "';const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='rikishi'){"
          "const h=[...document.querySelectorAll('.pn>h2')].find(e=>e.textContent.trim().startsWith('弟子たち'));if(h){const pn=h.parentElement;"
          + ("if(!pn.querySelector('.rkban'))h.insertAdjacentHTML('afterend','<img class=\"rkban\" src=\"'+IMG+'\" alt=\"\">');" if ban else "")
          + ("pn.classList.add('rkbg');" if bg else "") + "}}}catch(e){console.error(e)}return x;};})();</script>"
          "<script>window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();save();UI.view='rikishi';render();document.querySelectorAll('details.kacc').forEach(d=>d.open=true);rkDeco();"
          "const h=[...document.querySelectorAll('.pn>h2')].find(e=>e.textContent.trim().startsWith('弟子たち'));if(h)h.scrollIntoView();window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));</script>")
    s = base.replace('</body>', '<style>' + css.replace('__IMG__', IMG) + '</style>' + js + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + k + ':' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v376</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok')
