<script>/* v491 海外スカウトで会った子にも「見立ての記録」を残す(ダルマさん 12-09「親方が海外視察で見つけた子だが見立てがない?」)。
 これまでは見立て(素質・今の力)は付くのに、記録の表と「親方が会った回数」が空のままだった。 */
(function(){
const bias=mk=>+Math.max(-.3,Math.min(.8,(11-(mk||8))*.12)).toFixed(2);
function entry(p,T,b){const e=p.err==null?6:p.err;const lo=Math.max(1,p.eo-e*.6),hi=p.eo+e*.6,plo=Math.max(1,p.ep-e),phi=Math.min(20,p.ep+e);
 const oy=T.w==='oy';const who=oy?'親方':String(T.nm||'海外スカウト').replace(/^部屋付き親方の/,'');
 return {wn:T.wn==null?G.wn:T.wn,bn:T.b||G.bnum,wk:T.wk||0,who:who,mk:T.mk||8,b:b,first:0,lo:+lo.toFixed(1),hi:+hi.toFixed(1),plo:+plo.toFixed(1),phi:+phi.toFixed(1),
  g:gradeOf(p.ep),st:p.v>=2?styleName(p.r):null,per:p.v>=3?p.r.per:null,fs:1,note:'海外スカウトで'+((p.r&&p.r.home)||'海外')+'まで会いに行った'};}
/* 旅から戻ったとき(fsGo2 の報告づくり)に呼ぶ。見る人のくせ(甘め・辛め)も、国内で会いに行ったときと同じに入れる */
window.fsLog=function(p,T){try{const b=bias(T.mk);p.ep=Math.min(20,p.ep+b/(p.v||1));
 p.vlog=p.vlog||[];p.vlog.push(entry(p,T,b));if(T.w==='oy'){p.visOyN=(p.visOyN||0)+1;p.visOy=1;}}catch(e){console.error(e);}};
/* 前の版の保存データ:記録のない海外スカウトの子に、あとから 1 行足す(見立ての数字は変えない) */
function fix(){try{(G.pros||[]).forEach(p=>{if(!p||!/^海外スカウト/.test(p.src||'')||(p.vlog&&p.vlog.length)||!p.seenV||p.eo==null)return;
  const R=G.fsRep&&(G.fsRep.kids||[]).some(k=>k.cid===p.cid)?G.fsRep:null;
  const oy=R?R.nm==='親方':false;const T={w:oy?'oy':'co',nm:R?R.nm:'海外スカウト',mk:oy?((me().oy||{}).meki||10):8,b:R?R.b:G.bnum,wk:R?R.wk:0};
  p.vlog=[entry(p,T,0)];if(oy&&!p.visOyN){p.visOyN=1;p.visOy=1;}});}catch(e){console.error(e);}}
window.fsFixLog=fix;
const vl0=window.vLog;window.vLog=function(){fix();return vl0.apply(this,arguments);};
if(typeof scoutHTML==='function'){const sh0=scoutHTML;scoutHTML=function(){fix();return sh0.apply(this,arguments);};}
})();
</script>
