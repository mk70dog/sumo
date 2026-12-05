/* v412 実在の部屋で新しく始めると、2027 年初場所の稽古 第 1 週から(ダルマさん 12-05「2026 九州場所は終わっているのでその結果を反映させてゲームは2027 初場所からスタートにする」→ 案 →「実施」)
   ・九州場所の実際の成績はもとから入っている(全員の勝ち負け・休場・優勝・三賞・全段の日ごとの星・金星)。
   ・今までは「2026 年九州場所・場所後」から始まり、「番付発表へ進む」を押すと初場所へ進んだ。
   ・新しく始めたとき(実在の部屋・独立・二人相撲の親)、場所後の出来事(相談・頼みごとなど。始めるときにくじで作った架空のもの)を片づけ、
     nextCycle で番付発表(ゲームの決め方。推定)まで進めて、2027 年初場所の稽古 第 1 週から始める。
   ・2027 年初場所の正式な番付は 2026 年 12 月 21 日(月)発表、初場所は 2027 年 1 月 10 日(日)〜24 日(日)・国技館(日本相撲協会の年間日程。bestcalendar.jp で確認)。
   ・保存データはそのまま(新しく始めるときだけ)。 */
(function(){
let depth=0;
function toHatsu(){try{
 if(!G||!G.real||G.phase!=='post'||G.bnum!==6)return false;
 G.ev=[];if(Array.isArray(G.P))G.P.forEach(p=>{if(p&&Array.isArray(p.ev))p.ev=[];});
 if(!nextCycle())return false;
 if(Array.isArray(G.log))G.log=G.log.filter(t=>typeof t!=='string'||t.indexOf('「番付発表へ進む」を押すと')<0);
 addNews('2027 年初場所の稽古 第 1 週から始めます。初場所の番付は、九州場所の成績からゲームの決め方で作った推定の番付です(正式な番付は 2026 年 12 月 21 日に発表)。');
 return true;}catch(e){try{sysLog('初場所から始める',e);}catch(x){}return false;}}
window.hzToHatsu=toHatsu;
function wrap(name){const f0=window[name];if(typeof f0!=='function')return;window[name]=function(){depth++;let r;try{r=f0.apply(this,arguments);}finally{depth--;}if(depth===0)toHatsu();return r;};}
wrap('newGameReal');wrap('newGameDok');
})();
