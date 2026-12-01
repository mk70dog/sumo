<script>/* v317 施設の手ごたえ。数字は推定 */
function facVal(k,lv){return k==='keiko'?'稽古の伸び +'+(4*(lv-1))+'%':k==='iryo'?'けがの手当て +'+(3*lv)+' 点':k==='shoku'?'栄養 +'+(1.5*lv)+' 点':'弟子 '+(4+3*lv+(G.capB||0))+' 人まで';}
function facNum(k){const lv=G.fac[k];return '<div class="facn">いま:'+facVal(k,lv)+(lv<5?' → 広げると:<b>'+facVal(k,lv+1)+'</b>':'')+(k==='iryo'?'<span class="mute">(かかりつけ医と契約すると +8 点)</span>':'')+'</div>';}
const FACVOICE={keiko:['稽古場が広くなって、申し合いの順番待ちが減りました。','土俵が二面になって、若い衆も思い切り稽古できます。','鉄砲柱が増えて、朝から音が絶えません。'],
 iryo:['治療の道具がそろって、小さなけがのうちに手当てできます。','痛いところを、すぐ見てもらえるようになりました。','冷やしたり温めたり、手当てがすぐできて助かります。'],
 shoku:['ちゃんこ場が広くなって、みんなでゆっくり食べられます。','食材の保存が楽になって、栄養のある品が増えました。','稽古のあとの食事が楽しみになりました。'],
 shuku:['大部屋が広くなって、寝る場所に余裕ができました。','新しい子を迎える部屋ができました。','荷物を置く場所ができて、部屋が片づきました。']};
(function(){const u0=upFac;upFac=function(k){const lv0=G.fac[k];u0(k);if(G.fac[k]>lv0){const L=FACVOICE[k]||[''];const who=(own()[0]||{}).n||'弟子';
 openM('<h2>'+FAC[k].n+'を広げました</h2><div class="kaku">段階 '+lv0+' → <b>'+G.fac[k]+'</b><br>'+facVal(k,lv0)+' → <b>'+facVal(k,G.fac[k])+'</b><div class="facv">'+esc(who)+'「'+L[Math.floor(Math.random()*L.length)]+'」</div></div><button class="btn main" onclick="closeM()">閉じる</button>');}};
 const nc0=nextCycle;nextCycle=function(){const r=nc0.apply(this,arguments);try{if(r!==false&&G.fac&&G.fac.keiko>1)addNews('稽古場(段階 '+G.fac.keiko+')のおかげで、この場所に向けた稽古の伸びが +'+(4*(G.fac.keiko-1))+'% 多くなります。');}catch(e){}return r;};})();
</script><style>.facn{font-size:12px;color:#c9a24a;margin-top:2px}.facv{margin-top:8px;padding:6px 8px;border-left:3px solid #c9a24a;background:rgba(201,162,74,.08)}</style>
