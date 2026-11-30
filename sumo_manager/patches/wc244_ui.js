<style>/* v244 全画面の再生:観客席を左右に広げ(見本 ws2)、東西の力士の札を重ねる(見本 wc1) */
#fsov .dhw{position:relative}
#fsov .wcc{position:absolute;top:50%;transform:translateY(-50%);width:16.5%;z-index:5;text-align:center;color:#f3e9d2;pointer-events:none;background:rgba(12,8,5,.78);border:1px solid #a8823c;border-radius:10px;padding:8px;box-shadow:0 4px 14px rgba(0,0,0,.6)}
#fsov .wcc.e{left:1.2%}#fsov .wcc.w{right:1.2%}
#fsov .wcc img{width:100%;display:block;border-radius:6px;margin-bottom:6px}
#fsov .wcc .noimg{aspect-ratio:3/4.4;border-radius:6px;margin-bottom:6px;background:repeating-linear-gradient(45deg,#3a2a1c,#3a2a1c 8px,#2e2116 8px,#2e2116 16px);display:flex;align-items:center;justify-content:center;font-size:44px;color:#a8823c}
#fsov .wcc .sd{display:inline-block;font-size:12px;padding:1px 8px;border-radius:4px;color:#fff;font-weight:700}#fsov .wcc.e .sd{background:#b0392b}#fsov .wcc.w .sd{background:#2b4f8a}
#fsov .wcc .nm{font-size:clamp(14px,2vw,24px);font-weight:800;color:#fff;line-height:1.2}
#fsov .wcc .ln{font-size:clamp(10px,1.15vw,13px);line-height:1.5;color:#e8dcc0}#fsov .wcc .ln b{color:#e8c46a;font-size:1.25em}
</style>
<script>/* v244:全画面の再生(v243)を横に広げる(ダルマさん「両サイドをワイドにする」→ ws2、「重ねて左右に東西の力士の札を置く」→ wc1)。
   横長の画面(幅 760 以上で横向き)だけ。床(升席の模様)を左右に 212 ずつ広げ、空いたところに観客を新しく並べる(写しの継ぎ目を出さない)。
   札:絵(なければ四股名の 1 文字)・東西・四股名・番付・部屋・今場所の成績(その日までの勝ち負け。結果を伏せる中は今日の一番の前の成績)。 */
(function(){
 const NS='http://www.w3.org/2000/svg';const EXT=212;
 function widen(){const sv=document.getElementById('fsv');if(!sv||sv.dataset.wide)return false;
  const bg=sv.querySelector(':scope > rect');const cr=sv.querySelector('g.crowd');if(!bg||!cr)return false;sv.dataset.wide='1';
  bg.setAttribute('x',-315-EXT);bg.setAttribute('width',630+2*EXT);
  const C=['#c9a24a','#6a3a3a','#2d4d7a','#ddd','#3a4a6a','#4a6a4a','#8a3a2a','#555','#b5452f','#7a6a9a'],H=['#2b2420','#1d1d1d','#3a2d22','#4a3a2a','#6b5a4a','#ccc'];
  let sd=7;const rn=()=>{sd=(sd*1103515245+12345)>>>0;return (sd>>>8)/16777216;};const fr=document.createDocumentFragment();
  for(const side of [-1,1]){const x0=side<0?-315-EXT+10:317,x1=side<0?-317:315+EXT-10;
   for(let y=-258;y<=262;y+=16.4)for(let x=x0;x<=x1;x+=16.9){if(rn()<.08)continue;const g=document.createElementNS(NS,'g');g.setAttribute('class','fan');g.setAttribute('transform','translate('+(x+(rn()-.5)*2).toFixed(1)+','+(y+(rn()-.5)*2).toFixed(1)+')');
    g.innerHTML='<g style="animation-delay:-'+(rn()*.6).toFixed(2)+'s"><circle r="8.8" fill="'+C[(rn()*C.length)|0]+'" cy="3"></circle><circle r="6" fill="'+H[(rn()*H.length)|0]+'" cy="-2"></circle></g>';fr.appendChild(g);}}
  cr.appendChild(fr);const X=315+EXT;sv.setAttribute('viewBox',(-X)+' -268 '+(2*X)+' 536');
  const w=document.querySelector('#fsov .dhw');if(w)w.style.setProperty('width','min(100%,calc((100vh - 215px)*'+((2*X)/536).toFixed(3)+'))','important');return true;}
 function recTo(id){const B=G.B;const c=B&&B.rec?B.rec[id]:null;if(!c)return '';const d=B.day||0;
  /* 結果を伏せる中の今日の一番は前日までの成績 */
  let n=d;try{const b=window._fsB;if(b&&typeof fzC==='function'&&fzC(b))n=d-1;}catch(e){}
  let w=0,l=0;(c.res||[]).slice(0,Math.max(0,n)).forEach(y=>{if(!y)return;if(y.r==='○'||y.r==='□')w++;else if(y.r==='●'||y.r==='■'||y.r==='や')l++;});return w+'勝'+l+'敗';}
 function card(id,side){const r=G.R[id];if(!r)return '';const im=typeof piOfR==='function'?piOfR(r):null;const h=G.heya[r.h];
  return '<div class="wcc '+(side==='東'?'e':'w')+'">'+(im?'<img src="'+im+'" alt="">':'<div class="noimg">'+esc(r.n.slice(0,1))+'</div>')+'<div class="sd">'+side+'</div><div class="nm">'+esc(r.n)+'</div><div class="ln">'+esc(r.rkS||'')+'<br>'+esc(h?h.n:'')+'<br><b>'+recTo(id)+'</b></div></div>';}
 function deco(b){try{if(!(innerWidth>=760&&innerWidth>innerHeight))return;window._fsB=b;if(!widen())return;const p=dhPick(b);const w=document.querySelector('#fsov .dhw');if(w&&!w.querySelector('.wcc'))w.insertAdjacentHTML('beforeend',card(p.E.id,'東')+card(p.Wt.id,'西'));}catch(e){console.error(e);}}
 const f0=window.fsOpen;window.fsOpen=function(src,i){const r=f0.apply(this,arguments);try{const L=src==='o'?(UI.dhO||[]):(UI.dhT||[]);if(L[i])deco(L[i]);}catch(e){console.error(e);}return r;};
})();
</script>
