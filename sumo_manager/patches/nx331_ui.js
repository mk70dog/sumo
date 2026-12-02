<script>/* v328 明日の取組は、今日の結果を見ていなくても見られる(ダルマさん「選択なしで可能にする」)。
   結果を伏せるがオンで今日の結果をまだ見ていないときも、明日の取組の欄はぼかさない。成績(○勝○敗)だけ「?勝?敗」にして、結果を見ると出す。 */
(function(){
const RE=/・\d+勝\d+敗(?:\d+休)?/g;
function mask(){document.querySelectorAll('[data-bs="nx"]').forEach(sec=>{const w=document.createTreeWalker(sec,NodeFilter.SHOW_TEXT);const ns=[];let n;
 while((n=w.nextNode())){if(n.parentNode&&n.parentNode.classList&&n.parentNode.classList.contains('fzr'))continue;RE.lastIndex=0;if(RE.test(n.nodeValue))ns.push(n);}
 ns.forEach(t=>{const sp=document.createElement('span');sp.innerHTML=t.nodeValue.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])).replace(RE,m=>'<span class="fzr">'+m+'</span>');t.parentNode.replaceChild(sp,t);});});}
function note(){const k=UI.bsec;document.querySelectorAll('.bsnote').forEach(e=>e.classList.toggle('hid',k==='res'||k==='nx'));}
const g0=window.bsGo;window.bsGo=function(k){const r=g0.apply(this,arguments);note();return r;};
const rn=render;render=function(){const r=rn.apply(this,arguments);try{if(UI.view==='basho'){mask();note();}}catch(e){console.error(e);}return r;};
document.head.insertAdjacentHTML('beforeend','<style>[data-bs="nx"].fzw,details.kacc.fzw{filter:none!important;pointer-events:auto!important;user-select:auto!important}'+
 '[data-bs="nx"].fzw .fzr{font-size:0}[data-bs="nx"].fzw .fzr:after{content:"・?勝?敗";font-size:12px}</style>');
try{render();}catch(e){}})();
</script>
