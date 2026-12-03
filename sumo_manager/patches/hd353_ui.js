/* v350 ①二人相撲で、つながりの知らせ(.cnx「回数の上限です」など)が出ているときも、勝負の帯・部屋の名前と設定・タブ・今週のようすを上に並べる(ダルマさん iPad の写真「上部にタブがない」)。
   v347 の並べ直しは勝負の帯(.sbb)を目じるしにしていたが、知らせが出ると .sbb 自体が部屋の絵より下にあった。いちばん上の帯(.mpb)と知らせ(.cnx)のすぐ下に、.sbb → #hdr → #nav → .mpc の順で並べる。
   ②知らせの「(いま動いています前から)」の言い方の間違い:v344 の一覧の時刻の関数 mpAgo が、つながりの知らせの mpAgo(何秒・何分)を上書きしていた。一覧の方を mpAgoL に分けた。 */
{const r0=render0;render0=function(){const x=r0.apply(this,arguments);try{const app=document.getElementById('app');if(!app)return x;
 let a=app.querySelector(':scope > .mpb');if(!a)return x;while(a.nextElementSibling&&a.nextElementSibling.classList.contains('cnx'))a=a.nextElementSibling;
 [app.querySelector(':scope > .sbb'),app.querySelector(':scope > #hdr'),app.querySelector(':scope > #nav'),app.querySelector(':scope > .mpc')].forEach(el=>{if(!el)return;if(a.nextElementSibling!==el)a.after(el);a=el;});}catch(e){}return x;};}
function mpAgo(t){const s=Math.max(0,Math.round((Date.now()-t)/1000));return s<60?s+' 秒':Math.floor(s/60)+' 分';}
