<script>/* v433 新弟子タブの札を錦絵札に(力士タブ v432 と同じ大きさ。ダルマさん「新弟子タブも A 錦絵札」→見本 samples/sc433/sc433_A4b.png→「実施」)。
   描いたあとに札に藍の帯(学校・学年・年齢・注目/付出の札・出身)を足し、顔の絵を全身の絵(scPic)にかえて並べかえるだけ。押すと開く働きはそのまま。iPad 横 4 列・縦 2 列・スマホ 1 列。 */
(function(){
const st=document.createElement('style');st.id='sc436';st.textContent=
 '#app .nl.ncg{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:10px!important}'+
 '#app .nr.nc.xs{display:grid!important;grid-template-columns:96px minmax(0,1fr)!important;column-gap:8px!important;grid-template-rows:auto 1fr;gap:0 10px!important;padding:0 0 10px!important;background:linear-gradient(180deg,#1b1712,#0f0d0a)!important;border:1px solid #c9a24a!important;box-shadow:inset 0 0 0 3px #0f0d0a,inset 0 0 0 4px #c9a24a55,0 6px 16px #000a!important;border-radius:6px!important;overflow:hidden;position:relative}'+
 '#app .nr.nc.xs.op{border-color:#f6d77a!important}'+
 '#app .nr.nc.xs:before{display:none!important}'+
 '.xs .xhd{grid-column:1/-1;background:linear-gradient(90deg,rgb(18,32,58),rgb(28,48,84));color:#f6d77a;font:700 12px var(--min,serif);letter-spacing:.04em;padding:6px 12px;display:flex;justify-content:space-between;align-items:center;gap:6px;border-bottom:1px solid #c9a24a;margin-bottom:10px;flex-wrap:nowrap;white-space:nowrap;overflow:hidden;min-height:18px}'+
 '.xs .xhd small{color:#c8d3ea;letter-spacing:0;font-weight:400;margin-left:auto}.xs .xhd .chip{font-size:10px;padding:0 5px;margin:0 0 0 3px;line-height:16px}.xs .xhd>span{overflow:hidden;text-overflow:ellipsis}'+
 '#app .xs img.pzf{grid-column:1;grid-row:2;width:84px!important;height:170px!important;object-fit:cover;object-position:center top;border:2px solid #c9a24a!important;border-radius:3px!important;margin-left:12px;box-shadow:0 3px 8px #0008;align-self:start}'+
 '.xs>.gr{display:none!important}'+
 '.xs .bd{grid-column:2;grid-row:2;min-width:0;padding-right:10px}'+
 '.xs .bd .meta{display:none}'+
 '.xs .t{flex-wrap:wrap;row-gap:4px;gap:4px;margin-bottom:4px}.xs .t .nwhk{width:22px;height:22px;font-size:13px;margin-right:2px}.xs .t .x{display:none}.xs .t .gk{margin-left:2px!important;padding:0 4px!important;min-width:0!important;flex:none}.xs .t{flex-wrap:nowrap!important;white-space:nowrap}.xs .t b{overflow:hidden;text-overflow:ellipsis;min-width:0}.xs .t b{font-family:var(--min,serif)!important;font-weight:900!important;font-size:16px!important;letter-spacing:0;color:#f3e7c9!important;text-shadow:0 2px 0 #000;white-space:nowrap}'+
 '#app .nr.nc.xs .row{grid-template-columns:6.1em minmax(14px,1fr) auto!important;font-size:10px!important;gap:4px!important;margin:5px 0!important}.xs .row>span{color:#b9ad93}'+
 '.xs .xft{font-size:11px;color:#9b8f77;margin-top:6px;border-top:1px dashed #c9a24a44;padding-top:4px}'+
 '.nl.ncg>.nopen{grid-column:1/-1}#app .nr.nc.xs{min-height:236px}.xs .bd .row:first-of-type{margin-top:8px!important}'+
 '@media(max-width:900px){#app .nl.ncg{grid-template-columns:repeat(2,minmax(0,1fr))!important}}@media(max-width:500px){#app .nl.ncg{grid-template-columns:1fr!important}#app .nr.nc.xs{grid-template-columns:92px minmax(0,1fr)!important}#app .xs img.pzf{width:80px!important;height:164px!important}.xs .t b{font-size:20px!important}#app .nr.nc.xs .row{font-size:11px!important}}';document.head.appendChild(st);
function xs(){if(!G||UI.view!=='scout')return;
 document.querySelectorAll('#app .nl.ncg>.nr.nc:not(.xs)').forEach(c=>{try{
  const nm=c.querySelector('.t b');const p=nm&&(G.pros||[]).find(x=>x.n===nm.textContent);
  const meta=c.querySelector('.meta');const mt=meta?meta.cloneNode(true):null;let chips='';if(mt){mt.querySelectorAll('.chip').forEach(x=>{chips+=x.outerHTML;x.remove();});}
  const txt=mt?mt.textContent.trim():'';const m=txt.split('・');const pref=m.shift()||'';
  c.insertAdjacentHTML('afterbegin','<div class="xhd"><span>'+esc(m.join('・'))+chips+'</span><small>'+esc(pref)+'</small></div>');
  const im=c.querySelector('img.pzf');const b=p&&typeof scPic==='function'?scPic(p):null;if(im&&b)im.src=b;
  c.classList.add('xs');}catch(e){console.error(e)}});
}
window.scXS=xs;
const R0=render;render=function(){const x=R0.apply(this,arguments);try{xs();}catch(e){}return x;};
setInterval(()=>{try{xs();}catch(e){}},700);
})();
</script>
