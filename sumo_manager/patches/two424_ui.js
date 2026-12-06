/* v421 二人相撲の最初の画面を、トップ画面・一人相撲と同じ左の藍の帯に(見本 two424 → two424b・two424c、ダルマさん 12-06「両方実施」)。
   親になる:勝負の形 → (期間/目標・期限) → 点の数え方 → (場所ごとの目標) → 始め方 を 1 つずつ選んで進む。
   はじめから選ばれているもの:勝負の形=目標レース、点の数え方=新弟子力士(=スカウトした力士だけ)、始め方=独立して開始。「実在の部屋で始める」→「既存の部屋」。
   親が「独立して開始」で始めた二人相撲に子が参加すると、子も独立の手順(v98 の独立して参加)になる。 */
(function(){
 try{if(typeof SBC_T==='object')SBC_T.sc='新弟子力士';}catch(e){}
 UI.mpSb=UI.mpSb||{k:2,y:10,g:'yok'};
 function sbDef(){const o=UI.mpSb;if(!o.v424){o.v424=1;o.k=2;o.c='sc';if(!o.g||!(typeof SBG==='object'&&SBG[o.g]))o.g='yok';if(o.y==null)o.y=10;if(o.lim==null)o.lim=0;o.go='dok';}return o;}
 function seq(k){return k===1?['k','y','c','mk','go']:k===2?['k','g','lim','c','go']:k===3?['k','c','mk','go']:['k','go'];}
 const NM={k:'勝負の形',y:'期間',g:'目標',lim:'期限',c:'点の数え方',mk:'場所ごとの目標',go:'始め方'};
 const E=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 function gName(g){return (typeof SBG==='object'&&SBG[g])?SBG[g][0]:((typeof SB_GOAL==='object'&&SB_GOAL[g])||g);}
 function cName(c){return c==='sc'?'新弟子力士':c==='ik'?'育てた力士だけ':'全員';}
 function sumLine(o,upto){const L=seq(o.k),out=[];for(const st of L){if(st===upto)break;if(st==='k')out.push(SBX[o.k].nm);else if(st==='y')out.push(o.y+' 年');else if(st==='g')out.push(gName(o.g));else if(st==='lim')out.push(o.lim?'期限 '+o.lim+' 年':'期限なし');else if(st==='c')out.push(cName(o.c));else if(st==='mk')out.push(o.mk?'目標も点':'目標は点にしない');}return out.join('・');}
 window.mp2Go=function(st){UI.mp2s=st;render();};
 window.mp2Back=function(){const o=sbDef();if(!UI.mp2s){topMode(null);return;}const L=seq(o.k);const i=L.indexOf(UI.mp2s);UI.mp2s=i>0?L[i-1]:null;render();};
 window.mp2Pick=function(key,v){const o=sbDef();o[key]=v;const L=seq(o.k);const st=key==='go'?'go':UI.mp2s;const i=L.indexOf(st);
  if(st==='go'){if(v==='dokR'||v==='realR'){mp2Rand(v);return;}mpNewHost(v);return;}UI.mp2s=L[i+1]||'go';render();};
 /* ランダムで始める(親):既存=実在の部屋から 1 つ、独立=独立できる親方から 1 人と、その内弟子(ついてくるかは口説いたときと同じ確率) */
 window.mp2Rand=function(v){if(!mpTok()&&!MPT.mock&&!(typeof fbOn==='function'&&fbOn())){alertM('鍵がありません','⚙ 設定の「二人相撲の同期」でルーム鍵を入れるか、GitHub の鍵を読み込んでください。');return;}
  const T=['押','四','技'][Math.floor(Math.random()*3)];
  try{if(v==='realR'){const L=REALH.map(a=>a[0]);const n=L[Math.floor(Math.random()*L.length)];UI.mpNew=1;UI.start=null;UI.title=false;newGameReal(n,T);}
   else{const L=dokList().filter(x=>dokWs(x).length);if(!L.length){alertM('独立できる親方がいません','「独立して開始」から選んでください。');return;}const x=L[Math.floor(Math.random()*L.length)];
    const ws=dokWs(x).map(w=>w.n);const R=dokGo(x,ws);const go=(R.go&&R.go.length)?R.go:ws.slice(0,1);UI.mpNew=1;UI.start=null;UI.title=false;newGameDok(x.n,go,T);}
   save();UI.view='home';render();}catch(e){alertM('始められませんでした',String(e.message||e));}};
 window.mp2Step=function(key,d){const o=sbDef();o[key]=Math.max(key==='lim'?0:1,Math.min(40,(+o[key]||0)+d));render();};
 window.mp2Next=function(){const o=sbDef();const L=seq(o.k);const i=L.indexOf(UI.mp2s);UI.mp2s=L[i+1]||'go';render();};
 window.mp2Tab=function(t){UI.sgTab=t;render();};
 function opt(on,t,s,f){return '<button class="'+(on?'c3on1':'')+'" onclick="'+f+'"><b>'+E(t)+'</b><small>'+E(s)+'</small></button>';}
 function stepRow(key,val,lab){return '<div class="c3stp"><span>'+lab+'</span><i onclick="mp2Step(\''+key+'\',-1)">−</i><b>'+val+'</b><i onclick="mp2Step(\''+key+'\',1)">+</i><button onclick="mp2Next()">この年数で次へ</button></div>';}
 function body(){const o=sbDef();const st=UI.mp2s;
  if(!st){const hasH=!!localStorage.getItem('gsmMP'),gs=(typeof mpJ==='function'?mpJ(localStorage.getItem('gsmGuest')):{})||{};
   let h='<button class="c3b" onclick="topMode(null)"><b>← 戻る</b></button>';
   if(hasH)h+='<button onclick="mpHostCont()"><b>続きから(親)</b><small>前に親として始めた二人相撲</small></button>';
   if(gs.id)h+='<button onclick="mpGuestCont()"><b>続きから(子)</b><small>前に参加した二人相撲</small></button>';
   h+='<button onclick="mp2Go(\'k\')"><b>親になる</b><small>勝負の形を決めて、新しく始める</small></button>';
   h+='<button onclick="UI.mpJoin=1;MPL.st=\'idle\';render()"><b>子になる</b><small>親が作った勝負に参加する</small></button>';
   if(UI.mpJoin&&typeof mpListHTML==='function'){const l=mpListHTML();if(l)h+='<div class="c3list">'+l+'</div>';}
   return h;}
  const L=seq(o.k),n=L.indexOf(st)+1;const sm=sumLine(o,st);
  let h='<button class="c3b" onclick="mp2Back()"><b>← 戻る</b></button><div class="c3st"><span>親になる ・ '+n+'/'+L.length+' '+NM[st]+'</span>'+(sm?'<em>'+E(sm)+'</em>':'')+'</div>';
  if(st==='k')h+=[2,1,3,4].map(k=>opt(o.k===k,SBX[k].nm,SBX[k].one,'mp2Pick(\'k\','+k+')')).join('');
  else if(st==='y')h+=[5,10,20].map(y=>opt(o.y===y,y+' 年',y*6+' 場所','mp2Pick(\'y\','+y+')')).join('')+stepRow('y',o.y+' 年','自分で決める');
  else if(st==='g'){const D=SBG[o.g]||SBG.yok;const tab=UI.sgTab||D[1];
   h+='<div class="c3tabs">'+Object.keys(SBGG).map(t=>'<span class="'+(tab===t?'on':'')+'" onclick="mp2Tab(\''+t+'\')">'+SBGG[t][0]+'</span>').join('')+'</div>';
   h+=Object.keys(SBG).filter(k=>SBG[k][1]===tab).map(k=>opt(o.g===k,SBG[k][0],'目安 '+SBGG[tab][1]+'(推定)','mp2Pick(\'g\',\''+k+'\')')).join('');}
  else if(st==='lim')h+=[[0,'なし','どちらかが届くまで続く'],[5,'5 年','30 場所'],[10,'10 年','60 場所'],[20,'20 年','120 場所']].map(x=>opt((o.lim||0)===x[0],x[1],x[2],'mp2Pick(\'lim\','+x[0]+')')).join('')+stepRow('lim',o.lim?o.lim+' 年':'なし','自分で決める');
  else if(st==='c')h+=[['sc','新弟子力士','始めたあとに自分で口説いて入れた力士だけ。いちばん公平'],['ik','育てた力士だけ','始めたときに幕下以下の力士と、そのあと入った力士'],['all','全員','始めからいる関取・横綱も数える']].map(x=>opt(o.c===x[0],x[1],x[2],'mp2Pick(\'c\',\''+x[0]+'\')')).join('');
  else if(st==='mk')h+=opt(!o.mk,'点にしない','ごほうび(評判・後援会・ご祝儀)だけ','mp2Pick(\'mk\',0)')+opt(!!o.mk,'点にする','果たすと やさしい 1・ふつう 2・むずかしい 4 点(推定)','mp2Pick(\'mk\',1)');
  else if(st==='go')h+=opt(o.go!=='real','独立して開始','部屋付き親方が独立して新しい部屋を。子も独立して始めます','mp2Pick(\'go\',\'dok\')')+opt(0,'独立して開始(ランダム)','親方と内弟子をおまかせで決めて、すぐ始める','mp2Pick(\'go\',\'dokR\')')+opt(o.go==='real','既存の部屋','45 部屋から選ぶ','mp2Pick(\'go\',\'real\')')+opt(0,'既存の部屋(ランダム)','部屋をおまかせで決めて、すぐ始める','mp2Pick(\'go\',\'realR\')');
  return h;}
 function build(){const app=document.getElementById('app');if(!app||!(UI.title||!G)||UI.mode!=='two'||UI.start)return;const go=app.querySelector(':scope > .st-go2');if(!go)return;
  const key=go.querySelector('.mpkey');
  const side=document.createElement('div');side.className='c3side c3two';
  side.innerHTML='<div class="logo"><b>sumo</b><i>相撲部屋経営 × 力士育成</i></div><div class="c3l">'+body()+(key?'<div class="c3key">'+key.innerHTML+'</div>':'')+'<div class="c3sm"><button class="st-upd" onclick="topSettings()">⚙ 設定</button><button class="st-upd" onclick="checkUpd(1)">アプリを更新(v'+APPV+')</button></div></div>';
  app.querySelectorAll(':scope > .st-title,:scope > .st-tr').forEach(e=>e.remove());go.remove();app.appendChild(side);document.body.classList.add('c3on');}
 function safe(){try{build();}catch(e){try{console.error(e);}catch(_){}}}
 const R0=render;render=function(){const x=R0.apply(this,arguments);safe();return x;};
 const TM0=topMode;topMode=function(m){UI.mp2s=null;UI.mpJoin=0;return TM0.apply(this,arguments);};
 document.head.insertAdjacentHTML('beforeend','<style id="two424">.c3side .c3st{font-size:12px;color:#c8d3ea;margin:6px 0 4px;line-height:1.6}.c3side .c3st span{display:block;color:#f6d77a;font-size:14px;font-weight:700}.c3side .c3st em{font-style:normal}'+
  '.c3side .c3l>button.c3on1{background:rgba(63,111,184,.25);outline:1px solid #3f6fb8}.c3side .c3l>button.c3on1 b:after{content:" ✓";color:#f6d77a}'+
  '.c3side .c3stp{display:flex;align-items:center;gap:8px;border-top:1px solid rgba(220,230,255,.3);padding:10px 4px;font-size:13px;color:#c8d3ea;flex-wrap:wrap}.c3side .c3stp i{font-style:normal;cursor:pointer;border:1px solid #3f6fb8;background:rgb(18,32,58);color:#f6d77a;border-radius:6px;padding:2px 10px;font-size:16px}.c3side .c3stp b{color:#fff;font-size:16px;min-width:48px;text-align:center}.c3side .c3stp button{all:unset;cursor:pointer;border:1px solid #e7c165;color:#f6d77a;border-radius:14px;padding:4px 10px;font-size:12px}'+
  '.c3side .c3tabs{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 6px}.c3side .c3tabs span{cursor:pointer;border:1px solid #3f6fb8;border-radius:12px;padding:3px 10px;font-size:12px;color:#c8d3ea}.c3side .c3tabs span.on{background:rgb(18,32,58);color:#f6d77a}'+
  '.c3side .c3key{font-size:11px;color:#e8c46a;margin:6px 0;line-height:1.5}.c3side .c3key button{all:unset;cursor:pointer;text-decoration:underline}.c3side .c3list{margin:4px 0 8px;font-size:13px}.c3side.c3two{width:min(440px,44vw)}@media(max-width:700px){.c3side.c3two{width:100%}}</style>');
 /* 親が「独立して開始」で始めたしるし */
 const ND=newGameDok;newGameDok=function(){const x=ND.apply(this,arguments);try{if(G&&G.mp&&G.mp.sb)G.mp.sb.dok=1;}catch(e){}return x;};
 /* 子:親が独立して始めた勝負なら、部屋選びではなく独立の手順にする */
 function hostDok(){try{return !!(G&&G.mp&&G.mp.sb&&G.mp.sb.dok);}catch(e){return false;}}
 const GH=mpGuestHTML;mpGuestHTML=function(){if(hostDok()&&MPG.gh<0&&!MPG.dk&&!UI.mpDk){UI.mpDk=1;UI.dk=null;}
  let h=GH.apply(this,arguments);
  if(hostDok()&&UI.mpDk&&MPG.gh<0)h=h.replace('onclick="UI.mpDk=0;render()"','onclick="mpStop();UI.mpGuest=0;UI.mpDk=0;G=null;UI.title=true;UI.mode=\'two\';render()"');
  return h;};
})();
