/* v506 二人相撲で画面のスクロールが戻される(ダルマさん 2026-12-10「2人相撲 画面のスクロールが戻される」)
 原因(見立て):二人相撲は通信のたび(mpTick)に画面を描き直していた。描き直すと絵(稽古の帯の絵など)が作り直され、
 iPad の Safari では絵が読みこまれるまで高さが 0 になり、ページが一瞬短くなってスクロールが上に戻される。
 直し:①通信のあとは、帯・進み具合・相手の準備などが変わったときだけ描き直す(パッチ側)。
       ②同じ画面を描き直したときはスクロールの位置を保つ。絵の読みこみのあと・次のこま・0.3 秒後にも確かめて戻す。
         ただし、指で触った・プログラムでスクロールした(scrollTo / scrollIntoView)・画面が変わったときは戻さない。 */
(function(){
let lastIn=0,lastProg=0,lastView=null;
['touchstart','touchmove','wheel','keydown','mousedown','pointerdown'].forEach(e=>addEventListener(e,()=>{lastIn=Date.now();},{passive:true,capture:true}));
const sto=window.scrollTo;window.scrollTo=function(){lastProg=Date.now();return sto.apply(window,arguments);};
const siv=Element.prototype.scrollIntoView;Element.prototype.scrollIntoView=function(){lastProg=Date.now();return siv.apply(this,arguments);};
const Rk=render;render=function(){const v=UI.view,same=(v===lastView),y=window.scrollY,t=Date.now();const x=Rk.apply(this,arguments);lastView=UI.view;
 try{if(same&&y>0&&UI.view===v){const fix=()=>{if(lastIn>=t||lastProg>t||UI.view!==v)return;if(Math.abs(window.scrollY-y)>2)sto.call(window,0,y);};
   fix();document.querySelectorAll('#app img').forEach(im=>{if(!im.complete)im.addEventListener('load',fix,{once:true});});
   requestAnimationFrame(fix);setTimeout(fix,300);}}catch(e){}
 return x;};
/* 通信のあとに描き直すかを決める目印(帯・進み具合・相手の準備) */
window.mpSig=function(){try{const m=G&&G.mp||{},p=(typeof MP!=='undefined'&&MP.peer)||{},h=(typeof MPG!=='undefined'&&MPG.host)||{};
 return [typeof mpBar==='function'?mpBar():'',UI.view,G&&G.bnum,G&&G.phase,G&&G.wk,G&&G.B&&G.B.day,m.n,m.hReady,m.act,m.gh,G&&G.P&&G.P.length,p.n,p.ready,p.act,
  typeof MPG!=='undefined'?[MPG.n,MPG.ready,MPG.act,h.n,h.ready,h.act]:'',typeof MP!=='undefined'?[MP.err,MP.wasW]:''].join('|');}catch(e){return String(Date.now());}};
})();
