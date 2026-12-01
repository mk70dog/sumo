<script>/* v280 窓(タブの窓・小さなポップアップ・下から出る板)を開いている間は、後ろの部屋のページが動かないようにする
 (ダルマさん「スクロールが開いたタブではなく部屋のページがスクロールしてしまうことがある」→「実施」)。
 iPad の Safari は body{overflow:hidden} が効かないので、指の動き(touchmove)を見て、窓の中で動かせる場所がないときは止める。
 窓の中を端までスクロールしても後ろへ伝わらないように overscroll-behavior:contain も付ける。見た目は変えない。 */
(function(){
function vis(id){const e=document.getElementById(id);if(!e)return false;const c=getComputedStyle(e);return c.display!=='none'&&c.visibility!=='hidden';}
function ovOpen(){const b=document.body;if(!b)return false;if(b.classList.contains('pv-open'))return true;const m=document.getElementById('mdl');if(m&&m.classList.contains('on'))return true;
 return vis('dpx')||vis('fsov')||vis('hcover')||vis('scover');}
window.ovOpen=ovOpen;
function canScroll(el,dx,dy){const c=getComputedStyle(el);
 if(Math.abs(dy)>=Math.abs(dx)){if(!/(auto|scroll)/.test(c.overflowY)||el.scrollHeight<=el.clientHeight+1)return false;return dy>0?el.scrollTop>0:el.scrollTop+el.clientHeight<el.scrollHeight-1;}
 if(!/(auto|scroll)/.test(c.overflowX)||el.scrollWidth<=el.clientWidth+1)return false;return dx>0?el.scrollLeft>0:el.scrollLeft+el.clientWidth<el.scrollWidth-1;}
let lx=0,ly=0;
document.addEventListener('touchstart',e=>{if(e.touches.length===1){lx=e.touches[0].clientX;ly=e.touches[0].clientY;}},{passive:true});
document.addEventListener('touchmove',e=>{if(e.touches.length!==1||!ovOpen())return;const t=e.touches[0];const dx=t.clientX-lx,dy=t.clientY-ly;lx=t.clientX;ly=t.clientY;if(!dx&&!dy)return;
 let el=e.target;if(el&&el.nodeType!==1)el=el.parentElement;
 if(el&&el.closest&&el.closest('input,select,textarea,canvas,[data-drag]'))return;
 for(;el&&el!==document.body&&el!==document.documentElement;el=el.parentElement){if(canScroll(el,dx,dy))return;}
 if(e.cancelable)e.preventDefault();},{passive:false});
/* 小さなポップアップのときも、パソコンのホイールで後ろが動かないように */
function sync(){document.body.classList.toggle('ov-lock',ovOpen()&&!document.body.classList.contains('pv-open'));}
const mo=new MutationObserver(sync);
function watch(){const m=document.getElementById('mdl');if(m)mo.observe(m,{attributes:true,attributeFilter:['class','style']});mo.observe(document.body,{childList:true,attributes:true,attributeFilter:['class']});sync();}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',watch);else watch();
document.head.insertAdjacentHTML('beforeend','<style>#pv,#pv .pvb,#mdl,#dpx,#fsov,#hsheet,#ssheet,#hsheet *,#ssheet *{overscroll-behavior:contain}#mdl,#pv .pvb{-webkit-overflow-scrolling:touch}body.ov-lock{overflow:hidden}</style>');
})();
</script>
