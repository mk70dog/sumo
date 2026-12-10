/* v507 使っていないときは画面の動き(CSS のくり返しの動き)を止める(ダルマさん「実施」)。
 調べ:何もしていない部屋の画面で 1 秒に約 60 回の描き直しの計算(新しい出来事の札 .hbevb の脈打つ動き evmp など)。止めると 0 回、手間は約 24 ms/秒 → 約 0.5 ms/秒。
 止めるとき:ほかのアプリに切りかえた・画面を閉じた(visibilitychange)/90 秒さわらない。触る・キーを押す・戻ってくると、すぐ動きを戻す。
 JS で動く取組の再生などは止めない(CSS の動きだけ)。 */
(function(){
window.zzMs=window.zzMs||90000;let last=Date.now();
const set=on=>{document.body&&document.body.classList.toggle('zz',on);};
const wake=()=>{last=Date.now();set(document.hidden);};
['touchstart','pointerdown','keydown','wheel','scroll'].forEach(e=>addEventListener(e,wake,{passive:true,capture:true}));
document.addEventListener('visibilitychange',()=>{if(document.hidden)set(true);else wake();});
setInterval(()=>{if(document.hidden||Date.now()-last>window.zzMs)set(true);},3000);
const st=document.createElement('style');st.textContent='body.zz *,body.zz *::before,body.zz *::after{animation-play-state:paused!important}';document.head.appendChild(st);
})();
