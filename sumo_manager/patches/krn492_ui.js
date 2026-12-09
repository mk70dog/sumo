/* v489 ①記録タブの新着を分かりやすく(ダルマさん 12-09「記録タブ 何が新着なのかわからない」→ 見本 krnew_A〜C →「c」)。
 記録タブを開いたときの「前に見た記事」(UI.nwM、v194)より新しい記事の数を n として:
 ・分類のボタンの上に細い帯「新しい記事が n 件 あります(メディア) 見る ▶」(見るでメディアの分類へ)。
 ・「メディア」の分類のボタンに赤い「新 n」。
 ・メディアの見出しが「新しい情報はありません」と「新 n」で食いちがっていたので、見出しも「新しい記事 n 件」に。
 タブを一度離れて開き直すと、読んだことになって消える(前からの決まり)。
 ②場所中は新弟子に会いに行けない(ダルマさん 12-09「行けないようにするのは?」)。親方衆(師匠・部屋付き親方)は本場所の最中、
 勝負審判・入口のもぎり・場内整理など協会の仕事がある(Number「親方の役割」)。会いに行く人は親方衆だけなので、場所中は誰も行けない。場所明け(場所を終えて)からは行ける。 */
(function(){
 const nNew=()=>{try{if(!G||!G.media)return 0;const s0=UI.nwM!=null?UI.nwM:(G.media.seen||0);return G.media.L.filter(x=>x.id>s0).length;}catch(e){return 0;}};
 window.krNewGo=function(){krTab('med');setTimeout(()=>{const e=document.querySelector('.nwbar')||document.querySelector('.mgrid');if(e)e.scrollIntoView({block:'center'});},60);};
 function deco(){if(!G||UI.view!=='kiroku')return;const n=nNew();const krt=document.querySelector('.krt');if(!krt)return;
  document.querySelectorAll('.krnw').forEach(e=>e.remove());
  if(!n)return;
  const mb=[...krt.querySelectorAll('button')].find(b=>/krTab\('med'\)/.test(b.getAttribute('onclick')||''));
  if(mb){mb.classList.add('krnb');if(!mb.querySelector('.krnn'))mb.insertAdjacentHTML('beforeend','<span class="krnn">新 '+n+'</span>');}
  if(UI.krT!=='med')krt.insertAdjacentHTML('beforebegin','<div class="krnw"><span class="t">📰 新しい記事が <b>'+n+' 件</b> あります(メディア)</span><button onclick="krNewGo()">見る ▶</button></div>');
  document.querySelectorAll('.pn h2 .sub, summary small').forEach(e=>{if(/新しい情報(はありません| \d+ 件)/.test(e.textContent))e.textContent='新しい記事 '+n+' 件';});}
 const R0=render;render=function(){const x=R0.apply(this,arguments);try{deco();}catch(e){console.error(e);}return x;};
 /* ② 場所中は会いに行けない */
 const MSG='本場所の最中は、親方衆は協会の仕事(勝負審判・入口のもぎり・場内整理など)があり、新弟子に会いに行けません。場所を終えてから行けます。';
 const tp0=trackPros;trackPros=function(cid,who){if(G&&G.phase==='basho')return MSG;return tp0.apply(this,arguments);};
 /* 見守りの名簿の「親に会いに行く」(親方が出かける)も場所中はできない */
 if(typeof mmAct==='function'){const ma0=mmAct;mmAct=function(id,k){if(k==='oya'&&G&&G.phase==='basho')return '本場所の最中は、親方は協会の仕事があり、会いに行けません。場所を終えてから行けます。';return ma0.apply(this,arguments);};}
 function lockVis(){if(!G||G.phase!=='basho')return;
  document.querySelectorAll('button[onclick*="doTrack("],button[onclick*="\'oya\')"]').forEach(b=>{if(b.disabled)return;b.disabled=true;b.classList.add('bsoff');
   const box=b.parentElement;if(box&&!box.querySelector('.bsno'))box.insertAdjacentHTML('beforeend','<div class="bsno">場所中は会いに行けません(親方衆は協会の仕事)。場所を終えてから行けます。</div>');});}
 const R1=render;render=function(){const x=R1.apply(this,arguments);try{lockVis();}catch(e){}return x;};
 document.head.insertAdjacentHTML('beforeend','<style id="krn489">.krnw{display:flex;align-items:center;gap:10px;flex-wrap:wrap;border-left:5px solid #b3261e;background:rgba(18,32,58,.6);border-radius:8px;padding:8px 12px;margin:0 0 10px;color:#e8e2d4;font-size:14px}.krnw .t{flex:1;min-width:0}.krnw b{color:#f6d77a}.krnw button{all:unset;cursor:pointer;color:#f6d77a;border:1px solid #e7c165;border-radius:14px;padding:4px 12px;font-size:13px;white-space:nowrap}'+
  '.krnn{display:inline-block;background:#b3261e;color:#fff;font-size:11px;font-weight:700;border-radius:9px;padding:1px 7px;margin-left:6px}.krt button.krnb{border-color:#b3261e!important}'+
  '.bsno{font-size:12px;color:#f6d77a;margin-top:4px;width:100%}button.bsoff{opacity:.45;cursor:default}</style>');
})();
