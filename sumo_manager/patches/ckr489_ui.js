/* v486 チェックしていた子に、よその部屋が声をかけ始めたら、部屋タブの札でも知らせる(ダルマさん「1 実施」。v479 の入門の札と同じ場所・同じ知らせる人)。
 G.ckN に {t:'riv', cid:'r'+候補の番号, …} を入れる(入門の札の cid と分けるため)。同じ子の声かけが増えたら札の数を書きかえる。
 その子がよその部屋に入門したら、声かけの札は消して入門の札だけにする。部屋日誌の一行(v237)はそのまま。藍色の札(取られたわけではないので)。 */
(function(){
 const snap=()=>{const m={};(G.pros||[]).forEach(p=>{if(p.ck&&p.riv!=null)m[p.cid]=p.riv;});return m;};
 const mg=()=>(G.staff||[]).filter(s=>s.role==='sc').sort((a,b)=>(b.sk.net||0)-(a.sk.net||0))[0];
 function chk(m){G.ckN=G.ckN||[];
  (G.pros||[]).forEach(p=>{if(!p.ck||m[p.cid]==null)return;const rv=p.riv||0,r0=m[p.cid];if(rv<=r0)return;
   const id='r'+p.cid;const old=G.ckN.find(x=>x.cid===id);
   if(old){old.riv=rv;old.add=(old.add||0)+(rv-r0);old.b=G.bnum;old.wk=G.phase==='train'?G.wk:0;old.ph=G.phase;return;}
   const M=mg();G.ckN.push({t:'riv',cid:id,pcid:p.cid,n:p.n,home:p.r&&p.r.home||'',age:Math.floor(p.age||p.r&&p.r.age||0),riv:rv,add:rv-r0,b:G.bnum,wk:G.phase==='train'?G.wk:0,ph:G.phase,who:M?{k:'mg',sid:M.sid,n:M.n}:{k:'ki'},v:Math.floor(Math.random()*3)});});
  /* 入門の札が出た子・候補から消えた子の声かけの札は消す */
  G.ckN=G.ckN.filter(x=>x.t!=='riv'||(!G.ckN.some(y=>y.t!=='riv'&&String(y.cid)===String(x.pcid))&&(G.pros||[]).some(p=>String(p.cid)===String(x.pcid))));
  if(G.ckN.length>6)G.ckN=G.ckN.slice(-6);}
 /* v486 声をかける部屋が途中で増える(ダルマさん「実施」)。それまでは最初に一度決まるだけだった。
  チェックした子と有望な子(本当の素質 14.5 以上)だけ。週ごとに 素質16以上 6%・14.5以上 3%・それより下 1%(推定)。
  高校・大学の大きな大会のあとの時期(8〜9月=インターハイ、10〜11月=国体・全国学生、12〜1月=全日本選手権)は 2 倍(推定)。1 回に 1 部屋、上限 6。 */
 function grow(){if(G.phase!=='train')return;let tm=1;try{const i=((G.bnum-1)%6+6)%6;if(i===4||i===5||i===0)tm=2;}catch(e){}
  (G.pros||[]).forEach(p=>{if(!p||!p.r||p.int>=100)return;let pt;try{pt=potOf(p.r);}catch(e){return;}
   if(!p.ck&&pt<14.5)return;const rv=prosRiv(p);if(rv>=6)return;
   const q=(pt>=16?.06:pt>=14.5?.03:.01)*tm;if(Math.random()<q)p.riv=rv+1;});}
 window.rivGrow=grow;
 ['doWeek','nextCycle','advanceDay'].forEach(fn=>{const f0=window[fn];if(typeof f0!=='function')return;
  window[fn]=function(){let m={};try{m=snap();}catch(e){}const r=f0.apply(this,arguments);if(fn==='doWeek')try{grow();}catch(e){console.error(e);}try{chk(m);}catch(e){console.error(e);}return r;};});
 const when=x=>{try{return BASHO[((x.b-1)%6+6)%6]+'場所'+(x.ph==='train'?' 稽古 第 '+x.wk+' 週':x.ph==='basho'?' 場所中':' 場所のあと');}catch(e){return '';}};
 function card(x){const s=x.who.k==='mg'?(G.staff||[]).find(t=>String(t.sid)===String(x.who.sid)):null;
  let pic=null,who;try{if(x.who.k==='mg'){pic=s?piOfS(s):null;who='マネージャーの'+(s?s.n:x.who.n);}else{pic=STF.ki;who='仲の良い記者';}}catch(e){}
  if(!who)who=x.who.k==='mg'?'マネージャー':'仲の良い記者';
  const kid='<b>'+esc(x.n)+'</b>くん('+(x.age?x.age+' 歳':'')+(x.home?'・'+esc(x.home):'')+')';
  const nb=x.add>=2?x.add+' つの部屋':'よその部屋';
  const MG=['「親方、チェックしていた'+kid+'に、'+nb+'が声をかけ始めたそうです。」','「親方、'+kid+'の件です。'+nb+'の親方が会いに来たと聞きました。」','「親方、急いだほうがいいかもしれません。'+kid+'に'+nb+'も目をつけたようです。」'];
  const KI=['「ちょっと耳に入れておきます。'+kid+'に、'+nb+'が声をかけているようですよ。」','「親方、ご存じでしたか。'+kid+'のところに'+nb+'の人が来ていたそうです。」','「取材先で聞いたんですが、'+kid+'は'+nb+'からも誘われているそうです。」'];
  const q=(x.who.k==='mg'?MG:KI)[x.v%3];
  let pv='';try{const p=(G.pros||[]).find(p=>String(p.cid)===String(x.pcid));if(p&&typeof offerPv==='function'){const v=offerPv(p,1);if(v!=null&&isFinite(v))pv='・いまの入門の見込み(ふつうの勧誘)およそ '+Math.round(v*100)+'%';}}catch(e){}
  const sub=esc(when(x))+'・声をかけている部屋 '+x.riv+'(1 部屋ごとに見込みが下がります)'+pv;
  return '<div class="ckn ckr"><div class="ic">'+(pic?'<img src="'+pic+'" alt="">':'')+'</div><div class="bd"><div class="w">📰 お知らせ・'+esc(who)+'</div><div class="q">'+q+'</div><div class="s">'+sub+'</div><div class="bt"><button class="btn sm" onclick="ckNok(\''+x.cid+'\')">わかった</button><button class="btn sm" onclick="ckNgo(\''+x.cid+'\')">新弟子タブへ</button></div></div></div>';}
 const H0=window.ckNHTML;
 window.ckNHTML=function(){const L=G&&G.ckN||[];if(!L.length)return '';const keep=G.ckN;let out='';
  try{out=(L.length>=2?'<div class="cknh">チェックしていた子のお知らせ '+L.length+' 件<button class="btn sm" onclick="ckNall()">全部わかった</button></div>':'')+
   L.map(x=>{if(x.t==='riv')return card(x);G.ckN=[x];const h=H0();G.ckN=keep;return h;}).join('');}finally{G.ckN=keep;}return out;};
 document.head.insertAdjacentHTML('beforeend','<style>.ckn.ckr{border-color:#3f6fb8;background:rgba(18,32,58,.55)}.ckn.ckr .w{color:#9fc0ef}</style>');
})();
