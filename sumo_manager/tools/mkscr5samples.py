# 見本 scr5・scr6:新弟子の札に小さな絵、素質は名前の右(ダルマさん「新弟子のパネルにも小さな画像を表示 素質は名前の右に表示 サンプル」)
# 絵はジェミニで描いた架空の 100 人の「入門のころ」(data/src/age368/pNNN_1.jpg)。国と体つきで候補に当てる(見本では簡単に)。
# scr5=顔の切り抜き(四角) / scr6=全身の細い札
# 使い方: python3 tools/mkscr5samples.py → samples/scr5.html・scr6.html(#list=今年の候補 / #mm=見守りの名簿)
import json, base64, io
from PIL import Image
base = open('sumo_manager_v366.html', encoding='utf-8').read()
P = json.load(open('data/gem368_people.json', encoding='utf-8'))
def b64(im, q=72):
    bio = io.BytesIO(); im.convert('RGB').save(bio, 'JPEG', quality=q); return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
FACE, BODY, META = {}, {}, {}
for x in P:
    im = Image.open('data/src/age368/%s_1.jpg' % x['id']); w, h = im.size
    f = im.crop((int(w*.17), int(h*.06), int(w*.83), int(h*.06)+int(w*.66))).resize((96, 96), Image.LANCZOS)
    b = im.crop((int(w*.06), int(h*.03), int(w*.94), int(h*.97))).resize((60, 136), Image.LANCZOS)
    FACE[x['id']] = b64(f); BODY[x['id']] = b64(b)
    META[x['id']] = [0 if x['country'] == '日本' else 1, x['build'], x['h']]
CSS = r'''<style>
.nr.nc .gr{display:none}.nr.nc{align-items:flex-start}
.pzf{width:60px;height:60px;border-radius:10px;object-fit:cover;flex:none;border:1px solid #c9a24a88;margin-right:12px;background:#2a241c}
.pzb{width:46px;height:104px;border-radius:6px;object-fit:cover;flex:none;border:1px solid #c9a24a88;margin-right:12px;background:#2a241c}
.gk{display:inline-flex;align-items:center;justify-content:center;min-width:26px;height:24px;padding:0 6px;border-radius:6px;font:700 15px/1 serif;margin-left:8px;vertical-align:middle}
.gk.gS{background:linear-gradient(#f6d97a,#c99a2e);color:#3a2600}.gk.gA{background:#c9a24a33;color:#f3c64a;border:1px solid #f3c64a}
.gk.gB{background:#1e3324;color:#8fd49a;border:1px solid #8fd49a}.gk.gC{background:#22303a;color:#9fc3dc;border:1px solid #9fc3dc}.gk.gD{background:#2a2a2a;color:#bbb;border:1px solid #888}
.mmc h4 .pzf{width:48px;height:48px;margin-right:4px}.mmc h4 .pzb{width:34px;height:78px;margin-right:4px}
.mmc .mmhd{display:flex;gap:10px;align-items:flex-start}.mmc .mmhd>div{flex:1;min-width:0}
</style>'''
JS = r'''<script>
(function(){const V='__V__';const T=location.hash.slice(1)||'list';const FACE=__FACE__,BODY=__BODY__,META=__META__;
 function bOf(r){const b=r.w/Math.pow(r.ht/100,2);if(r.ht<172)return 'kohei';if(b>=48)return 'chokyo';if(b>=42)return 'kyokan';if(b>=37)return 'anko';if(r.ht>=188&&b<33)return 'hoso';if(b>=32)return 'gash';return 'futsu';}
 function imgOf(p){const r=p.r;const fr=p.kind==='海外'||r.fr?1:0;const b=bOf(r);let L=Object.keys(META).filter(k=>META[k][0]===fr&&META[k][1]===b);if(!L.length)L=Object.keys(META).filter(k=>META[k][0]===fr);
  let h=0;const s=(p.n||'')+p.cid;for(let i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;const id=L[h%L.length];return (V==='scr5'?FACE:BODY)[id];}
 const cls=V==='scr5'?'pzf':'pzb';
 function deco(){document.querySelectorAll('.nr.nc').forEach(c=>{if(c.querySelector('.'+cls))return;const g=c.querySelector('.gr');const nm=c.querySelector('.t b');if(!nm)return;const p=(G.pros||[]).find(x=>x.n===nm.textContent);if(!p)return;
   c.insertAdjacentHTML('afterbegin','<img class="'+cls+'" src="'+imgOf(p)+'" alt="">');if(g){nm.insertAdjacentHTML('afterend','<span class="gk '+[...g.classList].find(x=>/^g[SABCD]$/.test(x))+'">'+g.textContent+'</span>');}});
  document.querySelectorAll('.mmc').forEach(c=>{if(c.querySelector('.'+cls))return;const h=c.querySelector('h4');if(!h)return;const n=h.childNodes[0].textContent.trim();const m=(G.mimi||[]).concat(G.mimiOf||[]).find(x=>x.p.n===n);if(!m)return;
   const yr=[...h.querySelectorAll('.yr')].find(e=>/素質/.test(e.textContent));if(yr){const g=yr.textContent.replace('素質','').trim();yr.remove();h.childNodes[0].after(Object.assign(document.createElement('span'),{className:'gk g'+g,textContent:g}));}
   h.insertAdjacentHTML('afterbegin','<img class="'+cls+'" src="'+imgOf(m.p)+'" alt="">');h.style.alignItems='center';});}
 const R0=render;render=function(){const x=R0.apply(this,arguments);try{deco();}catch(e){console.error(e)}return x;};
 window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();mmInit();
  for(let i=0;i<3;i++){const m=mmNew();m.en=30+i*15;G.mimi.push(m);}const L=mmTanList(G.mimi[0]);mmSetTan(G.mimi[0].id,L[0].t,L[0].id);
  save();UI.view='scout';UI.scT=T==='mm'?'mm':'';render();window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));})();
</script>'''
NOTE = {'scr5': 'scr5:顔の切り抜き(四角)・素質は名前の右', 'scr6': 'scr6:全身の細い札・素質は名前の右'}
for k, n in NOTE.items():
    js = JS.replace('__V__', k).replace('__FACE__', json.dumps(FACE if k == 'scr5' else {})).replace('__BODY__', json.dumps(BODY if k == 'scr6' else {})).replace('__META__', json.dumps(META))
    s = base.replace('</body>', CSS + js + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 ' + n + '</div></body>', 1)
    s = s.replace('<title>Grand Sumo Manager v366</title>', '<title>見本 %s</title>' % k, 1)
    open('samples/%s.html' % k, 'w', encoding='utf-8').write(s)
print('ok', sum(len(v) for v in FACE.values())//1024, 'KB face', sum(len(v) for v in BODY.values())//1024, 'KB body')
