/* v224:顔の絵 20 枚と場面の絵 6 枚(ダルマさんが Gemini で作った架空の人物。実在の人ではない)。
 顔:ざんばら 4(入門から髷が結えるまで)・ちょんまげ 4(幕下以下)・関取 4(白い稽古まわし)・外国出身 4・親方 4。
 ざんばらの期間:入門から 5〜9 場所(力士ごとに固定。約 10〜18 か月。推定。実例:遠藤は入門 2013 年 2 月→初めての髷 2014 年 5 月)。
 ざんばら [i] → ちょんまげ [i] と同じ位置の絵に替わる(i は力士ごとに固定)。
 外国出身:モンゴル・カザフスタンほか=0(軽め)/1(重め)、ジョージア・ブラジル=2、ウクライナ=3。
 実在の人の絵(PIMG・PIMGO)があるときはそちらが先。
 場面:新弟子検査・初めての髷・関取昇進・幕内優勝・断髪式・謝罪会見。自分の部屋のできごとで大きく出す。 */
const FACE=__FACE__;
const SCENE=__SCENE__;
function zbNeed(r){return 5+((r.id||0)%5);}
function inZB(r){return !!r&&!r.fr&&!r.ret&&r.d>=2&&(((r.join||1)>1)||!!r.joinReal)&&(G.bnum-(r.join==null?G.bnum:r.join))<zbNeed(r);}
function frIdx(r){const h=r.home||'';if(/ジョージア|ブラジル|アルメニア|ロシア|エジプト/.test(h))return 2;if(/ウクライナ|ブルガリア|エストニア|チェコ|ハンガリー/.test(h))return 3;return (r.wT||r.w||150)<155?0:1;}
genPic=function(r){if(!r)return null;const i=(r.id||0)%4;if(r.fr)return FACE.fr[frIdx(r)];if(inZB(r))return FACE.zb[i];if(r.d<=1)return FACE.sk[i];return FACE.cm[i];};
function oyHash(n){n=String(n||'');let h=0;for(let k=0;k<n.length;k++)h=(h*31+n.charCodeAt(k))>>>0;return h%4;}
function oyGen(n){return FACE.oy[oyHash(n)];}
(function(){
 const y0=piOy;piOy=function(o){return y0(o)||(o?oyGen(o):null);};
 const s0=piOfS;piOfS=function(s){return s0(s)||(s&&s.role==='co'?oyGen(s.n):null);};
})();
/* ---------- 場面 ---------- */
function scInit(){if(!G||G.scV)return;G.scV=1;Object.values(G.R||{}).forEach(r=>{if(!r)return;r.sc1=1;if(r.d<=1)r.scS=1;r.scY=(r.yu&&r.yu[0])||0;if(inZB(r))r.zbOn=1;if(r.ret)r.sc5=1;});}
function scPush(x){(UI.scQ=UI.scQ||[]).push(x);if(UI.scQ.length>8)UI.scQ.splice(0,UI.scQ.length-8);}
function scScan(){if(!G||!G.R||UI.title)return;scInit();const me0=ME();const L=Object.values(G.R).filter(r=>r&&r.h===me0);const nw=[];
 L.forEach(r=>{
  if(!r.sc1){r.sc1=1;if(!r.ret&&G.bnum-(r.join==null?G.bnum:r.join)<=1)nw.push(r.n);}
  if(r.ret){if(!r.sc5){r.sc5=1;if((r.nSk||0)>=1)scPush({k:'danpatsu',id:r.id});}return;}
  if(inZB(r))r.zbOn=1;else if(r.zbOn&&!r.sc2){r.sc2=1;scPush({k:'mage',id:r.id});}
  if(r.d<=1&&!r.scS){r.scS=1;scPush({k:'seki',id:r.id});}
  const y=(r.yu&&r.yu[0])||0;if(y>(r.scY||0)){r.scY=y;scPush({k:'yusho',id:r.id});}else if(r.scY==null)r.scY=y;
 });
 if(nw.length)scPush({k:'kensa',ns:nw.filter(n=>n)});}
const SCT2={kensa:'新弟子検査',mage:'初めての髷',seki:'関取昇進',yusho:'幕内優勝',danpatsu:'断髪式',kaiken:'謝罪会見'};
function scText(x,r){const n=r?esc(r.n):'';switch(x.k){
 case 'kensa':return ['入門',(x.ns&&x.ns.length?x.ns.map(esc).join('・'):'新弟子')+'が新弟子検査を受けました。身長と体重を測る間、背筋を伸ばして息を止めています。長い道のりの、最初の一歩です。'];
 case 'mage':return [n,'髪が伸びて、床山さんが初めて髷を結いました。ざんばら頭は卒業です。兄弟子たちが戸口からのぞいています。'];
 case 'seki':return [n+' 関取に','十両昇進が決まり、部屋で鯛を持ち上げて祝いました。これからは給料が出て、付け人がつき、白いまわしで稽古をします。'];
 case 'yusho':return [n+' 優勝','千秋楽の表彰式で、天皇賜杯を抱きました。土俵の上で、こらえていた涙があふれます。'];
 case 'danpatsu':return [n,'土俵の上で、最後に師匠がはさみを入れました。長い力士人生が終わりました。'];
 case 'kaiken':return [n?n+'の不祥事':'謝罪会見','親方'+(n?'と'+n:'')+'が、記者の前で深く頭を下げました。'];}return ['',''];}
function scShow(){const q=UI.scQ;if(!q||!q.length||UI.title||!G)return;if(document.querySelector('#mdl.on')||UI.bkGo||(UI.bkQ&&UI.bkQ.length))return;
 const x=q.shift();const r=x.id!=null?G.R[x.id]:null;if(x.id!=null&&!r)return scShow();
 if(x.k==='seki'&&r&&(UI.bkSh||{})[r.n])return scShow();
 const T=scText(x,r);
 openM('<div class="memx scx"><img class="scimg" src="'+SCENE[x.k]+'" alt=""><div class="memk">'+SCT2[x.k]+'</div><h2>'+T[0]+'</h2><p class="kaku">'+T[1]+'</p><button class="btn main" onclick="closeM();setTimeout(scShow,200)">OK</button></div>');}
(function(){
 /* 番付編成会議の「新十両!」の画面に、関取昇進の絵を出す(その力士の関取昇進の場面は出さない) */
 try{const mb=document.getElementById('mbox');if(mb&&window.MutationObserver)new MutationObserver(()=>{try{const m=mb.querySelector('.memx');if(!m||m.querySelector('.scimg'))return;const k=m.querySelector('.memk'),h=m.querySelector('h2');
  if(k&&h&&k.textContent==='番付編成会議'&&/ 新十両!$/.test(h.textContent)){m.insertAdjacentHTML('afterbegin','<img class="scimg" src="'+SCENE.seki+'" alt="">');(UI.bkSh=UI.bkSh||{})[h.textContent.replace(/ 新十両!$/,'')]=1;}}catch(e){}}).observe(mb,{childList:true});}catch(e){}
 const rv0=resolveEv;resolveEv=function(id,i){const e=(G.ev||[]).find(z=>z.id===id);const k=e&&e.k,rid=e&&e.rid;const m=rv0.apply(this,arguments);try{if(k==='scand'&&i===0)scPush({k:'kaiken',id:rid});}catch(z){}return m;};
 const rn=render;render=function(){const x=rn.apply(this,arguments);try{scScan();if(UI.scQ&&UI.scQ.length)setTimeout(scShow,450);}catch(e){console.error(e);}return x;};
})();
