<script>/* v497 注目の選手の札に「おすすめ作戦」のスイッチ(見本 osrec の B。ダルマさん 12-09「赤枠内ボタン おすすめ作戦ボタン追加 一度選択するとオフするまでその力士はおすすめ作戦」→「B」)
 r.recT=1 の力士は、オフにするまで毎日、取組が決まったところで親方のおすすめ(adSim の best。v437 の「明日の一番」と同じ)を作戦にする。場所をまたいでも続く。
 その日にもう入れた印は B.recD[id]=日。そのあと自分で作戦を変えたら、その日は自分の作戦のまま。 */
(function(){
const st=document.createElement('style');st.textContent=
'.osbh{position:relative;padding-right:118px}.ossw{position:absolute;right:0;top:0;display:flex;align-items:center;gap:6px;font-size:12px;color:#c9b98f;cursor:pointer;user-select:none;background:none;border:0;font-family:inherit;padding:2px 0}'+
'.ossw i{width:38px;height:20px;border-radius:10px;background:#3a3226;border:1px solid #6b5a3c;position:relative;display:inline-block;flex:none}'+
'.ossw i:after{content:"";position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#8a7d66;transition:.2s}'+
'.ossw.on{color:#f6d77a}.ossw.on i{background:#7a5a12;border-color:#e0b44a}.ossw.on i:after{left:20px;background:#f6d77a}'+
'.osrn{margin-top:6px;font-size:12.5px;color:#e8d9b0}.osrn b{color:#f6d77a}.osrn small{color:#a99d84;margin-left:4px}';
document.head.appendChild(st);
const own=id=>{const r=G.R[id];return r&&r.h===ME()&&!r.ret?r:null;};
function pairOf(id){const B=G.B;if(!B||!B.cur)return null;const p=B.cur.find(x=>x[0]===id||x[1]===id);return p?G.R[p[0]===id?p[1]:p[0]]:null;}
/* 取組が決まっている日に、おすすめを入れる */
function recApply(){try{const B=G.B;if(G.phase!=='basho'||!B||!B.cur||(B.day||0)>=15||typeof adSim!=='function')return;B.recD=B.recD||{};B.tac=B.tac||{};let n=0;
 B.cur.forEach(p=>[p[0],p[1]].forEach(id=>{const a=own(id);if(!a||!a.recT||B.recD[id]===B.day+1)return;const o=G.R[p[0]===id?p[1]:p[0]];if(!o)return;
  const R=adSim(a,o);const k=R.best||'任';B.tac[id]=Object.assign({},B.tac[id]||a.tac||{},{ta:TT[k][0],kumi:TT[k][1]});B.recD[id]=B.day+1;n++;}));return n;}catch(e){console.error(e);}}
window.recApply=recApply;
window.osRecTog=function(id){const r=own(id);if(!r)return;r.recT=r.recT?0:1;if(r.recT){const B=G.B;if(B&&B.recD)delete B.recD[id];recApply();addNews(r.n+'は、オフにするまで親方のおすすめの作戦で取ります。');}save();render();};
window.osRecSw=function(id){const r=own(id);if(!r)return '';return '<button class="ossw'+(r.recT?' on':'')+'" onclick="event.stopPropagation();osRecTog('+id+')" aria-pressed="'+(r.recT?'true':'false')+'">おすすめ作戦<i></i></button>';};
window.osRecNote=function(id){const r=own(id);if(!r||!r.recT)return '';const B=G.B;const o=pairOf(id);
 if(!B||!o||(B.day||0)>=15)return '<div class="osrn"><b>おすすめ作戦</b>で取ります<small>取組が決まったら、その日のおすすめに</small></div>';
 try{const R=adSim(r,o);const c=adCur(r)||'任';const mine=c!==R.best;return '<div class="osrn">明日の作戦:<b>'+esc(TN[c])+'</b><small>'+(mine?'自分で決めた作戦':'おすすめ')+'・勝ち目 およそ '+R[c]+'%</small></div>';}catch(e){return '';}};
const ad0=advanceDay;advanceDay=function(){const x=ad0.apply(this,arguments);recApply();return x;};
const nc0=nextCycle;nextCycle=function(){const x=nc0.apply(this,arguments);recApply();return x;};
const R0=render;render=function(){try{recApply();}catch(e){}return R0.apply(this,arguments);};
})();
</script>
