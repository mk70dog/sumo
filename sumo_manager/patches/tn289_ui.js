<script>/* v286 取り直しのとき、1 番目の一番(同体)を見せてから取り直しの一番を見せる(ダルマさん「取り直し1回目の取り組みは?」)。
   1 番目は本場所の計算のときに作って b.tn に残す(際どい一番になるまで最大 12 回ためす)。再生:1 番目 →「物言い!」「協議中…」「取り直し」→ 取り直しの一番。 */
(function(){
const dr1=dhRun;dhRun=function(id,b){
 if(b&&b.mono==='t'&&b.tn&&!b._tn2){
  const b1=Object.assign({},b,{w:b.tn.w,l:b.tn.l,k:b.tn.k,ev:b.tn.ev,nar:(b.tn.nar||[]).concat(['物言いがついた。協議の結果、同体と見て取り直し。']),mono:'t',ksn:0,zab:0,tn:null,_tn1:1});
  const r=dr1.call(this,id,b1);const T=(UI._tnT=(UI._tnT||0)+1);const w=document.getElementById(id+'w');let n=0;
  const iv=setInterval(()=>{n++;if(UI._tnT!==T||n>320){clearInterval(iv);return;}const svg=w&&w.querySelector('svg');
   if(svg&&svg.querySelector('.sh1')){clearInterval(iv);setTimeout(()=>{if(UI._tnT!==T||!document.getElementById(id+'w'))return;const b2=Object.assign({},b,{mono:null,_tn2:1,nar:['取り直しの一番。'].concat((b.nar||[]).filter(x=>!/^物言いがついた/.test(x)))});dr1.call(window,id,b2);},4700);}},150);
  return r;}
 return dr1.apply(this,arguments);};window.dhRun=dhRun;
})();
</script>
