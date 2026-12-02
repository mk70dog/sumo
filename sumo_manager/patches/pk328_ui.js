<script>/* v325 同じ部屋の中で、同じ顔の絵の力士を出さない(ダルマさん「同じ部屋で同じ力士画像は使用しない」)
 ・前は力士の id から機械的に選んでいたので、同じ部屋で重なっていた(5 年遊んだデータで 546 人中 212 人が部屋の中で重なり)。
 ・絵の組(g):ざんばら zb/まげ・体重 cm0〜cm2/関取 sk/外国出身 fr:地域(ざんばらは frz:地域)。組ごとの絵の並び(足りないときは近い組の絵を後ろにつなぐ)から、
   同じ部屋でまだ使っていない絵を選び、力士に覚える(r.pkg 組・r.pk 番号)。組が変わったとき(髪を結う・体重・関取)だけ選び直す。
 ・部屋ごとに id の小さい(古い)力士から順に決めるので、前からいる力士の絵はなるべく替わらない。実在の絵(PIMG)のある力士は数えない。
 ・絵を描き直す(render)ごとに、全部屋の割り当てを確かめる(約 600 人、軽い)。引退した力士は前の割り当てのまま。 */
(function(){
const uniq=a=>{const s=new Set(),o=[];a.forEach(x=>{if(x&&!s.has(x)){s.add(x);o.push(x);}});return o;};
let POOL=null;
function pools(){if(POOL)return POOL;POOL={};const F2=FACE2,F=FACE;
 POOL.zb=uniq([].concat(F2.zb||[],F.zb||[]));
 const cm=F2.cm||[[],[],[]];
 POOL.cm0=uniq([].concat(cm[0],cm[1],cm[2]));POOL.cm1=uniq([].concat(cm[1],cm[0],cm[2]));POOL.cm2=uniq([].concat(cm[2],cm[1],cm[0]));
 POOL.sk=uniq([].concat(F2.sk||[],F.sk||[],cm[2],cm[1]));
 const frAll=uniq([].concat(...Object.values(F2.fr||{})));
 Object.keys(F2.fr||{}).forEach(k=>{POOL['fr:'+k]=uniq([].concat(F2.fr[k]||[],frAll,F.fr||[]));POOL['frz:'+k]=uniq([].concat((F2.frz||{})[k]||[],F2.fr[k]||[],frAll,F.fr||[]));});
 return POOL;}
function grpOf(r){if(r.fr){const k=typeof frReg==='function'?frReg(r):'mn';const z=inZB(r)&&(FACE2.frz||{})[k];return (z?'frz:':'fr:')+(POOL&&POOL['fr:'+k]?k:'mn');}
 if(inZB(r))return 'zb';if(r.d<=1)return 'sk';const w=r.w||140;return 'cm'+(w<120?0:w<150?1:2);}
function start(r,n){return ((r.id||0)*7)%n;}
window.pkAssign=function(){if(typeof G==='undefined'||!G||!G.R||!G.heya||typeof FACE2==='undefined')return;const P=pools();
 const by={};G.order.forEach(id=>{const r=G.R[id];if(!r||r.ret||r.h==null||r.h<0||(typeof PIMG!=='undefined'&&PIMG[r.n]))return;(by[r.h]=by[r.h]||[]).push(r);});
 Object.values(by).forEach(L=>{L.sort((a,b)=>(a.id||0)-(b.id||0));const used=new Set();const todo=[];
  L.forEach(r=>{const g=grpOf(r);const pl=P[g]||P.cm1;if(r.pkg===g&&r.pk!=null&&pl[r.pk]&&!used.has(pl[r.pk])){used.add(pl[r.pk]);}else todo.push([r,g,pl]);});
  todo.forEach(([r,g,pl])=>{const n=pl.length;let j=-1;for(let t=0;t<n;t++){const k=(start(r,n)+t)%n;if(!used.has(pl[k])){j=k;break;}}if(j<0)j=start(r,n);r.pkg=g;r.pk=j;used.add(pl[j]);});});};
const gp0=genPic;genPic=function(r){if(!r)return null;try{const P=pools();if(r.pkg==null||r.pk==null){if(!r.ret)pkAssign();}
  if(r.pkg!=null&&r.pk!=null){const pl=P[r.pkg];if(pl&&pl[r.pk])return pl[r.pk];}}catch(e){}return gp0(r);};
const r0=render0;render0=function(){try{pkAssign();}catch(e){}return r0.apply(this,arguments);};
})();
</script>
