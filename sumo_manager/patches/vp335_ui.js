/* v332 同じ力士が育つ「成長の 6 枚」(ジェミニの絵 data/src/vari/v01〜v12。ダルマさん「実施」、見本 samples/vari_6mai.jpg)
 ・人(VARI[i]):1〜10 人目=日本出身、11・12 人目=モンゴル出身。本物の絵(PIMG)のない力士に、1 人 1 人を割り当てる(r.vp。-1=割り当てなし=今までの絵)。
 ・同じ部屋で同じ人を 2 人に使わない。はじめに決めるときは若い力士から。一度決めたら引退まで変えない。新しく入った弟子は、部屋で空いている人があればもらう。
 ・6 枚の選び方(上から):34 歳以上=ベテラン/まげが結えない=ざんばら/関取=白まわし/150kg 以上=太め/120kg 以上=ふつう/それ未満=細身。 */
(function(){
const JP=[0,1,2,3,4,5,6,7,8,9],MN=[10,11];
function kind(r){if(r.fr)return (typeof frReg==='function'&&frReg(r)==='mn')?'mn':null;return 'jp';}
function zb(r){return r.d>=2&&(((r.join||1)>1)||!!r.joinReal)&&(G.bnum-(r.join==null?G.bnum:r.join))<zbNeed(r);}
function stage(r){if((r.age||0)>=34)return 5;if(zb(r))return 0;if(r.d<=1)return 4;const w=r.w||140;return w>=150?3:w>=120?2:1;}
window.vpAssign=function(){if(typeof G==='undefined'||!G||!G.R||!G.order)return;const by={};
 G.order.forEach(id=>{const r=G.R[id];if(!r||r.h==null||r.h<0||(typeof PIMG!=='undefined'&&PIMG[r.n]))return;const k=kind(r);if(!k){if(r.vp==null)r.vp=-1;return;}if(r.ret)return;const key=r.h+':'+k;(by[key]=by[key]||[]).push(r);});
 Object.keys(by).forEach(key=>{const L=by[key];const k=key.split(':')[1];const P=k==='mn'?MN:JP;const used=new Set();
  L.forEach(r=>{if(r.vp!=null&&r.vp>=0){if(P.includes(r.vp)&&!used.has(r.vp))used.add(r.vp);else r.vp=null;}});
  L.filter(r=>r.vp==null).sort((a,b)=>(a.age||0)-(b.age||0)||(a.id||0)-(b.id||0)).forEach(r=>{const free=P.filter(x=>!used.has(x));if(!free.length){r.vp=-1;return;}const x=free[(r.id||0)%free.length];r.vp=x;used.add(x);});});};
window.vpPic=function(r){if(!r||typeof VARI==='undefined'||r.vp==null||r.vp<0||!VARI[r.vp])return null;return VARI[r.vp][stage(r)]||null;};
const gp=genPic;genPic=function(r){if(!r)return null;try{if(r.vp==null&&!r.ret)vpAssign();const v=vpPic(r);if(v)return v;}catch(e){}return gp(r);};
const r0=render0;render0=function(){try{vpAssign();}catch(e){}return r0.apply(this,arguments);};
})();
