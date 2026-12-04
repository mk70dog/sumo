/* v365 新弟子集めの作り直し 第1弾(ダルマさん「新弟子スカウトはこのゲームの核。面白くリニューアル」→ 設計案 →「実施」→ 見本 scr1・scr2 → おすすめの組み合わせ〈名簿は scr1、話し合いと発表は scr2〉で「実施」)
 実際:相撲部屋の新弟子勧誘は数年先を見すえ、小・中学生のころから「将来はうちの部屋に」と声をかける(日刊ゲンダイ https://www.nikkan-gendai.com/articles/view/sports/337442 )。
 ・見守りの名簿 G.mimi(6 人まで):中学 1〜3 年・高校 1〜2 年の有望な子。場所ごとに 名簿に入れられる子 G.mimiOf が 35% で現れる(3 人まで、2 場所で消える)。
   人 m={id,p(候補と同じ形),gr(1〜6=中1〜高3),en(縁 0〜100),rv([{h,v}] ほかの部屋の縁),mom(母親の反対 0/1),sp(ほかの競技の誘い 0〜100),wants{self,dad,coach},hist[],act{}}
 ・毎場所:ほかの部屋の縁が少しずつ増え、こちらの縁は −1。15% で出来事(背が伸びる・大会で勝つ・ほかの競技の誘い・母親の反対・伸び悩み)。素質は年ごとに少しぶれる(当たり外れ)。
 ・縁を深める mmAct:相撲教室(10 万円・+7)、夏合宿(30 万円・+14・年 1 回)、親に会う(親方が 1 週留守・+11・母親の反対がやわらぐ)、年賀状・手紙(無料・+3・年 1 回)。それぞれ 1 場所に 1 回。
 ・卒業の年(中 3・高 3)の春場所の前に「話し合い」の出来事 mmTalk(縁 30 以上なら)。親方の約束(1 つ)で、本人・父・監督の気持ちを動かす。こちらと、ほかの部屋の縁で入門先が決まる。G.mmShow に入門会見を残して画面で出す。
 ・約束は覚えられる(r.yak)。「3 年で関取に」は期限までに関取になれなければ不満 +30・徳 −2、「けがをさせない稽古」は 2 年のうちに稽古でけがをすると不満 +20、「卒業まで待つ」は高校(大学)を出てから入門。
 数字はすべて推定。 */
const MM_W={self:['早く関取になりたい','強い先輩と稽古したい','有名な部屋に入りたい','地元の近くがいい','親方にあこがれている'],dad:['高校(大学)は出てほしい','けがが心配','お金のことが不安','しっかりした部屋に預けたい'],coach:['うちの OB がいる部屋なら','厳しく鍛えてくれる部屋に','すぐ試合に出られるところへ']};
const MM_LINE={'早く関取になりたい':'「早く関取になって、親を楽にさせたいんです」','強い先輩と稽古したい':'「強い先輩と毎日稽古がしたいです」','有名な部屋に入りたい':'「テレビでよく見る部屋に入りたいです」','地元の近くがいい':'「できれば、地元から近いところがいいです」','親方にあこがれている':'「親方の現役時代の相撲を、何度も見ました」',
 '高校(大学)は出てほしい':'「正直、学校は出てほしいんです」','けがが心配':'「体を壊さないか、それが心配で…」','お金のことが不安':'「うちは裕福ではないので、お金のことが…」','しっかりした部屋に預けたい':'「預ける以上、しっかりした部屋でないと」',
 'うちの OB がいる部屋なら':'「うちの OB がいる部屋なら、安心して送り出せるんですがね」','厳しく鍛えてくれる部屋に':'「甘やかさずに鍛えてくれるところがいい」','すぐ試合に出られるところへ':'「早く土俵に上げてやってほしい」'};
/* 約束:w=どの気持ちに効くか(合えば +28、合わなくても +8)、who=誰の気持ち */
const MM_PROM=[
 {k:'sek3',t:'「3 年で関取にする」',who:'self',w:['早く関取になりたい'],h:'本人は奮い立つ',ar:'本人↑'},
 {k:'wait',t:'「学校を出るまで待つ」',who:'dad',w:['高校(大学)は出てほしい'],h:'父は安心する。入門は先になる',ar:'父↑'},
 {k:'keiko',t:'「けがをさせない稽古を約束する」',who:'dad',w:['けがが心配','しっかりした部屋に預けたい'],h:'父は安心する。稽古でけがをさせると不満に',ar:'父↑'},
 {k:'kane',t:'「支度金をはずむ」',who:'dad',w:['お金のことが不安'],h:'家族は助かる。お金がかかり、徳は下がる',ar:'父↑ 徳↓'},
 {k:'senpai',t:'「うちには強い先輩がいる」',who:'self',w:['強い先輩と稽古したい','うちの OB がいる部屋なら'],h:'本当のことを伝える(約束ではない)',ar:'本人↑'},
 {k:'kibi',t:'「甘やかさずに鍛える」',who:'coach',w:['厳しく鍛えてくれる部屋に'],h:'監督は喜ぶ。約束ではない',ar:'監督↑'},
 {k:'none',t:'約束はしない',who:'',w:[],h:'正直だが、決め手に欠けるかも',ar:''}];
function mmSh(o){G.mmSt=G.mmSt||{};G.mmSt[o.res]=(G.mmSt[o.res]||0)+1;G.mmQ=G.mmQ||[];G.mmQ.push(o);if(G.mmQ.length>4)G.mmQ.shift();G.mmShow=o;}
function mmInit(){if(!G.mimi)G.mimi=[];if(!G.mimiOf)G.mimiOf=[];}
function mmGrName(g,m){if(m&&m.skip>G.bnum)return '大学生';return g<=3?'中学'+g+'年':'高校'+(g-3)+'年';}
function mmNew(){const g=wpick([[1,2],[2,3],[3,1],[4,2],[5,2]]);const reg=wpick([[0,14],[1,20],[2,16],[3,16],[4,10],[5,16]]);
 const p=mkProspect(reg,Math.random()<.35);const yrs=g<=3?3-g:6-g;p.kind=g<=3?'中学':'高校';p.age=12+g;p.r.age=p.age;
 const fh=p.r.ht;p.fh=fh;p.r.ht=Math.round(cl(fh-(g<=3?R(8,20):R(1,6)),150,200));const fw=p.r.w;p.fw=fw;p.r.w=Math.round(Math.max(55,fw-(g<=3?R(15,35):R(3,15))));
 viewPros(p,6);const rv=[];const pt=potOf(p.r);const nr=pt>=15?RI(1,3):pt>=12?RI(0,2):(Math.random()<.3?1:0);
 const L=(typeof openAI==='function'?openAI():[]).slice().sort((a,b)=>(G.heya[b].n?1:0)-(G.heya[a].n?1:0));
 for(let i=0;i<nr&&L.length;i++){const h=pick(L);if(!rv.some(x=>x.h===h))rv.push({h:h,v:RI(5,25)});}
 const w={self:pick(MM_W.self),dad:pick(MM_W.dad),coach:pick(MM_W.coach)};
 return {id:Math.random().toString(36).slice(2,8),p:p,gr:g,en:RI(0,8),rv:rv,mom:Math.random()<.2?1:0,sp:RI(0,20),wants:w,hist:[{b:G.bnum,t:'名簿に入れた('+mmGrName(g)+')'}],act:{},born:G.bnum,yrs:yrs};}
function mmAdd(id){mmInit();const o=G.mimiOf.find(x=>x.id===id);if(!o)return '';if(G.mimi.length>=6)return '名簿は 6 人までです。';G.mimiOf=G.mimiOf.filter(x=>x!==o);o.en+=3;G.mimi.push(o);return o.p.n+'を見守りの名簿に入れました。';}
function mmDrop(id){mmInit();G.mimi=G.mimi.filter(x=>x.id!==id);return '名簿から外しました。';}
const MM_ACT={kyo:{t:'相撲教室に誘う',c:10,v:7},gas:{t:'夏合宿に招く',c:30,v:14,y:1},oya:{t:'親に会いに行く',c:0,v:11,away:1},nen:{t:'年賀状・手紙',c:0,v:3,y:1}};
function mmAct(id,k){mmInit();const m=G.mimi.find(x=>x.id===id);const A=MM_ACT[k];if(!m||!A)return '';
 const yr=Math.floor((G.bnum-1)/6);if(A.y&&m.act[k+'Y']===yr)return 'これは年に 1 回までです。';if(m.act[k]===G.bnum)return 'この場所のうちは、もうしました。';
 if(G.money<A.c)return '資金が足りません。';G.money-=A.c;m.act[k]=G.bnum;if(A.y)m.act[k+'Y']=yr;
 let v=A.v*(m.mom&&k!=='oya'?.6:1);m.en=cl(m.en+v,0,100);m.sp=Math.max(0,m.sp-(k==='kyo'||k==='gas'?6:2));
 if(k==='oya'){G.awayN=(G.awayN||0)+1;if(m.mom&&Math.random()<.5){m.mom=0;m.hist.unshift({b:G.bnum,t:'親方が家を訪ね、母親の反対がやわらいだ'});}}
 m.hist.unshift({b:G.bnum,t:A.t});if(m.hist.length>12)m.hist.length=12;
 return A.t+':'+m.p.n+'との縁が深まりました。'+(k==='oya'?'(親方は 1 週、部屋を空けます)':'');}
/* 毎場所:名簿の子の変化 */
function mmBasho(){mmInit();
 G.mimiOf=G.mimiOf.filter(o=>G.bnum-o.born<2);if(G.mimiOf.length<3&&Math.random()<.35)G.mimiOf.push(mmNew());
  G.mimi.forEach(m=>{m.en=cl(m.en-1,0,100);const pt=potOf(m.p.r);m.rv.forEach(x=>{x.v=cl(x.v+R(0,pt>=15?6:3),0,100);});
  if(pt>=14.5&&m.rv.length<3&&Math.random()<.12){const L=(typeof openAI==='function'?openAI():[]);const h=L.length?pick(L):null;if(h!=null&&!m.rv.some(x=>x.h===h)){m.rv.push({h:h,v:RI(5,15)});m.hist.unshift({b:G.bnum,t:G.heya[h].n+'部屋の親方も見に来ているらしい'});}}
  if(Math.random()<.15){const x=Math.random();const r=m.p.r;
   if(x<.3){const d=RI(2,6);r.ht=Math.min(m.p.fh+4,r.ht+d);r.w+=RI(3,8);m.hist.unshift({b:G.bnum,t:'背が '+d+'cm 伸びた'});}
   else if(x<.5){r.room=(r.room||0)+R(.3,1.2);m.hist.unshift({b:G.bnum,t:'大会で勝ち進んだ。動きが見違えるようになった'});}
   else if(x<.68){m.sp=cl(m.sp+RI(15,30),0,100);m.hist.unshift({b:G.bnum,t:pick(['野球部','柔道部','ラグビー部','サッカー部'])+'から熱心に誘われている'});}
   else if(x<.8&&!m.mom){m.mom=1;m.hist.unshift({b:G.bnum,t:'母親が「相撲の世界は心配」と入門に反対している'});}
   else {r.room=Math.max(0,(r.room||0)-R(.3,1));m.hist.unshift({b:G.bnum,t:'最近は伸び悩んでいるようだ'});}
   if(m.hist.length>12)m.hist.length=12;}
  if(m.sp>=90&&Math.random()<.4){m.gone='ほかの競技に進んだ';}
 });
 G.mimi.filter(m=>m.gone).forEach(m=>addNews('見守りの名簿:'+m.p.n+'は'+m.gone+'ようです。'));G.mimi=G.mimi.filter(m=>!m.gone);
 }
/* 初場所のあと(卒業の年):話し合い・進級 */
function mmGrad(){mmInit();if((G.bnum-1)%6!==0)return;
 G.mimi.forEach(m=>{m.grad=((m.gr===3||m.gr===6)&&!(m.skip>G.bnum))?1:0;});
 G.mimi.filter(m=>m.grad).forEach(m=>{if(m.en>=30){if(!G.ev.some(e=>e.k==='mmTalk'&&e.mid===m.id))G.ev.push({k:'mmTalk',mid:m.id});}else mmDecide(m,null);});
 G.mimi.forEach(m=>{if(!m.grad&&m.gy!==G.bnum){m.gy=G.bnum;if(m.skip>G.bnum){m.p.age++;m.p.r.age++;return;}m.gr++;m.p.age++;m.p.r.age++;const r=m.p.r;r.ht=Math.min(m.p.fh,r.ht+RI(0,m.gr<=3?6:2));r.w=Math.min(m.p.fw+10,r.w+RI(4,12));m.p.kind=m.gr<=3?'中学':'高校';viewPros(m.p,6);}});}
/* 気持ち(0〜100)。pr=約束の k の配列(2 つまで) */
function mmPA(pr){if(pr==null)return [];return (Array.isArray(pr)?pr:[pr]).filter(k=>k&&k!=='none').slice(0,2);}
function mmSenpai(m){const o=own();return o.some(r=>r.d<=1)||o.some(r=>m.p.r.hs&&r.hs===m.p.r.hs);}
function mmFeel(m,pr){const L=mmPA(pr);const sp=mmSenpai(m);
 let self=30+m.en*.5+(G.rep-40)*.15,dad=25+m.en*.4-(m.mom?18:0)+((G.toku==null?50:G.toku)-50)*.15,coach=30+m.en*.35+(sp?10:0);
 const add=(who,v)=>{if(who==='self')self+=v;if(who==='dad')dad+=v;if(who==='coach')coach+=v;};
 L.forEach((k,i)=>{const P=MM_PROM.find(x=>x.k===k);if(!P||!P.who)return;const ok=P.w.indexOf(m.wants[P.who])>=0||(k==='senpai'&&P.w.indexOf(m.wants.coach)>=0);const v=(ok?28:8)*(i?0.6:1);
  if(k==='senpai'){if(!sp){self-=10;return;}add('self',v);if(m.wants.coach==='うちの OB がいる部屋なら')add('coach',15);return;}add(P.who,v);});
 return {self:Math.round(cl(self,0,100)),dad:Math.round(cl(dad,0,100)),coach:Math.round(cl(coach,0,100))};}
function mmMine(m,pr){const f=mmFeel(m,pr);return f.self*.5+f.dad*.3+f.coach*.2+(mmPA(pr).indexOf('kane')>=0?6:0);}
/* 入門先を決める(pr=約束、null なら話し合いなし) */
function mmDecide(m,pr){mmInit();G.mimi=G.mimi.filter(x=>x!==m);const L=mmPA(pr);
 if(L.indexOf('wait')>=0){if(m.gr===3)m.gr=4;else{m.skip=G.bnum+23;m.p.kind='大学';}m.waitB=1;m.en=cl(m.en+10,0,100);m.grad=0;G.mimi.push(m);m.hist.unshift({b:G.bnum,t:'「学校を出るまで待つ」と約束した'});
  mmSh({n:m.p.n,res:'wait',q:'「親方が待ってくれると言ってくれたので、まず学校を出ます。そのときはよろしくお願いします」',list:[]});return 'wait';}
 let mine=pr===null?m.en*.6:mmMine(m,pr);
 const rv=m.rv.map(x=>({h:x.h,s:x.v*.75+20+randn()*8})).sort((a,b)=>b.s-a.s);const best=rv[0];
 const ms=mine+randn()*7;const full=ownAll().length>=cap();const ng=prosOK(m.p);
 let win=null;if(!full&&!ng&&ms>=45&&(!best||ms>best.s))win='me';else if(best&&best.s>=35)win=best.h;
 const list=[{n:me().n,s:Math.round(ms),w:win==='me'}].concat(rv.map(x=>({n:G.heya[x.h].n,s:Math.round(x.s),w:win===x.h})));
 if(win==='me'){if(needTest(m.p)&&Math.random()>testP(m.p.r)){mmSh({n:m.p.n,res:'test',q:'「新弟子検査に通らず、悔しいです。体を作り直します」',list:list});addNews(m.p.n+'は入門を決めましたが、新弟子運動能力検査に合格できませんでした。');return 'test';}
  const r=mmJoin(m,L);const why=(m.hist.filter(x=>/親方|教室|合宿|手紙|年賀/.test(x.t)).length>=3?'何度も足を運んでくれた':'')+me().n+'親方';
  const P0=L.length?MM_PROM.find(x=>x.k===L[0]):null;
  const Q=P0?'「いろいろな部屋からお話をいただきました。最後は、'+why+'のところで強くなりたいと思いました。'+P0.t.replace(/[「」]/g,'')+'と言ってもらえたのも大きかったです」':'「'+why+'のところで、一から鍛えてもらいます」';
  mmSh({n:m.p.n,res:'me',q:Q,list:list,yak:(r.yaks||[]).map(y=>({t:y.t,until:y.until})),sn:r.n,fu:full?1:0});return 'me';}
 if(win!=null){const h=win;const r=m.p.r;r.h=h;r.n=shikona();r.join=G.bnum;r.kind=m.p.kind;G.R[r.id]=r;G.aiPend.push(r.id);
  mmSh({n:m.p.n,res:'lose',q:'「'+G.heya[h].n+'部屋の親方が、毎週のように来てくださったので」',list:list,to:G.heya[h].n,why:full?'部屋の定員がいっぱいで、受け入れられませんでした。':ng?ng:''});
  addNews('見守りの名簿:'+m.p.n+'は'+G.heya[h].n+'部屋への入門を決めました。四股名は「'+r.n+'」。');return 'lose';}
 if(m.gr===3){m.gr=4;m.grad=0;m.p.kind='高校';G.mimi.push(m);mmSh({n:m.p.n,res:'school',q:'「まずは高校で相撲を続けます」',list:list});return 'school';}
 mmSh({n:m.p.n,res:'none',q:'「大学に進むことにしました」',list:list});addNews('見守りの名簿:'+m.p.n+'は大学に進むことにしたようです。');return 'none';}
function mmJoin(m,L){const p=m.p;const r=p.r;if(p.ep==null)p.ep=potOf(r);r.pot0=potOf(r);r.ep0=p.ep;r.n=shikona(me().pre);r.h=ME();r.join=G.bnum;r.kn=Math.min(70,30+Math.round(m.en/4));r.kind=p.kind;r.tsuke=null;r.kyo=3;r.menu='基';r.it=1;r.real=p.n;r.mimi=1;
 r.tr=cl(55+m.en*.3,0,100);r.yaks=[];
 L.forEach(k=>{if(k==='sek3'||k==='keiko'){const P=MM_PROM.find(x=>x.k===k);r.yaks.push({k:k,t:P.t,from:G.bnum,until:G.bnum+(k==='sek3'?18:12),who:P.who});}});
 if(L.indexOf('kane')>=0){G.money-=60;if(typeof tkToku==='function')tkToku(-1);}
 G.R[r.id]=r;G.pend.push(r.id);
 if(typeof tkAyu==='function'&&L.length){const a=tkAyu(p.n+'を'+L.map(k=>MM_PROM.find(x=>x.k===k).t).join('・')+'と口説いて入門させる');r.yakT=a&&a.t;}
 addNews(r.home+'出身の'+p.kind+'生(見守りの名簿)'+p.n+'が入門を決めました。四股名は「'+r.n+'」。');return r;}
/* 約束を守れたか(毎場所) */
function mmYak(){own().concat(G.pend.map(i=>G.R[i]).filter(Boolean)).forEach(r=>{(r.yaks||[]).forEach(y=>{if(y.done)return;
  if(y.k==='sek3'){if(r.d<=1){y.done=1;trAdd(r,8,'「3 年で関取に」の約束を果たしてもらった');mmAyuRes(r,'約束どおり関取になった。「親方の言葉を信じてよかった」','good');}
   else if(G.bnum>=y.until){y.done=1;if(typeof fuAdd==='function')fuAdd(r,30,'「3 年で関取に」という約束が守られなかった');if(typeof tkToku==='function')tkToku(-2);trAdd(r,-6,'約束が守られなかった');mmAyuRes(r,'期限までに関取になれなかった。本人も家族も「話が違う」と感じている','bad');}}
  if(y.k==='keiko'&&G.bnum>=y.until){y.done=1;mmAyuRes(r,'けがなく 2 年を過ごし、家族は安心している','good');}});});}
function mmAyuRes(r,t,c){if(G.ayu){const a=G.ayu.find(x=>x.t===r.yakT);if(a&&a.r)a.r.push({b:G.bnum,t:r.n+':'+t,c:c});}addNews('約束:'+r.n+'…'+t);}
const _mmInj=injure;
injure=function(r,src){const v=_mmInj.apply(this,arguments);try{const y=r&&r.h===ME()&&(r.yaks||[]).find(y=>y.k==='keiko'&&!y.done);if(y&&/稽古/.test(src||'')){y.done=1;if(typeof fuAdd==='function')fuAdd(r,20,'「けがをさせない」と約束されたのに、稽古でけがをした');if(typeof tkToku==='function')tkToku(-1);mmAyuRes(r,'稽古でけがをしてしまった。家族は「約束が違う」と言っている','bad');}}catch(e){}return v;};
EVT.mmTalk={t:'入門先の話し合い',
 d:e=>{const m=(G.mimi||[]).find(x=>x.id===e.mid);if(!m)return '話し合いの相手がいません。';return m.p.n+'('+mmGrName(m.gr)+'・'+m.p.r.home+')の家で、本人・父・監督と話し合いをしました。父'+(MM_LINE[m.wants.dad]||'')+' 本人'+(MM_LINE[m.wants.self]||'')+' 監督'+(MM_LINE[m.wants.coach]||'')+(m.mom?' 母親は、まだ不安そうな顔をしています。':'')+(m.rv.length?'(ほかに '+m.rv.map(x=>G.heya[x.h].n).join('・')+' 部屋も声をかけています)':'');},
 c:e=>MM_PROM.map(x=>x.t),
 ap:(e,i)=>mmTalkMsg(e,Array.isArray(i)?i:[(MM_PROM[i]||MM_PROM[MM_PROM.length-1]).k])};
function mmTalkMsg(e,ks){const m=(G.mimi||[]).find(x=>x.id===e.mid);if(!m)return '';const r=mmDecide(m,ks);
 return {me:m.p.n+'は'+me().n+'部屋への入門を決めました。',lose:m.p.n+'は'+(G.mmShow&&G.mmShow.to||'ほかの')+'部屋を選びました。',wait:m.p.n+'は学校を出てから入門することになりました。',school:m.p.n+'は高校に進みます。',none:m.p.n+'は大学に進むようです。',test:m.p.n+'は新弟子検査に通りませんでした。'}[r]||'';}
/* 場所ごとに回す */
const _mmNext=nextCycle;
nextCycle=function(){const v=_mmNext.apply(this,arguments);if(v===false)return v;try{mmBasho();mmYak();}catch(err){}return v;};
const _mmGen=genEvents;
genEvents=function(){const v=_mmGen.apply(this,arguments);try{mmGrad();G.ev.forEach(e=>{if(!e.id)e.id=Math.random().toString(36).slice(2,8);});}catch(err){}return v;};
