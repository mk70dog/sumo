/* v411 独立して始めたとき、ついて来なかった弟子の相談・悩みごとが残らないように(ダルマさん 12-05「独立して元の部屋でついてきていない力士の相談がきている」)
   原因:newGameDok は、まず元の部屋(P)として 2026 年九州場所の場所後を始め(このとき相談・悩みごと G.ev ができる)、そのあと内弟子以外を新しく足した元の部屋へ移していた。
   直し:独立のあと、G.ev と G.late から「元の部屋へ移った力士」(rid・aid・cid が指す力士の h が元の部屋)の出来事を消す。保存データを開いたときも同じように直す。 */
(function(){
function dkClean(g){try{g=g||G;if(!g||!g.dok||!g.dok.from||!g.R||!g.heya)return 0;
 const iP=g.heya.findIndex((h,i)=>i>0&&h&&h.n===g.dok.from);if(iP<0)return 0;
 const bad=e=>e&&['rid','aid','cid'].some(k=>{const r=e[k]!=null&&g.R[e[k]];return r&&r.h===iP;});
 let n=0;const lists=[g];if(g.P)g.P.forEach(p=>{if(p)lists.push(p);});
 lists.forEach(o=>{if(Array.isArray(o.ev)){const b=o.ev.length;o.ev=o.ev.filter(e=>!bad(e));n+=b-o.ev.length;}
  if(Array.isArray(o.late)){const b=o.late.length;o.late=o.late.filter(e=>!bad(e));n+=b-o.late.length;}});
 return n;}catch(e){try{sysLog('独立の相談の片づけ',e);}catch(x){}return 0;}}
window.dkClean=dkClean;
if(typeof newGameDok==='function'){const n0=newGameDok;newGameDok=function(){const r=n0.apply(this,arguments);dkClean(G);return r;};}
if(typeof migrate==='function'){const m0=migrate;migrate=function(){const g=m0.apply(this,arguments);dkClean(g);return g;};}
/* いま開いている保存データも直す */
try{if(G&&dkClean(G)>0){save();render();}}catch(e){}
})();
