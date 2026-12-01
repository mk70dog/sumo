<script>/* v281 二人相撲の勝負の形を増やす(ダルマさん「目標選択を増やす」「十両優勝 関取になる など比較的短年数で可能な目標も追加」
   「年数を設定できるようにする」「スカウトした力士だけにするも追加」→ 見本 sg3 →「3」。ごほうびは「後援会・タニマチのご祝儀」)。
   ・目標レースの目標を 16 に。むずかしさのタブ(すぐ届く/ふつう/むずかしい/とてもむずかしい)で選ぶ。目安の年数は推定。
   ・目標レースに期限(なし/1〜40 年)。期限までにどちらも届かなければ、目標に近いほうの勝ち。点数勝負の年数も 1〜40 年。
   ・点の数え方に「スカウトした力士だけ」(c='sc'):始めたときにいなかった力士(始めたあとに入門した力士)だけ。内弟子・移籍は数えない。
   ・場所ごとの目標を点にする(mk=1、点数勝負・部屋番付):果たすと やさしい 1・ふつう 2・むずかしい 4 点(推定)。
   ・ふたりの今場所の目標を部屋の画面と記録の勝負の欄に並べる(見本 sgm)。子も出来事の画面で目標を選べる(v90 の差分のしくみ)。 */
const SBG={nb1:['幕下に上げる','e','cnt','nb',1,'人'],luy:['幕下以下の各段で優勝','e','cnt','yl',1,'回'],nj1:['関取を出す(新十両)','e','cnt','nj',1,'人'],jk:['十両で勝ち越す','e','cnt','jk',1,'回'],
 yuj:['十両優勝','n','cnt','y1',1,'回'],nm1:['新入幕','n','cnt','nm',1,'人'],sk3:['関取を同時に 3 人','n','now','sk',3,'人'],sk5:['新十両を 5 人','n','cnt','nj',5,'人'],my3:['幕下優勝 3 回','n','cnt','ym',3,'回'],
 san:['三役を出す','h','lv',4],ss5:['三賞を 5 回','h','cnt','ss',5,'回'],ozk:['大関を出す','h','lv',5],yu1:['幕内優勝 1 回','h','cnt','y0',1,'回'],sk5n:['関取を同時に 5 人','h','now','sk',5,'人'],
 yok:['横綱を出す','x','lv',6],yu3:['幕内優勝 3 回','x','cnt','y0',3,'回']};
const SBGG={e:['すぐ届く','1〜3 年ほど'],n:['ふつう','3〜6 年ほど'],h:['むずかしい','6 年〜'],x:['とてもむずかしい','10 年〜']};
Object.keys(SBG).forEach(k=>{if(k!=='yok')SB_GOAL[k]=SBG[k][0];});
SBC_T.sc='スカウトした力士だけ';SBC_D.sc='始めたあとに自分で口説いて入れた力士だけを数えます。内弟子や、始めからいる力士は数えません。いちばん公平です。';
UI.mpSb=Object.assign({k:1,y:10,g:'yok',c:'ik',lim:0,mk:0},UI.mpSb||{});
const SBMK={e:1,n:2,h:4};
/* --- 数える力士 --- */
sbIkOn=function(sb){return !!(sb&&(sb.c==='ik'||sb.c==='sc')&&sb.st0);};
sbIk=function(sb,id){if(!sb||!sb.st0)return true;if(sb.c==='sc')return sb.st0[id]==null;if(sb.c==='ik'){const v=sb.st0[id];return v==null||v<=1;}return true;};
function sbSnap(){const o={};Object.values(G.R).forEach(r=>{if(r&&!r.ret)o[r.id]=rankLv(r);});return o;}
function sbSnapD(){const o={};Object.values(G.R).forEach(r=>{if(r&&!r.ret)o[r.id]=r.d;});return o;}
sbMake=function(){if(G&&G.mp&&G.mp.role==='host'&&!G.mp.sb){const o=UI.mpSb;G.mp.sb={k:o.k,y:o.y,g:o.g,c:o.k===4?'all':(o.c||'ik'),lim:o.k===2?(o.lim||0):0,mk:(o.k===1||o.k===3)&&o.mk?1:0};}};
{const i0=sbInit;sbInit=function(){const m=G&&G.mp,sb=m&&m.sb;const go=!!(sb&&m.role==='host'&&m.gh>0&&sb.b0==null);i0();
 if(go&&sb.b0!=null){const S=sbSnap();sb.lv0=S;sb.d0=sbSnapD();if(sb.c==='sc'&&!sb.st0)sb.st0=Object.assign({},S);sb.cn={a:{},g:{}};sb.cnB=G.bnum-1;sb.mx={a:0,g:0};sb.mkD={a:[],g:[]};save();}};}
function sbCnInit(sb){if(!sb.cn){sb.cn={a:{y0:(sb.yu||{}).a||0,nj:(sb.nj||{}).a||0},g:{y0:(sb.yu||{}).g||0,nj:(sb.nj||{}).g||0}};sb.cnB=G.phase==='post'?G.bnum:G.bnum-1;}
 if(!sb.mx)sb.mx={a:0,g:0};if(!sb.mkD)sb.mkD={a:[],g:[]};}
sbTitle=function(sb){if(!sb)return '';let t=sb.k===1?'点数勝負 '+sb.y+' 年':sb.k===2?'目標:'+(SB_GOAL[sb.g]||sb.g)+(sb.lim?'(期限 '+sb.lim+' 年)':''):SB_NAME[sb.k];
 if(sb.k!==4&&sb.c&&sb.c!=='all')t+='('+(sb.c==='sc'?'スカウトした力士':'育てた力士')+')';if(sb.mk&&(sb.k===1||sb.k===3))t+='+目標の点';return t;};
/* --- 場所ごとに数える(親の iPad。endBasho のいちばん外で) --- */
function sbCount(h,k){const sb=sbOf();const c=sb.cn[k];const add=(f,n)=>{if(n)c[f]=(c[f]||0)+n;};let sk=0;
 G.order.forEach(id=>{const r=G.R[id];if(!r||r.h!==h||!sbIk(sb,id))return;const H=r.hist||[];const x=H[H.length-1];if(!x||x.b!==G.bnum)return;const pre=H.slice(0,-1);const d0=sb.d0?sb.d0[id]:null;/* 始めたときの段より上に初めて上がったときだけ数える(実在の力士は始める前の記録が短いため) */
  if(x.d===2&&!pre.some(y=>y.d<=2)&&(d0==null||d0>2))add('nb',1);if(x.d===1&&!pre.some(y=>y.d<=1)&&(d0==null||d0>1))add('nj',1);if(x.d===0&&!pre.some(y=>y.d===0)&&(d0==null||d0>0))add('nm',1);
  if(x.d===1&&x.w>x.l+(x.ab||0))add('jk',1);if(!r.ret&&r.d<=1)sk++;});
 const L=G.last||{};const yu=(L.yu||[]).filter(y=>y.h===h&&sbIk(sb,y.id));
 add('y0',yu.filter(y=>y.d===0).length);add('y1',yu.filter(y=>y.d===1).length);add('ym',yu.filter(y=>y.d===2).length);add('yl',yu.filter(y=>y.d>=2).length);
 add('ss',(L.sansho||[]).filter(x=>x.h===h&&sbIk(sb,x.id)).length);sb.mx[k]=Math.max(sb.mx[k]||0,sk);}
function sbMkPts(h,k){const sb=sbOf();const H=((G.heya[h]||{}).mokH||[]).filter(x=>x.ok&&x.b>=sb.b0&&!sb.mkD[k].includes(x.b));let p=0;
 H.forEach(x=>{p+=SBMK[x.lv]||0;sb.mkD[k].push(x.b);});if(sb.mkD[k].length>12)sb.mkD[k]=sb.mkD[k].slice(-12);return p;}
function sbAfter(){const sb=sbOf();if(!sb||!G.mp||G.mp.role!=='host'||!(G.mp.gh>0)||sb.b0==null)return;const gh=G.mp.gh;sbCnInit(sb);
 const e=sb.log&&sb.log[sb.log.length-1];
 if(sb.cnB!==G.bnum&&e&&e.b===G.bnum){sb.cnB=G.bnum;sbCount(0,'a');sbCount(gh,'g');
  if(sb.mk&&(sb.k===1||sb.k===3)){const pa=sbMkPts(0,'a'),pg=sbMkPts(gh,'g');
   if(pa||pg){const o=e.a>e.g?'a':e.a<e.g?'g':'t';e.a+=pa;e.g+=pg;sb.ta+=pa;sb.tg+=pg;e.ca=sb.ta;e.cg=sb.tg;const nw=e.a>e.g?'a':e.a<e.g?'g':'t';if(o!==nw){sb.r1[o]--;sb.r1[nw]++;}
    if(pa)sb.ia=(sb.ia||[]).concat([['今場所の目標',1,pa]]);if(pg)sb.ig=(sb.ig||[]).concat([['今場所の目標',1,pg]]);}}}
 sbEval();}
{const ebX=endBasho;endBasho=function(){if(G)G._sbHold=1;let r;try{r=ebX.apply(this,arguments);}finally{if(G)delete G._sbHold;}try{sbAfter();}catch(e){try{sysLog('勝負の数え',e);}catch(x){}}return r;};}
/* --- 進み具合と判定 --- */
sbProg=function(h){const sb=sbOf(),k=h===0?'a':'g';const D=SBG[sb.g]||SBG.yok;sbCnInit(sb);
 if(D[2]==='lv'){const L=D[3];let lv=1,ok=false;Object.values(G.R).forEach(r=>{if(r.h!==h||r.ret||!sbIk(sb,r.id))return;let l=rankLv(r);
   const was=sb.lv0?sb.lv0[r.id]:(L===6&&(sb.y0||[]).includes(r.id)?6:null);if(was!=null&&was>=L)l=Math.min(l,L-1);if(l>=L)ok=true;lv=Math.max(lv,Math.min(l,L));});
  return {v:Math.round(SB_POS[lv-1]/SB_POS[L-1]*100),t:ok?SB_LV[L-1]+'に届いた':SB_LV[lv-1]+'まで',lv:lv,n:lv,ok:ok};}
 const n=D[2]==='now'?(sb.mx[k]||0):(sb.cn[k][D[3]]||0),m=D[4];
 return {v:Math.min(100,Math.round(n/m*100)),t:(D[2]==='now'?'いちばん多いとき ':'')+n+' / '+m+' '+D[5],lv:n,n:n,ok:n>=m};};
sbEval=function(){if(G&&G._sbHold)return;const sb=sbOf();if(!sb||sb.done||sb.b0==null||!G.mp||!(G.mp.gh>0))return;const gh=G.mp.gh;
 if(sb.k===1){if(sb.n>=sb.y*6){sb.res={a:sb.ta,g:sb.tg};sbDone(sb.ta>sb.tg?'a':sb.ta<sb.tg?'g':'t',sb.y+' 年('+sb.y*6+' 場所)が終わり、点数は '+sbNm(0)+' '+sb.ta+' 点・'+sbNm(gh)+' '+sb.tg+' 点でした。');}return;}
 if(sb.k!==2)return;const pa=sbProg(0),pg=sbProg(gh),t=SB_GOAL[sb.g]||sb.g;
 if(pa.ok&&pg.ok){const D=SBG[sb.g]||[];const w=D[2]!=='lv'&&pa.n!==pg.n?(pa.n>pg.n?'a':'g'):'t';sbDone(w,'ふたりが同じ場所で「'+t+'」に届きました。');return;}
 if(pa.ok){sbDone('a','先に「'+t+'」に届きました。');return;}if(pg.ok){sbDone('g','先に「'+t+'」に届きました。');return;}
 if(sb.lim>0&&sb.n>=sb.lim*6){const w=pa.v>pg.v?'a':pa.v<pg.v?'g':'t';sbDone(w,'期限の '+sb.lim+' 年('+sb.lim*6+' 場所)が来ました。どちらも「'+t+'」に届かず、'+(w==='t'?'近さも同じでした。':'目標により近かったほうを勝ちにします。'));}};
/* --- 始めるときの画面(見本 sg3) --- */
window.sbStep=function(k,d){const o=UI.mpSb;o[k]=Math.max(k==='lim'?0:1,Math.min(40,(+o[k]||0)+d));render();};
window.sgTab=function(g){UI.sgTab=g;render();};
sbPanel=function(){const o=UI.mpSb;if(!o.c)o.c='ik';const D=SBG[o.g]||SBG.yok;const tab=UI.sgTab||D[1];
 const pill=(on,t,f)=>'<button class="pc'+(on?' on':'')+'" onclick="'+f+'">'+(on?'✓ ':'')+t+'</button>';
 const stp=(k,v)=>'<span class="stp"><i onclick="sbStep(\''+k+'\',-1)">−</i><b>'+v+'</b><i onclick="sbStep(\''+k+'\',1)">+</i></span>';
 let h='<div class="sbpick sx1 sgx"><div class="hd"><span class="no">1</span>勝負の形を選ぶ<small>親が決めます。子の画面にも出ます</small></div>'+
 '<div class="tiles">'+[1,2,3,4].map(k=>'<button class="tile'+(o.k===k?' on':'')+'" onclick="sbSet(\'k\','+k+')"><i>'+SBX[k].ic+'</i><b>'+SBX[k].nm+'</b><small>'+SBX[k].one+'</small>'+(o.k===k?'<em>選択中</em>':'')+'</button>').join('')+'</div><div class="sumbox">';
 if(o.k===1)h+='<div class="hd2">選んだ形:<b>点数勝負</b></div><div class="row"><span class="lv">期間</span>'+[5,10,20].map(y=>pill(o.y===y,y+' 年','sbSet(\'y\','+y+')')).join('')+stp('y',o.y+' 年')+'</div><div class="sum">'+sbSum(o)+'</div>';
 else if(o.k===2){h+='<div class="hd2">目標を選ぶ<small style="font-size:12px;opacity:.7;margin-left:8px">目安の年数は推定です</small></div><div class="tabs">'+Object.keys(SBGG).map(g=>'<span class="'+(tab===g?'on':'')+'" onclick="sgTab(\''+g+'\')">'+SBGG[g][0]+'<br><small>'+SBGG[g][1]+'</small></span>').join('')+'</div>'+
  '<div class="sgg">'+Object.keys(SBG).filter(k=>SBG[k][1]===tab).map(k=>'<button class="sgcx'+(o.g===k?' on':'')+'" onclick="sbSet(\'g\',\''+k+'\')">'+(o.g===k?'✓ ':'')+SBG[k][0]+'<small>目安 '+SBGG[tab][1]+'</small></button>').join('')+'</div>'+
  '<div class="row" style="margin-top:10px"><span class="lv">期限</span>'+[[0,'なし'],[5,'5 年'],[10,'10 年'],[20,'20 年']].map(x=>pill((o.lim||0)===x[0],x[1],'sbSet(\'lim\','+x[0]+')')).join('')+stp('lim',o.lim?o.lim+' 年':'なし')+'</div>'+
  '<div class="sum">「'+esc(SBG[o.g]?SBG[o.g][0]:SB_GOAL[o.g])+'」に先に届いたほうが勝ち。'+(o.lim?'期限 '+o.lim+' 年('+o.lim*6+' 場所)。期限までにどちらも届かなければ、目標に近いほうの勝ち。':'期限なし。どちらかが届くまで続きます。')+(o.c==='sc'?'<br>スカウトした力士だけを数えるので、新弟子から育てる分、目安より長くかかります。':'')+'</div>';}
 else h+='<div class="hd2">選んだ形:<b>'+SBX[o.k].nm+'</b></div><div class="sum">'+sbSum(o)+'</div>';
 h+='</div>';
 if(o.k!==4){h+='<div class="sec">点の数え方</div><div class="cards">'+['ik','all','sc'].map(c=>'<button class="cd'+(o.c===c?' on':'')+'" onclick="sbSet(\'c\',\''+c+'\')"><b>'+(o.c===c?'◉ ':'○ ')+SBC_T[c]+'</b>'+SBC_D[c]+'</button>').join('')+'</div>';
  if(o.k===1||o.k===3)h+='<div class="sec">場所ごとの目標</div><div class="cards c2">'+[[0,'場所ごとの目標は点にしない','ごほうび(評判・後援会の会員・ご祝儀)だけ。今までどおり。'],[1,'場所ごとの目標も点にする','果たすと やさしい 1 点・ふつう 2 点・むずかしい 4 点(推定)。']].map(x=>'<button class="cd'+((o.mk?1:0)===x[0]?' on':'')+'" onclick="sbSet(\'mk\','+x[0]+')"><b>'+((o.mk?1:0)===x[0]?'◉ ':'○ ')+x[1]+'</b>'+x[2]+'</button>').join('')+'</div>';}
 return h+'<div class="hd" style="margin-top:12px"><span class="no">2</span>始め方を選ぶ<small>下のボタン</small></div></div>';};
/* --- 記録の勝負の欄:目標レースの帯(目標ごとの段) --- */
function sbK2Card(){const sb=sbOf();const gh=G.mp.gh,A=sbNm(0),B=sbNm(gh);const D=SBG[sb.g]||SBG.yok;const pa=sbProg(0),pg=sbProg(gh);let st=[];
 if(D[2]==='lv'){const L=D[3];for(let i=0;i<L;i++)st.push([SB_LV[i],Math.round(SB_POS[i]/SB_POS[L-1]*100)]);}else{const m=D[4];for(let i=1;i<=m;i++)st.push([String(i),Math.round(i/m*100)]);}
 const rm=sb.lim?sb.lim*6-sb.n:null;
 return '<div class="sbc"><h3>勝負(先に目標に届いたほうの勝ち)</h3>'+(sb.c?'<p class="mute" style="margin:-4px 0 8px">点の数え方:'+esc(SBC_T[sb.c]||'全員')+'</p>':'')+
  (sb.done?'<p class="lead2"><b>決着:'+(sb.done.w==='t'?'引き分け':esc(sb.done.w==='a'?A:B)+'部屋の勝ち')+'</b>('+bname(sb.done.b)+')<br><span class="mute">'+esc(sb.done.why)+' そのあとも続けられます。</span></p>':'')+
  '<p style="margin:0 0 4px"><b>目標:'+esc(SB_GOAL[sb.g]||sb.g)+'</b>'+(sb.lim?'(期限 '+sb.lim+' 年'+(rm!=null&&rm>0&&!sb.done?'・あと '+rm+' 場所':'')+')':'(期限なし)')+'</p>'+
  '<div class="sbp"><b style="color:#b5391f">'+esc(A)+'部屋(親)</b>:'+esc(pa.t)+sbTrk('','#b5391f',pa,st)+'</div><div style="height:6px"></div><div class="sbp"><b style="color:#3b7fc4">'+esc(B)+'部屋(子)</b>:'+esc(pg.t)+sbTrk('','#3b7fc4',pg,st)+'</div>'+
  '<p class="mute" style="margin:8px 0 0">「出す」は、始めたときにもうその地位にいた力士を数えません。新十両・新入幕は初めてその地位に上がった人を数えます。</p></div>';}
{const cdX=sbCard;sbCard=function(){let h=cdX();const sb=sbOf();try{
 if(sb&&sb.k===2&&G.mp&&G.mp.gh>0&&sb.b0!=null){const i=h.indexOf('<div class="sbc">');const mk='新十両は初めて関取になった人を数えます。</p></div>';const j=h.indexOf(mk);if(i>=0&&j>i)h=h.slice(0,i)+sbK2Card()+h.slice(j+mk.length);}
 const m=sbMokCard();if(m)h=m+h;}catch(e){try{sysLog('勝負の欄',e);}catch(x){}}return h;};}
/* --- ふたりの今場所の目標(見本 sgm) --- */
function sbMokNow(h,M){const g=M.opts[M.pick==null?0:M.pick];if(!g)return '';if(M.pick==null)return '選んでいるところ(選ばなければ初日の前に親方が 1 つ目に決めます)';
 if(M.done)return M.done>0?'果たしました ✓':'届きませんでした';const B=G.B;
 if(!B||G.phase!=='basho')return g.k==='up'?'番付発表で決まります':'場所が始まると、ここに進み具合が出ます';const r=g.rid!=null?G.R[g.rid]:null;const c=r&&B.rec[r.id];const dy=(B.day||0)+'日目';
 if(g.k==='kk1'||g.k==='yu')return c?'いま '+c.w+' 勝 '+(c.l+c.ab)+' 敗('+dy+')':'';
 if(g.k==='kkN'){const k=omKKR(h,B).k;return 'いま勝ち越しの形 '+k+' 人'+(k<g.n?'・あと '+(g.n-k)+' 人':'')+'('+dy+')';}
 if(g.k==='zero'){let n=0;G.order.forEach(id=>{const x=G.R[id];if(x.h===h&&!x.ret&&B.rec[id]&&B.rec[id].ab>0)n++;});return n?'休場 '+n+' 人('+dy+')':'いまのところ休場なし('+dy+')';}
 if(g.k==='up')return '番付発表で決まります';return '';}
function sbMokCard(){if(!G||!G.mp||!(G.mp.gh>0))return '';const sb=sbOf();const gh=G.mp.gh,me=UI.mpGuest?gh:0;
 const one=(h,col,lab)=>{const H=G.heya[h]||{};const M=H.mok;const g=M&&M.b===G.bnum?M.opts[M.pick==null?0:M.pick]:null;
  const L=(H.mokH||[]).filter(x=>!sb||x.b>=(sb.b0||0));const ok=L.filter(x=>x.ok).length;
  let body='<div class="mute" style="font-size:13px">今場所の目標はまだありません(番付発表のあとに出ます)。</div>';
  if(g){const sk=(H.mokS||0)+1;const W0=OMRW[g.lv]||OMRW.n,mul=omMul(g.lv,sk);const rep=Math.round(W0.rep*mul*10)/10,sup=Math.round(W0.sup*mul),mo=Math.round(W0.m*mul);
   body='<div style="font-size:15px;margin:4px 0">'+(M.pick==null?'<span class="mute">(候補)</span>':'')+esc(g.t)+'<span class="sgmlv '+g.lv+'">'+{e:'やさしい',n:'ふつう',h:'むずかしい'}[g.lv]+'</span></div>'+
    '<div class="mute" style="font-size:13px">'+esc(sbMokNow(h,M))+'</div><div style="font-size:13px">果たすと:評判 +'+rep+'・後援会 +'+sup+' 人・後援会とタニマチのご祝儀 '+mo+' 万円'+(sb&&sb.mk&&(sb.k===1||sb.k===3)?'・<b>'+(SBMK[g.lv]||0)+' 点</b>':'')+'</div>';}
  return '<div class="sgmb" style="border-color:'+col+'"><b style="color:'+col+'">'+esc(sbNm(h))+'部屋('+lab+(h===me?'・あなた':'')+')</b>'+body+'<div class="mute" style="font-size:12px;margin-top:4px">これまで '+L.length+' 回中 '+ok+' 回 果たした'+((H.mokS||0)>=2?'('+H.mokS+' 場所続けて)':'')+'</div></div>';};
 return '<div class="pn sgm"><h2>今場所の目標<span class="sub">'+bname(G.bnum)+'・ふたりの目標</span></h2><div class="sgmg">'+one(0,'#b5391f','親')+one(gh,'#3b7fc4','子')+'</div></div>';}
{const hm0=homeHTML;homeHTML=function(){let h=hm0();try{const c=sbMokCard();if(c){const o=oshiHTML();h=h.indexOf(o)===0?o+c+h.slice(o.length):c+h;}}catch(e){try{sysLog('ふたりの目標',e);}catch(x){}}return h;};}
document.head.insertAdjacentHTML('beforeend','<style id="sg284">.sgx .row{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:5px 0}.sgx .lv{min-width:60px;font-weight:bold;font-size:14px}'+
 '.sgx .pc{font-size:15px!important;padding:6px 13px!important}.sgx .stp{display:inline-flex;align-items:center;border:2px solid #8a7040;border-radius:20px;overflow:hidden;background:#fff;color:#1a140c}.sgx .stp b{padding:5px 14px;font:bold 16px sans-serif;min-width:52px;text-align:center}.sgx .stp i{font-style:normal;padding:5px 14px;background:#e9dcc0;font-weight:bold;font-size:18px;cursor:pointer;user-select:none}'+
 '.sgx .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.sgx .cards.c2{grid-template-columns:1fr 1fr}.sgx .cd{text-align:left;background:#2a2116;border:2px solid #6b5630;border-radius:10px;padding:8px 10px;color:#e9dcc0;font:13px/1.5 sans-serif;cursor:pointer}.sgx .cd b{display:block;font-size:15px;color:#ffe9a8}.sgx .cd.on{background:#f3e7c9;color:#1a140c;border-color:#ffd76a}.sgx .cd.on b{color:#7a1d10}'+
 '.sgx .sec{font:bold 15px sans-serif;color:#ffe9a8;margin:12px 0 6px}.sgx .hd2 small{font-weight:normal}'+
 '.sgx .tabs{display:flex;gap:4px;margin-bottom:8px}.sgx .tabs span{flex:1;text-align:center;padding:7px 4px;border-radius:8px 8px 0 0;background:#d9c9a0;font:bold 14px sans-serif;cursor:pointer;color:#1a140c}.sgx .tabs span small{font-weight:normal;font-size:11px}.sgx .tabs span.on{background:#7a1d10;color:#fff}'+
 '.sgx .sgg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.sgx .sgcx{text-align:left;border:2px solid #c9b48a;border-radius:10px;padding:8px;background:#fff;color:#1a140c;font:bold 14px sans-serif;cursor:pointer}.sgx .sgcx small{display:block;font-weight:normal;font-size:12px;opacity:.7}.sgx .sgcx.on{border-color:#7a1d10;background:#fbe9d8;box-shadow:0 0 0 2px #7a1d10}'+
 '@media(max-width:700px){.sgx .cards,.sgx .cards.c2{grid-template-columns:1fr}.sgx .sgg{grid-template-columns:1fr 1fr}.sgx .tabs span{font-size:12px}}'+
 '.sgmg{display:grid;grid-template-columns:1fr 1fr;gap:10px}.sgmb{border:2px solid;border-radius:8px;padding:8px 10px}.sgmlv{display:inline-block;color:#fff;border-radius:6px;padding:0 6px;margin-left:6px;font-size:12px;background:#c9a24a}.sgmlv.e{background:#7a9a5a}.sgmlv.h{background:#a0402a}@media(max-width:600px){.sgmg{grid-template-columns:1fr}}</style>');
</script>
