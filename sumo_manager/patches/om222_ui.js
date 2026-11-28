/* v219 遊びの手応え(画面):今場所の目標とライバルの札、見せ場の札、早送りのボタン、1 年の章のまど。 */
(function(){
const LV={e:['やさしい','g'],n:['ふつう','y'],h:['むずかしい','r']};
function goalTxt(){const h=me();const M=h.mok;if(!M||M.b!==G.bnum)return '';const g=M.pick!=null?M.opts[M.pick]:null;
 return g?'<span class="omg '+LV[g.lv][1]+'">'+LV[g.lv][0]+'</span>'+esc(g.t)+(M.done===1?' <b class="kin">達成</b>':M.done===-1?' <span class="mute">届かず</span>':''):'<span class="mute">まだ決めていません(親方の悩みごとで選びます)</span>';}
function rvTxt(full){const h=me();if(h.rvh==null||!G.heya[h.rvh])return '';const T=h.rvT||[0,0,0];const L=h.rvL;
 return '<b>'+esc(G.heya[h.rvh].n)+'部屋</b> <span class="mute">'+T[0]+'勝'+T[1]+'敗'+(T[2]?T[2]+'分':'')+'</span>'+(full&&L?'<span class="mute" style="font-size:12px">(前の場所:勝ち越し '+L.a+'% 対 '+L.o+'%で'+['勝ち','負け','引き分け'][L.t]+(L.d&&(L.d[0]+L.d[1])?'・直接の取組 '+L.d[0]+'勝'+L.d[1]+'敗':'')+')</span>':'');}
function omPanel(){const h=me();const g=goalTxt(),rv=rvTxt(1);if(!g&&!rv)return '';
 const H=(h.mokH||[]).slice(-6);
 return '<div class="pn omp"><h2>今場所の目標とライバル</h2>'+(g?'<div class="omr"><span class="oml">目標</span>'+g+'</div>':'')+(rv?'<div class="omr"><span class="oml">ライバル</span>'+rv+'</div>':'')+
  (H.length?'<div class="omr"><span class="oml">これまで</span>'+H.map(x=>'<span class="omh '+(x.ok?'ok':'ng')+'" title="'+esc(bname(x.b)+' '+x.t)+'">'+(x.ok?'○':'●')+'</span>').join('')+'<span class="mute" style="font-size:12px;margin-left:6px">'+H.filter(x=>x.ok).length+'/'+H.length+'(最近 6 場所)</span></div>':'')+'</div>';}
window.omPanel=omPanel;
const ht0=hbTodo;hbTodo=function(row){let h=ht0.apply(this,arguments);try{const g=goalTxt(),rv=rvTxt(0);if(g||rv){const add='<div class="hbom">'+(g?'<span class="oml">目標</span>'+g:'')+(rv?' <span class="oml" style="margin-left:8px">ライバル</span>'+rv:'')+'</div>';h=h.replace(/<\/div>$/,add+'</div>');}}catch(e){console.error(e);}return h;};
const hh0=homeHTML;homeHTML=function(){let h=hh0.apply(this,arguments);try{const p=omPanel();if(p){const i=h.indexOf('<div class="pn">');h=i>=0?h.slice(0,i)+p+h.slice(i):p+h;}}catch(e){console.error(e);}return h;};
/* 本場所の画面:上の欄に目標とライバル、次の取組に見せ場の札 */
const bh0=bashoHTML;bashoHTML=function(){let h=bh0.apply(this,arguments);try{if(G.phase==='basho'||UI.fzEnd){const g=goalTxt(),rv=rvTxt(0);const add=(g?'<div class="omr"><span class="oml">目標</span>'+g+'</div>':'')+(rv?'<div class="omr"><span class="oml">ライバル</span>'+rv+'</div>':'');
  if(add){const i=h.indexOf('<div class="btns">');if(i>=0)h=h.slice(0,i)+'<div class="omb">'+add+'</div>'+h.slice(i);}}}catch(e){console.error(e);}return h;};
window.omTag=function(a,o){try{const c=G.B&&G.B.rec[a.id];if(!c)return '';const t=omMB(a,o,c);return t?'<span class="mbt">見せ場:'+esc(t)+'</span>':'';}catch(e){return '';}};
/* 早送り */
window.omSkipW=function(){let k=0;while(G.phase==='train'&&k++<8){const n=G.ev.length;doWeek();if(G.phase!=='train'||G.ev.length>n)break;}save();if(G.phase==='basho'){UI.bouts=[];go('basho');return;}render();window.scrollTo(0,0);};
window.omSkipD=function(){if(!G.B)return;let k=0;while(G.phase==='basho'&&G.B&&G.B.day<14&&k++<15){UI.bouts=advanceDay();if(UI.bouts.some(b=>b.mb&&G.R[b.w]&&G.R[b.l]&&(G.R[b.w].h===ME()||G.R[b.l].h===ME())))break;}save();render();};
/* 1 年の章 */
function yrModal(){const h=me();const Y=h&&h.yrQ;if(!Y||document.querySelector('#mdl.on')||(UI.memQ&&UI.memQ.length)||(UI.oyQ&&UI.oyQ.length))return;delete h.yrQ;
 openM('<div class="memx"><div class="memk">一年の章</div><h2>'+Y.yr+'年の'+esc(me().n)+'部屋</h2>'+
  '<div class="yrg"><div><b>'+Y.ok+'/'+Y.n+'</b><span>目標を果たした</span></div><div><b>'+(Y.kk[1]?Math.round(Y.kk[0]/Y.kk[1]*100):0)+'%</b><span>勝ち越し('+Y.kk[0]+'/'+Y.kk[1]+')</span></div><div><b>'+Y.nj+'</b><span>新弟子</span></div><div><b>'+Y.sek+'</b><span>関取</span></div></div>'+
  (Y.rv?'<p>ライバルの'+esc(Y.rv.n)+'部屋とは、この 1 年 <b>'+Y.rv.t[0]+'勝'+Y.rv.t[1]+'敗'+(Y.rv.t[2]?Y.rv.t[2]+'分':'')+'</b>。'+(Y.rv.t[0]>Y.rv.t[1]?'勝ち越しました。':Y.rv.t[0]<Y.rv.t[1]?'来年こそ。':'五分でした。')+'</p>':'')+
  (Y.mem.length?'<h3>この 1 年の名場面</h3><ol class="memo">'+Y.mem.map((m,i)=>'<li><span class="memn">'+(i+1)+'</span>'+esc(m)+'</li>').join('')+'</ol>':'<p class="mute">名場面はこれから。</p>')+
  '<button class="btn main" onclick="closeM()">OK</button></div>');save();}
const rn0=render;render=function(){const x=rn0.apply(this,arguments);try{
  /* 早送りのボタンを「初日まで進める」「千秋楽まで進める」の隣に */
  document.querySelectorAll('button[onclick="doToBasho()"]').forEach(b=>{if(b.nextElementSibling&&b.nextElementSibling.classList.contains('omsk'))return;b.insertAdjacentHTML('afterend','<button class="btn omsk" onclick="omSkipW()">次の出来事まで</button>');});
  document.querySelectorAll('button[onclick="stepAll()"]').forEach(b=>{if(b.nextElementSibling&&b.nextElementSibling.classList.contains('omsk'))return;if(G.B&&G.B.day<14)b.insertAdjacentHTML('beforebegin','<button class="btn omsk" onclick="omSkipD()">見せ場の日まで</button>');});
  if(!UI.title&&G&&me()&&me().yrQ)setTimeout(yrModal,120);}catch(e){console.error(e);}return x;};
document.head.insertAdjacentHTML('beforeend','<style>.omp .omr,.omb .omr{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;margin:4px 0;font-size:15px}.omb{margin:6px 0 2px}.hbom{font-size:13px;margin-top:4px;display:flex;flex-wrap:wrap;align-items:center;gap:2px 6px}.oml{display:inline-block;min-width:4.5em;font-size:12px;color:var(--mute);letter-spacing:.1em}'+
 '.omg{font-size:11px;padding:1px 6px;border-radius:3px;color:#fff}.omg.g{background:#4f8a5b}.omg.y{background:#b08a2e}.omg.r{background:#b4452f}.omh{font-size:14px;margin-right:2px}.omh.ok{color:var(--kin)}.omh.ng{color:var(--mute)}'+
 '.mbt{display:inline-block;font-size:11px;padding:1px 7px;border-radius:10px;border:1px solid var(--kin);color:var(--kin);margin:2px 4px}'+
 '.yrg{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:10px 0}.yrg div{border:1px solid rgba(201,162,74,.5);border-radius:6px;padding:6px 2px}.yrg b{display:block;font-size:22px;color:var(--kin)}.yrg span{font-size:11px;color:var(--mute)}</style>');
})();
