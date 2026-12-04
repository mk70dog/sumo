/* 力士の札「能力・状態」タブを見やすく(ダルマさん「能力 状態が分かりにくく見づらい」12-04)
   上に「ひと目でわかる札」(調子・疲労・気力・けが・信頼・総合・素質)。下を 4 つに分ける:いま/能力/育て方/くらし。
   MODE='tab'=小さいタブ、MODE='acc'=たためる見出し(いまだけ開く)。型づくりの欄の崩れも直す。 */
(function(){const MODE='__MODE__';UI.rsT=UI.rsT||'now';UI.rsA=UI.rsA||{now:1};
document.head.insertAdjacentHTML('beforeend','<style id="rscss">'+
'.rsum{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px;margin:4px 0 12px}.rsum>div{background:#16110c;border:1px solid #4a3c26;border-radius:10px;padding:8px 6px;text-align:center}'+
'.rsum small{display:block;font-size:12px;color:#a8987a;letter-spacing:.1em}.rsum b{display:block;font:700 20px/1.3 sans-serif;color:#f3e7c9;margin-top:2px}.rsum i{display:block;height:5px;border-radius:3px;background:#2a2116;margin-top:5px;overflow:hidden}.rsum i>u{display:block;height:100%;background:#c9a24a}'+
'.rsum .g b{color:#8fd49a}.rsum .g i>u{background:#5aa36a}.rsum .r b{color:#e06050}.rsum .r i>u{background:#c0392b}.rsum .y b{color:#f3c64a}'+
'.rsbar{display:flex;gap:6px;margin:0 0 10px;border-bottom:2px solid #4a3c26}.rsbar button{flex:1;background:none;border:none;border-bottom:3px solid transparent;margin-bottom:-2px;padding:10px 4px;color:#b8a888;font:700 16px sans-serif;cursor:pointer}.rsbar button small{display:block;font-weight:400;font-size:11px;color:#8a7a5a;margin-top:2px}.rsbar button.on{color:#f3c64a;border-bottom-color:#f3c64a}'+
'.rsg{display:none}.rsg.on{display:block}.rsacc{border:1px solid #4a3c26;border-radius:10px;margin:8px 0;background:#120e0a}.rsacc>summary{list-style:none;cursor:pointer;padding:12px 14px;display:flex;align-items:baseline;gap:10px}.rsacc>summary::-webkit-details-marker{display:none}.rsacc>summary b{font-size:17px;color:#f3e7c9}.rsacc>summary small{color:#8a7a5a;font-size:12px}.rsacc>summary::after{content:"▼ ひらく";margin-left:auto;font-size:12px;color:#8a7a5a}.rsacc[open]>summary::after{content:"▲ たたむ"}.rsacc>.rsg{display:block;padding:0 14px 12px}'+
'.rtbx .tkp{display:block!important}.rtbx .tkp>*{max-width:none!important;width:auto!important}'+
'@media (max-width:760px){.rsum{grid-template-columns:repeat(4,minmax(0,1fr))}.rsbar button{font-size:14px}}</style>');
const GR=[['now','いま','調子・状態・信頼・隠れた資質'],['nou','能力','見立て・育つ環境・推移'],['sod','育て方','設計・型づくり・方針・目標'],['kur','くらし','暮らし・体とお金・引退']];
function grpOf(e){const t=(e.innerText||'').trim();const c=e.className||'';
 if(/^親方への信頼/.test(t)||c==='otg'||/^信頼の推移/.test(t))return 'now';
 if(/^育つ環境/.test(t)||/^能力の見立て/.test(t))return 'nou';
 if(/^この 1 年の推移/.test(t))return 'now';
 if(c==='dsp'||c==='tkp'||c==='stp'||/^方針$/.test(t))return 'sod';
 if(c==='rtp'||c==='fmp'||/^体とお金/.test(t))return 'kur';
 if(/(^|\s)grid2(\s|$)/.test(c)&&/^状態/.test(t))return 'now';
 return null;}
function dd(x,lab){const dt=[...x.querySelectorAll('dt')].find(d=>d.textContent.trim()===lab);return dt&&dt.nextElementSibling?dt.nextElementSibling.textContent.trim():'';}
function sum(x,r){const msT=k=>{const m=[...x.querySelectorAll('.ms')].find(e=>e.textContent.indexOf(k)===0);return m?m.textContent:'';};
 const so=(msT('素質の見立て').match(/師匠\s*([A-DS〜]+)/)||[])[1]||'?';const sg=(msT('総合の見立て').match(/師匠\s*(\S+?)・/)||[])[1]||'?';
 const c=Math.round(r.cond||0),f=Math.round(r.fat||0),m=Math.round(r.mor||0),tr=Math.round(r.tr==null?50:r.tr);const inj=r.inj?(r.inj.n||'けが')+'・'+(r.inj.s||''):'なし';
 const T=(lab,val,pct,cls)=>'<div class="'+(cls||'')+'"><small>'+lab+'</small><b>'+esc(String(val))+'</b>'+(pct==null?'':'<i><u style="width:'+Math.max(2,Math.min(100,pct))+'%"></u></i>')+'</div>';
 return '<div class="rsum">'+T('調子',dd(x,'調子')||c,c,c>=70?'g':c<35?'r':'')+T('疲労',dd(x,'疲労')||f,f,f>=70?'r':f<30?'g':'')+T('気力',m,m,m>=70?'g':m<35?'r':'')+T('けが',inj.replace(/・$/,''),null,r.inj?'r':'g')+T('信頼',tr,tr,tr>=70?'g':tr<35?'r':'')+T('総合',sg,null,'y')+T('素質',so,null,'y')+'</div>';}
function fix(){const x=document.querySelector('#mdl .rtbx');if(!x||x.dataset.rs||(UI.rtab||0)!==0)return;const r=G.R[window.__rid];if(!r)return;x.dataset.rs=1;
 const kids=[...x.children];const B={};GR.forEach(g=>{B[g[0]]=[];});let cur='now';kids.forEach(e=>{const g=grpOf(e);if(g)cur=g;B[cur].push(e);});
 let h=sum(x,r);const box=document.createElement('div');
 if(MODE==='tab'){h+='<div class="rsbar">'+GR.map(g=>'<button data-k="'+g[0]+'" class="'+(UI.rsT===g[0]?'on':'')+'">'+g[1]+'<small>'+g[2]+'</small></button>').join('')+'</div>';box.innerHTML=h;
  GR.forEach(g=>{const d=document.createElement('div');d.className='rsg'+(UI.rsT===g[0]?' on':'');d.dataset.k=g[0];B[g[0]].forEach(e=>d.appendChild(e));box.appendChild(d);});
  box.querySelectorAll('.rsbar button').forEach(bt=>bt.addEventListener('click',()=>{UI.rsT=bt.dataset.k;box.querySelectorAll('.rsbar button').forEach(z=>z.classList.toggle('on',z===bt));box.querySelectorAll('.rsg').forEach(z=>z.classList.toggle('on',z.dataset.k===UI.rsT));}));}
 else{box.innerHTML=h;GR.forEach(g=>{const d=document.createElement('details');d.className='rsacc';if(UI.rsA[g[0]])d.open=true;d.innerHTML='<summary><b>'+g[1]+'</b><small>'+g[2]+'</small></summary>';const w=document.createElement('div');w.className='rsg';B[g[0]].forEach(e=>w.appendChild(e));d.appendChild(w);d.addEventListener('toggle',()=>{UI.rsA[g[0]]=d.open?1:0;});box.appendChild(d);});}
 x.innerHTML='';x.appendChild(box);}
const s0=showR;showR=function(id){window.__rid=id;const v=s0.apply(this,arguments);try{fix();}catch(e){console.error(e)}return v;};window.showR=showR;window.rsFix=fix;
})();
