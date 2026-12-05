# 見本 scr17(もと scr9、v386 に合わせて作り直し 12-05):ジェミニの絵をゲームに入れる(ダルマさん「実施」12-04)。
# 弟子 1 人に 1 人の絵(r.gp)を決め、年数と番付で絵が変わる。札を開くと「まわし/浴衣」を切りかえ。力士タブの小さな顔も同じ絵から。
# 見本では 20 人分(p001〜p010:浴衣あり、p119〜p128:ざんばらあり)だけ埋め込む。
# 使い方: python3 tools/mkscr17samples.py → samples/scr17.html(#list / #card / #yukata / #stages)
import json, base64, io
from PIL import Image
base = open('sumo_manager_v386.html', encoding='utf-8').read()
D = 'data/src/age368/'
P = json.load(open('data/gem368_people.json', encoding='utf-8'))
meta = {x['id']: x for x in P}
IDS = ['p%03d' % i for i in list(range(119, 129)) + list(range(179, 189))]
def b64(path, w=150, h=334):
    im = Image.open(path).convert('RGB'); W, H = im.size
    im = im.crop((int(W*.03), int(H*.02), int(W*.97), int(H*.98))).resize((w, h), Image.LANCZOS)
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=68); return 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()
import os
G = {}
for i in IDS:
    G[i] = {s: b64(D + '%s_%s.jpg' % (i, s)) for s in ['1', 'z', '2', '3', 'k', 'y'] if os.path.exists(D + '%s_%s.jpg' % (i, s))}
YK = json.load(open('data/src/yk370/list.json', encoding='utf-8'))
YKR = {x['name']: b64('data/src/yk370/%s_y.jpg' % x['id']) for x in YK if x.get('kind') == 'PIMG'}
CSS = r'''<style>
.gpt{display:flex;gap:4px;margin-top:6px;justify-content:center}.gpt button{font-size:12px;padding:4px 10px;border-radius:14px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;cursor:pointer}.gpt button.on{background:#c9a24a;color:#1a1408;font-weight:700}
.gpstg{margin:10px 0;padding:10px;border:1px solid #ffffff22;border-radius:10px}.gpstg h3{margin:0 0 6px;font-size:14px}.gpstg .row{display:flex;gap:8px;overflow-x:auto}.gpstg figure{margin:0;text-align:center;font-size:11px;flex:none}.gpstg img{width:80px;height:178px;object-fit:cover;border-radius:6px;border:1px solid #c9a24a66;display:block}.gpstg figure.now img{border:2px solid #f3c64a}.gpstg figure.no img{opacity:.25}
.card .fuda.rk8 .rkf.gp{background-size:330% auto;background-position:50% 5%}
#mbox figure.pim1 .gpt{margin-top:10px;justify-content:flex-start}
</style>'''
JS = r'''<script>
(function(){const GI=__G__,YKR=__YKR__;const T=location.hash.slice(1)||'list';
 const ST=[['1','新弟子'],['z','ざんばら'],['2','ちょんまげ'],['3','ベテラン'],['k','関取']];
 function stg(r){const yrs=(G.bnum-(r.join||G.bnum))/6;if((r.age||0)>=34&&GI[r.gq]['3'])return '3';if(r.d<=1)return 'k';if(yrs<1)return '1';if(yrs<2.5&&GI[r.gq].z)return 'z';if(yrs<2.5)return '1';return '2';}
 window.gpPic=function(r,s){if(!r||!r.gq||!GI[r.gq])return null;s=s||stg(r);return GI[r.gq][s]||GI[r.gq]['2'];};
 const p0=piOfR;piOfR=function(r){return gpPic(r)||p0(r);};
 let YK=0;
 const s0=showR;showR=function(id){const x=s0.apply(this,arguments);try{const r=G.R[id];const f=document.querySelector('#mbox figure.pim1');if(!r||!f)return x;
   if(!(r.gq&&GI[r.gq])&&YKR[r.n]){const im=f.querySelector('img');if(YK)im.src=YKR[r.n];f.insertAdjacentHTML('beforeend','<div class="gpt"><button class="'+(YK?'':'on')+'" onclick="gpYK(0,'+id+')">まわし</button><button class="'+(YK?'on':'')+'" onclick="gpYK(1,'+id+')">浴衣</button></div>');return x;}
   if(!r.gq||!GI[r.gq])return x;const im=f.querySelector('img');const s=stg(r);
   im.src=YK&&GI[r.gq].y?GI[r.gq].y:gpPic(r);
   if(GI[r.gq].y)f.insertAdjacentHTML('beforeend','<div class="gpt"><button class="'+(YK?'':'on')+'" onclick="gpYK(0,'+id+')">まわし</button><button class="'+(YK?'on':'')+'" onclick="gpYK(1,'+id+')">浴衣</button></div>');
   const box=document.querySelector('#mbox');const tab=box.querySelector('.tabs,.mtabs')||box.children[2];
   const h='<div class="gpstg"><h3>'+esc(r.n)+'の歩み <span class="mute" style="font-size:11px">(いまの絵に枠。まだ来ていない時期はうすく)</span></h3><div class="row">'+ST.filter(t=>GI[r.gq][t[0]]).map(t=>'<figure class="'+(t[0]===s?'now':'')+'"><img src="'+GI[r.gq][t[0]]+'"><figcaption>'+t[1]+'</figcaption></figure>').join('')+'</div></div>';
   const rt=box.querySelector('.rtabs');if((UI.rtab||0)===2&&rt)rt.insertAdjacentHTML('afterend',h);/* 歩みの絵は「記録」タブに(ダルマさん「あゆみ画像は記録タブで表示」) */}catch(e){console.error(e)}return x;};
 window.gpYK=function(v,id){YK=v;showR(id);};
 window.addEventListener('load',()=>setTimeout(()=>{try{localStorage.clear();localStorage.setItem('sumoSkin','urushik');newGameReal('木瀬');UI.title=0;UI.start=0;G.ev=[];nextCycle();
  const ks=Object.keys(GI);const F=own().filter(r=>!(typeof PIMG!=='undefined'&&PIMG[r.n]));F.forEach((r,i)=>{r.gq=ks[i%ks.length];});
  const a=F.find(r=>r.d<=2)||F[0];if(a){a.gq='p183';a.d=1;}const b=F.find(r=>r!==a&&r.d>=3);if(b){b.gq='p120';b.join=G.bnum-8;}
  save();UI.view='rikishi';render();document.querySelectorAll('details.kacc').forEach(d=>d.open=true);render();
  if(T==='card'&&a)showR(a.id);if(T==='yukata'&&a){YK=1;showR(a.id);}if(T==='stages'&&b){UI.rtab=2;showR(b.id);}if(T==='stages2'&&a){UI.rtab=2;showR(a.id);}if(T==='real'){const c=own().find(r=>YKR[r.n]);if(c){YK=1;showR(c.id);}}setTimeout(()=>{document.querySelectorAll('.card[onclick^="showR("]').forEach(c=>{const m=c.getAttribute('onclick').match(/showR\((\d+)/);const r=G.R[+m[1]];if(r&&r.gq){const f=c.querySelector('.rkf');if(f){f.classList.add('gp');f.style.backgroundImage='url('+gpPic(r)+')';}}});},50);window.__ok=1;}catch(e){console.error(e);window.__err=String(e)}},300));})();
</script>'''
s = base.replace('</body>', CSS + JS.replace('__G__', json.dumps(G)).replace('__YKR__', json.dumps(YKR)) + '<div style="position:fixed;left:6px;bottom:6px;background:#000c;color:#fff;font:13px sans-serif;padding:4px 8px;border-radius:6px;z-index:9999">見本 scr17:ジェミニの絵を弟子に(20 人分だけ入れた見本)</div></body>', 1)
s = s.replace('<title>Grand Sumo Manager v386</title>', '<title>見本 scr17</title>', 1)
open('samples/scr17.html', 'w', encoding='utf-8').write(s)
print('ok', len(G))
