<style>/* v243 取組の再生を全画面のポップアップで(見本 fs3・テレビの字幕ふう) */
body.fsopen{overflow:hidden}
#fsov{position:fixed;inset:0;z-index:9999;background:radial-gradient(ellipse at 50% 40%,#2a1d14 0%,#0b0806 75%);color:#f3e9d2;display:flex;flex-direction:column}
#fsov .top{display:flex;align-items:center;gap:10px;padding:8px 14px;border-bottom:1px solid rgba(168,130,60,.5);font-size:15px;flex-wrap:wrap}
#fsov .top b{font-size:18px;color:#e8c46a}#fsov .top .sm{opacity:.75;font-size:13px}
#fsov .top .x{margin-left:auto;border:1px solid #a8823c;color:#e8c46a;background:none;border-radius:8px;padding:6px 14px;font-size:15px;cursor:pointer}
#fsov .mid{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:6px 12px;overflow:hidden}
#fsov .dhbox{display:flex!important;justify-content:center;width:100%}#fsov .dhbox>div:first-child{width:100%;display:flex;justify-content:center}
#fsov .dhw{width:min(100%,calc((100vh - 215px)*1.175))!important;max-width:none!important;margin:0 auto}
#fsov svg{width:100%!important;height:auto!important}
#fsov .dhph{display:none!important}
#fsov .cap{position:absolute;left:50%;transform:translateX(-50%);bottom:150px;max-width:86%;background:rgba(0,0,0,.74);border-left:4px solid #c0392b;padding:8px 14px;font-size:18px;line-height:1.5;color:#fff;border-radius:4px;pointer-events:none}
#fsov .cap:empty{display:none}
#fsov .bot{display:flex;gap:10px;justify-content:center;padding:8px;border-top:1px solid rgba(168,130,60,.35)}
#fsov .bot button{background:#120c08;border:1px solid #a8823c;color:#e8c46a;border-radius:10px;padding:9px 18px;font-size:16px;cursor:pointer}
@media (max-width:760px){#fsov .dhw{width:100%!important}#fsov .cap{font-size:16px;bottom:80px}}
</style>
<script>/* v243:「▶ 土俵で見る」を全画面のポップアップに(ダルマさん「取り組み動画再生はポップアップで全画面で表示」→ 見本 fs3)。
   中は今までの土俵(dhHTML・dhRun)。実況は土俵の上に字幕で 1 行ずつ。「もう一度見る」「次の一番」「× 閉じる」(Esc でも閉じる)。
   結果を伏せる(v218)は dhRun のあとに自動で外れる仕組みをそのまま使う。 */
(function(){
 let FT=0,CUR=null;
 const LIST=src=>src==='o'?(UI.dhO||[]):(UI.dhT||[]);
 window.fsClose=function(){clearInterval(FT);FT=0;CUR=null;const o=document.getElementById('fsov');if(o)o.remove();document.body.classList.remove('fsopen');};
 window.fsAgain=function(){if(!CUR)return;const c=document.getElementById('fscap');if(c)c.textContent='';try{dhRun('fsv',CUR.b);}catch(e){console.error(e);}};
 window.fsNext=function(){if(CUR)fsOpen(CUR.src,CUR.i+1);};
 window.fsOpen=function(src,i){const L=LIST(src);const b=L[i];if(!b)return;fsClose();const p=dhPick(b);CUR={src:src,i:i,b:b};
  const B=G&&G.B;const day=B&&B.day?(B.day===15?'千秋楽':B.day+'日目'):'';const r=G.R[p.E.id];const dv=r&&typeof DN!=='undefined'?DN[r.d]||'':'';
  const nx=i+1<L.length;
  const h='<div id="fsov"><div class="top"><b>'+esc(p.E.n)+'</b> 対 <b>'+esc(p.Wt.n)+'</b><span class="sm">'+esc(day+(dv?'・'+dv:''))+'</span><button class="x" onclick="fsClose()">× 閉じる</button></div>'
   +'<div class="mid">'+dhHTML('fsv',b,1)+'</div><div class="cap" id="fscap"></div>'
   +'<div class="bot"><button onclick="fsAgain()">もう一度見る</button>'+(nx?'<button onclick="fsNext()">次の一番 ▶</button>':'')+'</div></div>';
  document.body.insertAdjacentHTML('beforeend',h);document.body.classList.add('fsopen');
  setTimeout(()=>{try{dhRun('fsv',b);}catch(e){console.error(e);}},60);
  FT=setInterval(()=>{const ph=document.getElementById('fsvph');const c=document.getElementById('fscap');if(!ph||!c)return;const li=ph.querySelector('li.now')||ph.lastElementChild;const t=li?li.textContent.replace(/^\s*\d+\.\s*/,''):'';if(c.textContent!==t)c.textContent=t;},250);};
 const op=dhOpen;dhOpen=function(src,i){try{if(LIST(src)[i]){fsOpen(src,i);return;}}catch(e){console.error(e);}return op.apply(this,arguments);};window.dhOpen=dhOpen;
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.getElementById('fsov'))fsClose();});
})();
</script>
