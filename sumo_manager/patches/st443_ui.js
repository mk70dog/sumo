/* v440:タニマチ・後援会長・記者・商店街の人の絵 20 人(ダルマさんが Gemini で作った架空の人物。data/staff440.json、依頼書 docs/gemini_staff440.txt)。
 タニマチは職業ごとに 1〜3 枚から名前で選ぶ(前は運送・不動産・食品・呉服・焼肉が全部同じ絵)。新しい職業「ネット通販会社 社長」(女性)を足した。
 後援会長は元市議会議長・地方銀行の元頭取に専用の絵、建設会社は 2 枚。仲の良い記者・となりの商店街は部屋ごとに 3 人から 1 人(いつも同じ人)。 */
const ST5=__ST5__;
(function(){
 const H=n=>{n=String(n||'');let h=0;for(let k=0;k<n.length;k++)h=(h*31+n.charCodeAt(k))>>>0;return h;};
 const by=(L,n)=>L&&L.length?L[H(n)%L.length]:null;
 const T=STF.tm,K=STF.kai;
 const TM=[[/運送/,[T[0]].concat(ST5.tm['運送'])],[/不動産/,ST5.tm['不動産']],[/食品/,ST5.tm['食品']],[/呉服/,ST5.tm['呉服']],[/焼肉/,ST5.tm['焼肉']],[/通販/,ST5.tm['通販']],
  [/IT/,[T[1]]],[/女将/,[T[2]].concat(ST5.tm['女将'])],[/病院/,[T[3]].concat(ST5.tm['病院'])]];
 if(typeof TMJOB!=='undefined'&&!TMJOB.some(x=>/通販/.test(x[0])))TMJOB.push(['ネット通販会社 社長','f']);
 tmPic=function(job,n){job=job||'';const nm=String(n||'').split('(')[0].trim();for(const [re,L] of TM)if(re.test(job))return by(L,nm);return T[0];};
 const KA=[[/建設/,[K[0]].concat(ST5.kai['建設'])],[/旅館/,[K[1]]],[/酒造/,[K[2]]],[/市議/,ST5.kai['市議']],[/銀行|頭取/,ST5.kai['銀行']]];
 kaiPic=function(job,n){job=job||'';if(n==null){try{const P=typeof spInit==='function'?spInit():G.sp;n=P&&P.kai&&P.kai.n;}catch(e){}}
  for(const [re,L] of KA)if(re.test(job))return by(L,n||job);return K[3];};
 const hn=()=>{try{return (typeof me==='function'&&me()&&me().n)||'';}catch(e){return '';}};
 const KI=[STF.ki].concat(ST5.ki),SH=[STF.sh].concat(ST5.sh);
 Object.defineProperty(STF,'ki',{get(){return by(KI,hn()+'記者');},configurable:true});
 Object.defineProperty(STF,'sh',{get(){return by(SH,hn()+'商店街');},configurable:true});
})();
