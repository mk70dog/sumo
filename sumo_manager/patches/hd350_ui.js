/* v347 二人相撲の部屋タブで、いちばん上に部屋の名前・設定・メインのタブ(#hdr・#nav)が出ず、部屋の絵より下にあった(ダルマさん iPad の写真「部屋の上部にメインのタブや設定がない」)。
   一人のときと同じ並びにする:二人相撲の帯 → 勝負の帯 → 部屋の名前と設定(#hdr)→ タブ(#nav)→ 待つ欄・今週のようす(.mpc)→ 部屋の中身。 */
{const r0=render0;render0=function(){const x=r0.apply(this,arguments);try{const app=document.getElementById('app');if(!app)return x;
 const band=app.querySelector(':scope > .sbb')||app.querySelector(':scope > .mpb');const hdr=app.querySelector(':scope > #hdr'),nav=app.querySelector(':scope > #nav');
 if(band&&hdr&&nav&&band.nextElementSibling!==hdr){band.after(hdr);hdr.after(nav);const c=app.querySelector(':scope > .mpc');if(c)nav.after(c);}}catch(e){}return x;};}
