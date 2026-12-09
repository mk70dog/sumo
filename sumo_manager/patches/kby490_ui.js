/* v487 案:力士の窓「能力」に「この 1 年の伸び(場所ごと)」(見本 C。ダルマさん「3」)。
 v475 の場所ごとの合計(G.kbA)が次の場所へ切りかわるとき、力士ごとに r.kbY へ残す(6 場所まで)。
 {b:場所の番号, d:{体力,技術,柔軟性,心}, t:合計, n:週の数, fa:疲れの平均, inj:けがで休んだ週}。
 番付と勝ち負けは r.hist(同じ b)から。 */
(function(){
 const CAT=[['体力','#e7c165'],['技術','#5b8fd9'],['柔軟性','#5aa469'],['心','#b07cc6']];
 const dw0=doWeek;doWeek=function(){
  try{if(G&&G.phase==='train'&&G.kbA&&G.kbA.n&&G.kbA.bn!==G.bnum){const A=G.kbA;
   Object.keys(A.r).forEach(id=>{const r=G.R[id];if(!r)return;const e=A.r[id];r.kbY=r.kbY||[];if(r.kbY.some(x=>x.b===A.bn))return;
    const d={};CAT.forEach(([k])=>{d[k]=Math.round((e.d[k]||0)*100)/100;});
    r.kbY.push({b:A.bn,d,t:Math.round(CAT.reduce((s,[k])=>s+(e.d[k]||0),0)*100)/100,n:e.n,fa:e.n?Math.round(e.fs/e.n):0,inj:e.inj||0});
    if(r.kbY.length>6)r.kbY=r.kbY.slice(-6);});}}catch(e){console.error(e);}
  return dw0.apply(this,arguments);};
 const BN=b=>{try{return BASHO[((b-1)%6+6)%6].replace('場所','');}catch(e){return '';}};
 const short=rk=>String(rk||'').replace(/^[東西]/,'').replace('枚目','');
 window.kbyHTML=function(r){const Y=(r&&r.kbY)||[];
  let h='<div class="pn kby"><h3>この 1 年の伸び<small>場所ごと・稽古の週の合計</small></h3>';
  if(!Y.length)return h+'<div class="mute" style="font-size:13px">次の場所から記録します(場所の前の稽古の週を合計します)。</div></div>';
  const mx=Math.max(.3,...Y.map(y=>CAT.reduce((s,[k])=>s+Math.max(0,y.d[k]),0))),mn=Math.min(0,...Y.map(y=>CAT.reduce((s,[k])=>s+Math.min(0,y.d[k]),0)));
  const H=120,sc=H/(mx-mn),zero=mx*sc;
  h+='<div class="kbyc">';
  Y.forEach(y=>{const hs=(r.hist||[]).find(x=>x.b===y.b);
   let up=zero,dn=zero,bars='';
   CAT.forEach(([k,c])=>{const v=y.d[k]||0;const px=Math.abs(v)*sc;if(px<.5)return;
    if(v>0){up-=px;bars+='<i style="top:'+up+'px;height:'+px+'px;background:'+c+'"></i>';}else{bars+='<i style="top:'+dn+'px;height:'+px+'px;background:'+c+';opacity:.55"></i>';dn+=px;}});
   const best=y.t===Math.max(...Y.map(z=>z.t));
   h+='<div class="kbyb"><b class="'+(y.t<0?'neg':best?'best':'')+'">'+(y.t>0?'+':'')+y.t.toFixed(2)+'</b>'+
    '<div class="kbyB" style="height:'+H+'px"><u style="top:'+zero+'px"></u>'+bars+'</div>'+
    '<span class="bn">'+BN(y.b)+'</span>'+
    '<span class="rk">'+(hs?short(hs.rk)+'<br>'+hs.w+'勝'+hs.l+'敗'+(hs.ab?hs.ab+'休':''):'—')+'</span>'+
    '<span class="tg">'+(y.inj?'<em class="ij">けが '+y.inj+'週</em>':'')+(y.fa>=70?'<em class="ft">疲れ '+y.fa+'</em>':'')+'</span></div>';});
  h+='</div><div class="kbyl">'+CAT.map(([k,c])=>'<span><i style="background:'+c+'"></i>'+k+'</span>').join('')+'</div>';
  /* ひとこと */
  const b=Y.reduce((a,z)=>z.t>a.t?z:a,Y[0]),w=Y.reduce((a,z)=>z.t<a.t?z:a,Y[0]);let s;
  if(Y.every(z=>z.t<0))s='どの場所の前も力が落ちています(いちばん落ちたのは '+BN(w.b)+'場所の前 '+w.t.toFixed(2)+')。'+(w.inj?'けがで休んだ週がありました。':'');else{s='いちばん伸びたのは '+BN(b.b)+'場所の前('+(b.t>0?'+':'')+b.t.toFixed(2)+')。';
  if(Y.length>1&&w!==b)s+=w.inj?BN(w.b)+'場所の前はけがで休んだ週があり、伸びが小さめ。':w.fa>=70?BN(w.b)+'場所の前は疲れがたまっていて、伸びが小さめ。':w.t<0?BN(w.b)+'場所の前は力が落ちました。':'';
  }
  if((r.age||0)>=32&&Y.slice(-2).every(z=>z.t<0))s+='年齢で落ちる時期に入っています。';
  return h+'<div class="kbys">'+s+'</div></div>';};
 document.head.insertAdjacentHTML('beforeend','<style id="kby490">.kby h3 small{font-size:11px;color:#a9b4cc;margin-left:8px;font-weight:400}'+
  '.kbyc{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin:8px 0 4px}.kbyb{display:flex;flex-direction:column;align-items:center;gap:3px;min-width:0}'+
  '.kbyb>b{font-size:13px;color:#e8e2d4;font-variant-numeric:tabular-nums}.kbyb>b.best{color:#f6d77a}.kbyb>b.neg{color:#e0897f}'+
  '.kbyb .kbyB{position:relative;background:none;width:min(34px,70%);}.kbyb .kbyB i{position:absolute;left:0;right:0;border-radius:2px}.kbyb .kbyB u{position:absolute;left:-6px;right:-6px;border-top:1px solid rgba(220,230,255,.35)}'+
  '.kbyb .bn{font-size:13px;color:#f6d77a;font-weight:700}.kbyb .rk{font-size:11px;color:#c8d3ea;text-align:center;line-height:1.35}.kbyb .tg{min-height:16px;display:flex;flex-direction:column;align-items:center}'+
  '.kbyb .tg em{font-style:normal;font-size:10px;border-radius:8px;padding:0 5px;margin-top:2px}.kbyb .tg .ij{background:#6b2a24;color:#ffd9d2}.kbyb .tg .ft{background:#5a4a1c;color:#ffe9a8}'+
  '.kbyl{display:flex;gap:12px;flex-wrap:wrap;font-size:12px;color:#c8d3ea;margin:6px 0}.kbyl i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}'+
  '.kbys{font-size:13px;color:#e8e2d4;border-top:1px solid rgba(220,230,255,.15);padding-top:6px}</style>');
 /* 力士の窓:「能力」の「育つ環境」の下に入れる */
 const sr0=showR;showR=function(id){const x=sr0.apply(this,arguments);
  try{const r=G.R[id];const m=document.getElementById('mdl');if(r&&m&&!m.querySelector('.kby')){const pn=[...m.querySelectorAll('.rsg .pn')].find(e=>/育つ環境/.test((e.querySelector('h3')||{}).textContent||''));
   if(pn)pn.insertAdjacentHTML('afterend',kbyHTML(r));}}catch(e){console.error(e);}
  return x;};
})();
