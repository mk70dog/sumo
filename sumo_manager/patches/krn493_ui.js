/* v489(②は v490 で変更) ①記録タブの新着を分かりやすく(ダルマさん 12-09「記録タブ 何が新着なのかわからない」→ 見本 krnew_A〜C →「c」)。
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
 /* ② 場所中は、本場所の土地の近くの子にだけ会いに行ける(v490、ダルマさん 12-09「これなら無理して行かないかな」)。
  親方衆は場所中、勝負審判・入口のもぎり・場内整理など協会の仕事がある(Number)。場所中に会ってはいけない決まりは見つからないので、
  仕事を抜けて近場へ行くことはできる形に。行くと 徳 が少し下がる(協会・後援者からの信用。tkToku(-2)=−1.2)と評判 −0.5(推定)。
  近場:東京の場所=関東と山梨、大阪=近畿、名古屋=愛知・岐阜・三重・静岡、九州=福岡・佐賀・長崎・熊本・大分・山口(推定)。海外の子は行けない。 */
 const NEAR={東京:/東京|神奈川|埼玉|千葉|茨城|栃木|群馬|山梨/,大阪:/大阪|京都|兵庫|奈良|和歌山|滋賀/,名古屋:/愛知|岐阜|三重|静岡/,福岡:/福岡|佐賀|長崎|熊本|大分|山口/};
 const VEN=['東京','大阪','東京','名古屋','東京','福岡'];
 window.bsVenue=function(){return VEN[((G.bnum-1)%6+6)%6];};
 window.bsNear=function(r){if(!r||r.fr)return false;const v=bsVenue();return NEAR[v].test(String(r.home||''));};
 const NOW='本場所の最中は、親方衆は協会の仕事(勝負審判・入口のもぎり・場内整理など)があります。';
 const farMsg=()=>NOW+'場所中に会いに行けるのは、本場所の土地('+bsVenue()+')の近くの子だけです。場所を終えてから行けます。';
 function cost(){try{if(typeof tkToku==='function')tkToku(-2);}catch(e){}G.rep=cl(G.rep-.5,0,100);}
 const tp0=trackPros;trackPros=function(cid,who){if(!(G&&G.phase==='basho'))return tp0.apply(this,arguments);
  const p=(G.pros||[]).find(x=>x.cid===cid);if(!p)return tp0.apply(this,arguments);if(!bsNear(p.r))return farMsg();
  const v0=p.vc||0;const m=tp0.apply(this,arguments);if((p.vc||0)>v0){cost();addNews('場所中、'+(who==null||String(who)==='oy'?'親方':'部屋付き親方')+'が協会の仕事を抜けて'+p.n+'に会いに行きました。「場所中に部屋の用事か」と言う人もいます(徳が少し下がりました)。');return m+'(場所中に協会の仕事を抜けたので、徳が少し下がりました)';}return m;};
 /* 見守りの名簿の「親に会いに行く」も同じ */
 if(typeof mmAct==='function'){const ma0=mmAct;mmAct=function(id,k){if(k!=='oya'||!(G&&G.phase==='basho'))return ma0.apply(this,arguments);
  const m=(G.mimi||[]).find(x=>x.id===id);const r=m&&m.p&&m.p.r;if(!bsNear(r))return farMsg();const a0=m&&m.act&&m.act.oya;const res=ma0.apply(this,arguments);if(m&&m.act&&m.act.oya!==a0){cost();res&&addNews('場所中、親方が協会の仕事を抜けて見守りの子の親に会いに行きました(徳が少し下がりました)。');}return res;};}
 function lockVis(){if(!G||G.phase!=='basho')return;
  document.querySelectorAll('button[onclick*="doTrack("]').forEach(b=>{const cid=(/doTrack\('([^']+)'/.exec(b.getAttribute('onclick')||'')||[])[1];const p=(G.pros||[]).find(x=>x.cid===cid);mark(b,p&&bsNear(p.r));});
  document.querySelectorAll('button[onclick*="\'oya\')"]').forEach(b=>{const id=(/mmActUI\('([^']+)'/.exec(b.getAttribute('onclick')||'')||[])[1];const m=(G.mimi||[]).find(x=>String(x.id)===String(id));mark(b,m&&m.p&&bsNear(m.p.r));});}
 function mark(b,near){const box=b.parentElement;if(!box||box.querySelector('.bsno'))return;
  if(near){box.insertAdjacentHTML('beforeend','<div class="bsno ok">場所中:協会の仕事を抜けて行きます(徳が少し下がります)</div>');}
  else{if(!b.disabled){b.disabled=true;b.classList.add('bsoff');}box.insertAdjacentHTML('beforeend','<div class="bsno">場所中は本場所の土地('+bsVenue()+')の近くの子だけ会いに行けます。場所を終えてから行けます。</div>');}}
 const R1=render;render=function(){const x=R1.apply(this,arguments);try{lockVis();}catch(e){}return x;};
 document.head.insertAdjacentHTML('beforeend','<style id="krn489">.krnw{display:flex;align-items:center;gap:10px;flex-wrap:wrap;border-left:5px solid #b3261e;background:rgba(18,32,58,.6);border-radius:8px;padding:8px 12px;margin:0 0 10px;color:#e8e2d4;font-size:14px}.krnw .t{flex:1;min-width:0}.krnw b{color:#f6d77a}.krnw button{all:unset;cursor:pointer;color:#f6d77a;border:1px solid #e7c165;border-radius:14px;padding:4px 12px;font-size:13px;white-space:nowrap}'+
  '.krnn{display:inline-block;background:#b3261e;color:#fff;font-size:11px;font-weight:700;border-radius:9px;padding:1px 7px;margin-left:6px}.krt button.krnb{border-color:#b3261e!important}'+
  '.bsno{font-size:12px;color:#f6d77a;margin-top:4px;width:100%}.bsno.ok{color:#c8d3ea}button.bsoff{opacity:.45;cursor:default}</style>');
})();
