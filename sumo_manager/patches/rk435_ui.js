<script>/* v432 力士タブの札を「錦絵札」に(ダルマさん「力士タブ 表示 かっこよくする」→見本 samples/rk432/rk432f_*→「A」)。
   描いたあとに今の札を読んで並べ替えるだけ(数字・決まり・押したときの働きは変えない)。
   上に藍の帯(番付・部屋)、左に全身の絵(金の枠。なければ顔)、右に四股名・体格・ひとこと・能力の棒、下に前場所。 */
(function(){
const st=document.createElement('style');st.id='rk435';st.textContent=
 '#app .rgw .cards{display:grid!important;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}'+
 '#app .rgw .card.xa{display:flex;flex-direction:column;padding:0;background:linear-gradient(180deg,#1b1712,#0f0d0a);border:1px solid #c9a24a;box-shadow:inset 0 0 0 3px #0f0d0a,inset 0 0 0 4px #c9a24a55,0 6px 16px #000a;border-radius:6px;overflow:hidden;cursor:pointer;min-width:0}'+
 '#app .rgw .card.xa:hover{border-color:#f6d77a}'+
 '.xa .xhd{background:linear-gradient(90deg,rgb(18,32,58),rgb(28,48,84));color:#f6d77a;font:700 13px var(--min,serif);letter-spacing:.12em;padding:6px 12px;display:flex;justify-content:space-between;gap:8px;border-bottom:1px solid #c9a24a}'+
 '.xa .xhd small{color:#c8d3ea;letter-spacing:0;font-weight:400;white-space:nowrap}'+
 '.xa .xbd{display:flex;gap:10px;padding:10px 12px 8px}'+
 '.xa .xpic{flex:0 0 84px;height:170px;border:2px solid #c9a24a;border-radius:3px;background:#2a241c center top/cover no-repeat;box-shadow:0 3px 8px #0008}'+
 '.xa .xpic.fc{background-size:cover;background-position:center 20%}'+
 '.xa .xrt{flex:1;min-width:0}'+
 '.xa .xnm{font-family:Dela,sans-serif;font-size:26px;color:#f3e7c9;line-height:1.1;text-shadow:0 2px 0 #000;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'+
 '.xa .xpf{font-size:11.5px;color:#b9ad93;margin:3px 0 4px;line-height:1.45}'+
 '.xa .xcm{font-size:11.5px;color:#e6c46a;margin-bottom:6px;line-height:1.4}.xa .xcm *{background:none!important;padding:0!important;border:0!important}'+
 '.xa .sts{display:grid!important;grid-template-columns:30px minmax(30px,1fr) auto;gap:3px 6px;align-items:center;font-size:11px;color:#b9ad93;margin-top:0!important}'+
 '.xa .sts>span:nth-child(3n){white-space:nowrap;font-size:10.5px;text-align:right}'+
 '.xa .sts .bar,.xa .sts .gg{height:5px!important;background:#2c271f!important;border-radius:3px;min-width:0}'+
 '.xa .xft{margin-top:auto;border-top:1px dashed #c9a24a44;margin-left:12px;margin-right:12px;padding:5px 0 8px;font-size:11.5px;color:#9b8f77;display:flex;justify-content:space-between;gap:8px}'+
 '.xa .xft b{color:#e9dcc0;font-weight:700}'+
 '@media(max-width:500px){#app .rgw .cards{grid-template-columns:1fr}}';
document.head.appendChild(st);
function xa(){if(!G||UI.view!=='rikishi')return;
 document.querySelectorAll('#app .rgw .card[onclick^="showR("]:not(.xa)').forEach(c=>{try{
  const id=+(c.getAttribute('onclick').match(/\d+/)||[])[0];const r=G.R[id];const inf=c.querySelector('.info');if(!r||!inf)return;
  let rk='',cm='',last='',sts=null;const pf=[];
  [...inf.children].forEach(d=>{if(d.classList.contains('rk'))rk=d.textContent;else if(d.classList.contains('sts')){sts=d;}else if(d.classList.contains('mute')&&/前場所/.test(d.textContent))last=d.textContent.replace('前場所','').trim();else if(d.querySelector('.kcm'))cm=d.innerHTML;else{const t=d.textContent.trim();if(t)pf.push(d.innerHTML);}});
  const fb=(typeof piOfR==='function'&&piOfR(r))||'';const f=c.querySelector('.rkf');const face=f&&f.style.backgroundImage||'';
  const big=fb?'url("'+fb+'")':face;const hn=G.heya[r.h]?G.heya[r.h].n+'部屋':'';
  c.innerHTML='<div class="xhd"><span>'+rk+'</span><small>'+esc(hn)+'</small></div><div class="xbd"><div class="xpic'+(fb?'':' fc')+'" style=\'background-image:'+big+'\'></div><div class="xrt"><div class="xnm">'+esc(r.n)+'</div><div class="xpf">'+pf.join('・')+'</div>'+(cm?'<div class="xcm">'+cm+'</div>':'')+(sts?sts.outerHTML:'')+'</div></div>'+(last?'<div class="xft"><span>前場所</span><b>'+last+'</b></div>':'');
  c.classList.add('xa');}catch(e){}});}
window.rkXA=xa;
const R0=render;render=function(){const x=R0.apply(this,arguments);try{xa();}catch(e){}return x;};
setInterval(()=>{try{xa();}catch(e){}},700);
})();
</script>
