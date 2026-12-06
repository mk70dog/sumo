/* v441:管理栄養士 2 人・後援会長 6 人の絵(ダルマさんが Gemini で作った架空の人物。data/staff441.json、依頼書 docs/gemini_staff441.txt)。
 管理栄養士は部屋ごとに 3 人から 1 人。後援会長は 旅館 3(うち女性 1)・酒造 3・商工会議所の会頭 3 から名前で選ぶ。
 新しく決まる後援会長が旅館のときは 3 割で女性(女将あがりの主人。割合は推定)。 */
const ST6=__ST6__;
(function(){
 const H=n=>{n=String(n||'');let h=0;for(let k=0;k<n.length;k++)h=(h*31+n.charCodeAt(k))>>>0;return h;};
 const by=(L,n)=>L&&L.length?L[H(n)%L.length]:null;
 const hn=()=>{try{return (typeof me==='function'&&me()&&me().n)||'';}catch(e){return '';}};
 // 管理栄養士
 const DI=[TRIMG.diet].concat(ST6.diet);
 const c0=window.conPI;window.conPI=function(k,pk){if(k==='diet'){if(pk==null){try{const c=conPick('diet');pk=c&&c.k;}catch(e){}}if(pk!=='sp')return by(DI,hn()+'栄養士');}return c0(k,pk);};
 // 後援会長
 const K=STF.kai,k0=kaiPic;
 const KA=[[/旅館/,[K[1]].concat(ST6.ryokan)],[/酒造/,[K[2]].concat(ST6.sake)],[/商工|会頭/,[K[3]].concat(ST6.kaito)]];
 kaiPic=function(job,n){job=job||'';let fem=0;try{const P=typeof spInit==='function'?spInit():G.sp;if(P&&P.kai&&(n==null||n===P.kai.n)&&P.kai.job===job){n=P.kai.n;fem=P.kai.fem;}}catch(e){}
  if(fem&&/旅館/.test(job))return ST6.ryokanF[0];
  for(const [re,L] of KA)if(re.test(job))return by(L,n||job);return k0(job,n);};
 const mk0=mkKai;mkKai=function(){const k=mk0.apply(this,arguments);if(k&&/旅館/.test(k.job)&&Math.random()<.3){k.n=pick(FAM)+' '+pick(OKN);k.fem=1;}return k;};
})();
