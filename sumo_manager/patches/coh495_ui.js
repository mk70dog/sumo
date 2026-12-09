<script>/* v492 部屋付き親方は、話が決まってから「雇う(迎える)」が出る(見本 cohire A。ダルマさん 12-09「部屋付き親方 雇うボタン 決まってたら表示する」→「A」)
 口説く → 話を持ちかける → その週の終わりに返事 → 決まったら「雇う(迎える)」。
 返事:「お世話になります」(決まり)/「少し考えさせてください」(次の週にまた持ちかけられる)/「今の部屋に残ります」(候補から消える)。
 決まる見込みは今の「来てくれる見込み」coAcc(会って話した回数・口添え・支度を含む)。決まり p、考えさせて (1−p)×0.6、断り (1−p)×0.4。数字は推定。
 決まった話は、雇える人が入れ替わる(場所が終わる)までに迎えないと流れる。マネージャーと、二人相撲の取り合い(声をかける)は前のまま。 */
(function(){
const st=document.createElement('style');st.textContent=
'.xst{grid-column:1/-1;margin:0 12px 8px;padding:7px 10px;border-radius:5px;font-size:13px;line-height:1.5;border:1px solid #c9a24a55;background:#0006;color:#e8dcc0}'+
'.xst .sg{display:inline-flex;gap:3px;vertical-align:middle;margin-right:6px}.xst .sg i{width:14px;height:6px;border-radius:2px;background:#ffffff22}.xst .sg i.on{background:#e0b44a}'+
'.xst small{display:block;color:#a99d84;font-size:11.5px}'+
'.xst.wait{border-color:#6f8fc9;background:#12203a88}.xst.wait b{color:#9cc3f0}'+
'.xst.soft{border-color:#a8823c}.xst.soft b{color:#e0b44a}'+
'.xst.ok{border:1px solid #e0b44a;background:linear-gradient(90deg,#3a2c0c,#1b1408);box-shadow:0 0 0 1px #e0b44a55 inset}.xst.ok b{color:#f6d77a;font-size:14px}'+
'.btn.hireok{background:linear-gradient(180deg,#f0cf6a,#c99a2e)!important;color:#1b1206!important;border-color:#f6d77a!important;font-weight:800;padding:6px 18px!important}'+
'.btn.offer{border-color:#6f8fc9!important;color:#bcd3f5!important}.btn.dis{opacity:.4;pointer-events:none}';
document.head.appendChild(st);
const MP=()=>!!(G&&G.P&&G.P.length>1);
const nmOf=s=>String(s.n||'').replace(/^元・/,'')+'親方';
/* 取り合い(二人相撲で相手も持っている人)は前の「声をかける」のまま */
const shared=s=>MP()&&!!s.stShared;
const isCo=s=>s&&s.role==='co';
window.coState=s=>s&&s.coSt?s.coSt.t:'';
/* 話を持ちかける */
window.coOffer=function(sid,quiet){const s=(G.market||[]).find(x=>x.sid===sid);let m='';
 if(!isCo(s))m='この人はもういません。';
 else if(G.phase!=='train')m='話を持ちかけられるのは稽古の週です。';
 else if(s.coSt&&s.coSt.t==='w')m='返事を待っています。返事はこの週の終わりに出ます。';
 else if(s.coSt&&s.coSt.t==='ok')m='もう決まっています。「雇う(迎える)」で迎えられます。';
 else if(G.staff.filter(x=>x.role==='co').length>=ROLE.co.max)m='部屋付き親方は '+ROLE.co.max+' 人までです。';
 if(!m){s.coSt={t:'w',wk:vWk(),n:((s.coSt&&s.coSt.n)||0)+1};addNews(nmOf(s)+'に、うちの部屋付き親方に来てもらえないか話を持ちかけました。返事は週の終わりに出ます。');}
 if(quiet)return m||'OK';save();render();if(m)alertM('部屋付き親方',m);else alertM('話を持ちかけました',nmOf(s)+'に話を持ちかけました。返事はこの週の終わりに出ます。'+(s.from?'('+esc(s.from)+'部屋の親方とも話をします)':''));return m||'OK';};
/* 週の終わりに返事 */
function answer(){(G.market||[]).slice().forEach(s=>{if(!isCo(s)||!s.coSt||s.coSt.t!=='w')return;if(s.coSt.wk===vWk()&&G.phase!=='train')return;
 let p=.5;try{p=coAcc(s);}catch(e){}const r=Math.random();const nm=nmOf(s);
 if(r<p){s.coSt={t:'ok',b:G.bnum,n:s.coSt.n};addNews(nm+'から「お世話になります」と返事がありました。'+(s.from?s.from+'部屋の親方とも話がつきました。':'')+'スタッフの「雇う」から迎えられます。');}
 else if(r<p+(1-p)*.6){s.coSt={t:'s',n:s.coSt.n};addNews(nm+'から「少し考えさせてください」と返事がありました。また話を持ちかけられます。');}
 else{G.market=G.market.filter(x=>x!==s);addNews(nm+'に部屋付き親方の話をしましたが、「今の部屋に残ります」と断られました。');}});}
window.coAnswer=answer;
const dw0=window.doWeek;if(typeof dw0==='function')window.doWeek=function(){try{answer();}catch(e){console.error(e);}return dw0.apply(this,arguments);};
/* 決まった話が流れたら知らせる */
const nc0=window.nextCycle;if(typeof nc0==='function')window.nextCycle=function(){const ok=(G.market||[]).filter(s=>isCo(s)&&coState(s)==='ok');const r=nc0.apply(this,arguments);
 try{ok.forEach(s=>{if(!(G.market||[]).some(x=>x.sid===s.sid)&&!(G.staff||[]).some(x=>x.sid===s.sid))addNews(nmOf(s)+'との話は、迎えないうちに流れました。');});}catch(e){}return r;};
/* 雇う:決まった人だけ。決まっていれば必ず来てくれる */
const hs1=hireStaff;hireStaff=function(sid){const s=(G.market||[]).find(x=>x.sid===sid);
 if(!isCo(s)||window._stGo||shared(s))return hs1.apply(this,arguments);
 if(coState(s)!=='ok')return 'まだ話が決まっていません。「口説く」で気持ちを固めてから「話を持ちかける」と、週の終わりに返事が出ます。';
 window._stForce=sid;try{const m=hs1.apply(this,arguments);if(m==='OK')delete s.coSt;return m;}finally{window._stForce=null;}};
/* 口説くの窓の下のボタン */
window.coMainBtn=function(s,sid,R){if(!isCo(s)||(R&&R.length)||shared(s))return '<button class="btn main" onclick="closeM();doHire('+sid+')">'+(R&&R.length?'声をかける':'雇う')+'</button>';
 const t=coState(s);if(t==='ok')return '<button class="btn main hireok" onclick="closeM();doHire('+sid+')">雇う(迎える)</button>';
 if(t==='w')return '<button class="btn main dis">返事待ち</button>';
 return '<button class="btn main" onclick="closeM();coOffer('+sid+')">'+(t==='s'?'もう一度持ちかける':'話を持ちかける')+'</button>';};
/* 札 */
function paint(){if(!G||UI.view!=='staff')return;document.querySelectorAll('#app .card.xco').forEach(c=>{if(c.classList.contains('stc'))return;
 const b=c.querySelector(':scope>.btns');if(!b)return;const hb=b.querySelector('[onclick^="doHire("]')||b.querySelector('[data-cosid]');if(!hb)return;
 const sid=+(hb.dataset.cosid||hb.getAttribute('onclick').match(/\d+/)[0]);const s=(G.market||[]).find(x=>x.sid===sid);if(!isCo(s)||shared(s))return;
 const t=coState(s),n=s.stTalk||0,key=t+'|'+n;if(c.dataset.coh===key)return;c.dataset.coh=key;
 const old=c.querySelector(':scope>.xst');if(old)old.remove();
 let cls='',txt='',btn='<button class="btn sm" data-cosid="'+sid+'" onclick="stOpen('+sid+')">口説く</button>';
 if(t==='ok'){cls='ok';txt='<b>✓ 来てくれることに決まりました</b><small>'+(s.from?esc(s.from)+'部屋の親方とも話がつきました。':'')+'雇える人が入れ替わる(場所が終わる)までに迎えないと、話は流れます。</small>';btn='<button class="btn sm hireok" onclick="doHire('+sid+')">雇う(迎える)</button>';}
 else if(t==='w'){cls='wait';txt='<b>返事を待っています</b>(この週の終わり)<small>今週は「会って話す」はまだできます。</small>';}
 else if(t==='s'){cls='soft';txt='<b>「少し考えさせてください」</b><small>また話を持ちかけられます。もう一度会って話すと決まりやすくなります。</small>';btn+='<button class="btn sm offer" onclick="coOffer('+sid+')">もう一度持ちかける</button>';}
 else{txt='<span class="sg">'+[1,2,3].map(k=>'<i class="'+(k<=n?'on':'')+'"></i>').join('')+'</span>会って話した <b>'+n+'</b> 回・まだ話を持ちかけていません<small>口説いて気持ちを固めてから「話を持ちかける」。返事は週の終わりに出ます。</small>';btn+='<button class="btn sm offer" onclick="coOffer('+sid+')">話を持ちかける</button>';}
 b.innerHTML='<span class="kaku">給与は協会から</span>'+btn;const d=document.createElement('div');d.className='xst '+cls;d.innerHTML=txt;c.insertBefore(d,b);});}
window.coPaint=paint;
const R1=render;render=function(){const x=R1.apply(this,arguments);try{paint();}catch(e){console.error(e);}return x;};
setInterval(()=>{try{paint();}catch(e){}},700);
})();
</script>
