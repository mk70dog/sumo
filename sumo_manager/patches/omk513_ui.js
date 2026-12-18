<script>/* v510 おまかせ二人相撲・第 2 歩:おまかせの部分(ダルマさん 12-18「実施」。決めたこと:週の出来事は大事なものだけ聞く・場所ごとに進める)
 ・大事な出来事(引退・移籍・辞めたい・けが・不祥事・独立・帰化・横綱・定年)と、新弟子の動き(入門の希望・有望な若者の噂・逸材の取り合い・入門先の話し合い・タニマチからの入門の頼み・師匠の息子の入門)だけ窓で聞く。
   ほか(取材・宴席・後援会・相談・面談・壁・化粧まわし など)は、親方が 1 つ目の答え(今場所の目標は「ふつう」)を選び、部屋日誌に残す。親は子の分もまとめて決める(子の画面に出る前に)。
 ・スカウト比べに「▶▶ 次の場所まで進める」(前からある abGo。大事な出来事・新弟子の動き・見せ場で止まる)と「この場所におまかせで決めた出来事」の数。 */
(function(){
const IMP=new Set(['retire','iseki','yame','ope','kegaD','scand','dokuritsu','kika','tsuna','stXfer','shokei','nisei','star','muri','mmTalk','tmKone','shison']);
window.omkIMP=IMP;
function runOne(){let n=0;const L=(G.ev||[]).slice();L.forEach(e=>{if(!e||IMP.has(e.k)||!EVT[e.k])return;let i=0;
  try{if(e.k==='mok'){const c=EVT.mok.c;const o=typeof c==='function'?c(e):c;if(o&&o.length>1)i=1;}}catch(x){}
  try{const m=resolveEv(e.id,i);n++;if(m!==undefined)addNews('(おまかせ)親方が「'+EVT[e.k].t+'」を決めました。');}catch(x){G.ev=(G.ev||[]).filter(y=>y!==e);}});
 if(n){G.omkN=G.omkN||{};G.omkN[G.bnum]=(G.omkN[G.bnum]||0)+n;}return n;}
function omkAuto(){try{if(!G||typeof omkOn!=='function'||!omkOn())return 0;if(G.mp&&G.mp.role==='host'&&!UI.mpGuest&&G.P&&G.P.length>1){let n=0;forP(()=>{n+=runOne();});return n;}return runOne();}catch(e){console.error(e);return 0;}}
window.omkAuto=omkAuto;
['doWeek','advanceDay','nextCycle'].forEach(nm=>{const f=window[nm];if(typeof f!=='function')return;const w=function(){const x=f.apply(this,arguments);omkAuto();return x;};window[nm]=w;});
const R0=render;render=function(){omkAuto();return R0.apply(this,arguments);};
/* スカウト比べに進めるボタンと、おまかせで決めた数 */
const B0=window.omkBand;window.omkBand=function(){let h=B0();if(!h)return h;const n=(G.omkN||{})[G.bnum]||0;
 const go=(G.phase==='train'||G.phase==='post')?'<div class="omkgo"><button class="btn main" onclick="abGo()">▶▶ 次の場所まで進める</button><span class="mute">大事な出来事・新弟子の動き・見せ場で止まります。ほかの出来事は親方が決めます'+(n?'(この場所 '+n+' 件・部屋日誌に記録)':'')+'。</span></div>':'';
 return h.replace(/<\/div>$/,go+'</div>');};
const st=document.createElement('style');st.textContent='.skb .omkgo{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:8px}.skb .omkgo .mute{font-size:12px;color:#a99d84}';document.head.appendChild(st);
})();
</script>
