/* v470 設定の効き目テスト(ページの中で動かす)。
   同じ保存データ・同じ乱数から「設定 A」と「設定 B」で同じ週数を進め、決めた数字の差が仕様どおりの向きかを見る。
   期待 '+' = B のほうが大きい、'-' = B のほうが小さい。 */
(function(){
const FX=window.FX={};
function seed(s){let x=(s>>>0)||1;Math.random=()=>{x=(x*1103515245+12345)%2147483648;return x/2147483648;};}
const sumA=r=>Object.values(r.a).reduce((a,b)=>a+b,0);
FX.prep=function(){/* 稽古の 3 週目から(初場所前の 1〜2 週は関取が冬巡業) */
 localStorage.clear();newGameReal('桐山');UI.title=0;try{closeM()}catch(e){}
 G.ev=[];doWeek();G.ev=[];doWeek();G.ev=[];
 G.kAuto=false;own().forEach(r=>{r.kMan=1;r.inj=null;r.menu='申';r.it=1;r.pm='昼';r.sh='普';r.fat=40;r.cond=50;r.mor=60;r.tr=55;r.fu=0;});
 G.chk=null;G.meSel={auto:0,ids:[]};G.kpol='nin';G.con={};G.kDays=6;
 FX.snap=JSON.stringify(G);
 let n=0;while(G.phase==='train'&&n++<10){G.ev=[];doWeek();}G.ev=[];FX.snapB=JSON.stringify(G);G=JSON.parse(FX.snap);};
FX.T=()=>own().filter(r=>r.d>=2&&!G.pend.includes(r.id));
const M={
 abil:T=>T.reduce((a,r)=>a+sumA(r),0)/T.length,
 fat:T=>T.reduce((a,r)=>a+r.fat,0)/T.length,
 cond:T=>T.reduce((a,r)=>a+r.cond,0)/T.length,
 mor:T=>T.reduce((a,r)=>a+r.mor,0)/T.length,
 w:T=>T.reduce((a,r)=>a+r.w,0)/T.length,
 lean:T=>T.reduce((a,r)=>a+(r.lean||0),0)/T.length,
 bf:T=>T.reduce((a,r)=>a+(r.bf||0),0)/T.length*100,
 kn:T=>T.reduce((a,r)=>a+(r.kn||0),0)/T.length,
 tkv:T=>T.reduce((a,r)=>a+tkOf(r).v,0)/T.length,
 tkv2:T=>T.reduce((a,r)=>a+(tkOf(r).v2||0),0)/T.length,
 injN:T=>T.filter(r=>r.inj).length,
 injWk:T=>T.reduce((a,r)=>a+(r.inj?r.inj.wk:0),0),
};
FX.ab=function(k){return T=>T.reduce((a,r)=>a+r.a[k],0)/T.length;};
/* 1 本の腕 */
FX.arm=function(t,arm,sd){G=JSON.parse(t.snap==='B'?FX.snapB:FX.snap);seed(sd);
 const o0={inj:window.injProne};if(t.injX)window.injProne=()=>t.injX;
 try{(t.base||(()=>{}))();arm();const T=(t.tg||FX.T)();const m=typeof t.m==='string'?(M[t.m]||FX.ab(t.m)):t.m;const ids=T.map(r=>r.id);
  const v0=m(T);if(t.go)t.go(T);else for(let i=0;i<(t.wk==null?4:t.wk);i++){G.ev=[];if(G.phase!=='train')break;doWeek();}
  const T2=t.raw?T:ids.map(id=>G.R[id]).filter(r=>r&&!r.ret);return t.abs?m(T2):m(T2)-v0;}
 finally{window.injProne=o0.inj;}};
FX.run=function(t,seeds){let a=0,b=0;seeds.forEach(s=>{a+=FX.arm(t,t.A,s);b+=FX.arm(t,t.B,s);});a/=seeds.length;b/=seeds.length;
 const d=b-a,sc=Math.max(Math.abs(a),Math.abs(b),1e-9);const rel=d/sc;const tol=t.tol!=null?t.tol:.01;
 let ok;if(t.e==='+')ok=rel>tol;else if(t.e==='-')ok=rel<-tol;else if(t.e==='≠')ok=Math.abs(rel)>tol;else ok=Math.abs(rel)<=tol;
 return {id:t.id,a:+a.toFixed(3),b:+b.toFixed(3),d:+d.toFixed(3),rel:+(rel*100).toFixed(1),ok};};
const allT=f=>()=>FX.T().forEach(f);
const one=()=>[FX.T()[0]];
FX.tests=[
/* --- 稽古の伸び(平均の能力の合計の増え方、幕下以下・けがなし・4 週) --- */
{id:'G01',c:'稽古の伸び',n:'強さ 軽め → ふつう',m:'abil',e:'+',A:allT(r=>r.it=0),B:allT(r=>r.it=1)},
{id:'G02',c:'稽古の伸び',n:'強さ ふつう → 強め',m:'abil',e:'+',A:allT(r=>r.it=1),B:allT(r=>r.it=2)},
{id:'G03',sd:[11,22,33,44,55,66,77,88],wk:2,c:'稽古の伸び',n:'強さ 強め → 猛稽古(2 週)',m:'abil',e:'+',A:allT(r=>r.it=2),B:allT(r=>r.it=3)},
{id:'G04',c:'稽古の伸び',n:'稽古日数 週 4 日 → 週 6 日',m:'abil',e:'+',A:()=>G.kDays=4,B:()=>G.kDays=6},
{id:'G05',c:'稽古の伸び',n:'休養 → 申し合い',m:'abil',e:'+',A:allT(r=>r.menu='休'),B:allT(r=>r.menu='申')},
{id:'G06',c:'稽古の伸び',n:'研究 → 申し合い',m:'abil',e:'+',A:allT(r=>r.menu='研'),B:allT(r=>r.menu='申')},
{id:'G07',c:'稽古の伸び',n:'申し合い → 基礎だけ:柔らかさ(flx)',m:'flx',e:'+',A:allT(r=>r.menu='申'),B:allT(r=>r.menu='基')},
{id:'G08',c:'稽古の伸び',n:'基礎だけ → 申し合い:立ち合い(tac)',m:'tac',e:'+',A:allT(r=>r.menu='基'),B:allT(r=>r.menu='申')},
{id:'G09',c:'稽古の伸び',n:'申し合い → ぶつかり:持久力(end)',m:'end',e:'+',A:allT(r=>r.menu='申'),B:allT(r=>r.menu='ぶ')},
{id:'G10',c:'稽古の伸び',n:'申し合い → 三番稽古:右差し(mig)',m:'mig',e:'+',A:allT(r=>r.menu='申'),B:allT(r=>r.menu='三')},
{id:'G11',sd:[11,22,33,44,55,66,77,88],c:'稽古の伸び',n:'申し合い → 出稽古(関取・幕下):伸び',tg:()=>own().filter(r=>r.d<=2),m:'abil',e:'+',A:()=>own().filter(r=>r.d<=2).forEach(r=>r.menu='申'),B:()=>own().filter(r=>r.d<=2).forEach(r=>r.menu='出')},
{id:'G12',c:'稽古の伸び',n:'指導 ふつう → 厳しく',m:'abil',e:'+',A:allT(r=>r.sh='普'),B:allT(r=>r.sh='厳')},
{id:'G13',c:'稽古の伸び',n:'信頼 50 → 75',m:'abil',e:'+',A:allT(r=>r.tr=50),B:allT(r=>r.tr=75)},
{id:'G14',c:'稽古の伸び',n:'不満 0 → 80',m:'abil',e:'-',A:allT(r=>r.fu=0),B:allT(r=>r.fu=80)},
{id:'G15',c:'稽古の伸び',n:'親方が見る弟子に選ぶ',tg:one,m:'abil',e:'+',A:()=>{G.meSel={auto:0,ids:FX.T().slice(1,4).map(r=>r.id)};},B:()=>{G.meSel={auto:0,ids:[FX.T()[0].id]};}},
{id:'G16',c:'稽古の伸び',n:'稽古場 段階 1 → 4',m:'abil',e:'+',A:()=>G.fac.keiko=1,B:()=>G.fac.keiko=4},
{id:'G17',c:'稽古の伸び',n:'研究の方針 映像研究 → 稽古優先(kpol)',m:'abil',e:'+',A:()=>G.kpol='eizo',B:()=>G.kpol='kei'},
{id:'G18',c:'稽古の伸び',n:'ちゃんこ番にする',tg:one,m:'abil',e:'-',A:()=>{G.chk=FX.T()[1].id;},B:()=>{G.chk=FX.T()[0].id;}},
{id:'G19',c:'稽古の伸び',n:'部屋付き親方 0 人 → いまの人数',m:'abil',e:'+',A:()=>{G.staff=G.staff.filter(s=>s.role!=='co');},B:()=>{}},
{id:'G20',c:'稽古の伸び',n:'師匠の稽古の型 理論派 → 猛稽古派',m:'abil',e:'+',base:()=>{G.staff=G.staff.filter(s=>s.role!=='co');},A:()=>{const H=G.heya[ME()];H.kc='riro';H.kcO=H.o;H.kcSet=1;},B:()=>{const H=G.heya[ME()];H.kc='mou';H.kcO=H.o;H.kcSet=1;}},
{id:'G21',tol:.002,c:'稽古の伸び',n:'一門の連合稽古 出ない → 出る(5 週目)',tg:()=>own().filter(r=>r.d<=2),m:'abil',e:'+',A:()=>{G.rengoOff=true;},B:()=>{G.rengoOff=false;}},
/* --- 型 --- */
{id:'T01',c:'型',n:'稽古で型の完成度が伸びる(4 週。v469 で直した)',tg:()=>FX.T().filter(r=>tkOf(r).v<80),m:'tkv',e:'+',A:allT(r=>r.menu='休'),B:allT(r=>r.menu='申')},
{id:'T02',c:'型',n:'二つ目の型が伸びる(器用・完成の力士)',tg:()=>own().filter(r=>tkKy(r)!=='ip'&&tkOf(r).v>=90),m:'tkv2',e:'+',A:()=>{own().forEach(r=>{const t=tkOf(r);t.md=null;});},B:()=>{own().forEach(r=>{const t=tkOf(r);if(tkKy(r)!=='ip'&&t.v>=90){r.tkP=t.p;t.md='k2';t.p2=Object.keys(TKPN).find(p=>p!==t.p);t.v2=40;}});}},
{id:'T03',c:'型',n:'極めると 100 を超える',tg:()=>own().filter(r=>tkOf(r).v>=100),m:'tkv',e:'+',A:()=>{own().forEach(r=>{r.tkP=tkOf(r).p;tkOf(r).md=null;});},B:()=>{own().forEach(r=>{r.tkP=tkOf(r).p;tkOf(r).md='kw';});}},
{id:'T04',c:'型',n:'取組の上乗せ:完成度 40 → 100(自分の形)',abs:1,wk:0,m:T=>{const r=T[0];return tkB(r,'Y',r.tk.p==='R'?'右':'左');},e:'+',tg:()=>own().filter(r=>/[RL]/.test(tkOf(r).p)).slice(0,1),A:()=>{own().forEach(r=>{tkOf(r).v=40;});},B:()=>{own().forEach(r=>{tkOf(r).v=100;});}},
{id:'T05',c:'型',n:'取組の上乗せ:達人 120(自分の形でないとき)',abs:1,wk:0,m:T=>tkB(T[0],'O','左'),e:'+',tg:()=>own().filter(r=>/[RL]/.test(tkOf(r).p)).slice(0,1),A:()=>{own().forEach(r=>{tkOf(r).v=100;tkOf(r).md='kw';});},B:()=>{own().forEach(r=>{tkOf(r).v=120;tkOf(r).md='kw';});}},
/* --- 体 --- */
{id:'B01',c:'体',n:'体重の計画 減量 → 増量',m:'w',e:'+',A:allT(r=>r.wplan=0),B:allT(r=>r.wplan=2)},
{id:'B02',c:'体',n:'ちゃんこの量 少なめ → 多め',m:'w',e:'+',A:()=>{G.meal=Object.assign({},G.meal,{a:0});},B:()=>{G.meal=Object.assign({},G.meal,{a:2});}},
{id:'B03',c:'体',n:'午後 昼寝 → 自由時間:疲れ',m:'fat',e:'+',A:allT(r=>r.pm='昼'),B:allT(r=>r.pm='自')},
{id:'B04',c:'体',n:'午後 昼寝 → 筋トレ:筋肉量',m:'lean',e:'+',A:allT(r=>r.pm='昼'),B:allT(r=>r.pm='筋')},
{id:'B05',c:'体',n:'筋トレにジム契約:筋肉量',m:'lean',e:'+',base:allT(r=>r.pm='筋'),A:()=>{G.con={};},B:()=>{G.con={gym:1};}},
{id:'B06',c:'体',n:'寝具・酸素カプセルの契約:疲れ',m:'fat',e:'-',A:()=>{G.con={};},B:()=>{G.con={bed:1,o2:1};}},
{id:'B07',c:'体',n:'ちゃんこ ソップ → ちり:体脂肪率',m:'bf',e:'-',A:()=>{G.meal=Object.assign({},G.meal,{k:'ソップ'});},B:()=>{G.meal=Object.assign({},G.meal,{k:'ちり'});}},
{id:'B08',c:'体',n:'食堂 段階 1 → 4:疲れ',m:'fat',e:'-',A:()=>G.fac.shoku=1,B:()=>G.fac.shoku=4},
{id:'B09',c:'体',n:'稽古日数 週 6 日 → 週 4 日:疲れ',m:'fat',e:'-',A:()=>G.kDays=6,B:()=>G.kDays=4},
{id:'B10',c:'体',n:'強さ ふつう → 猛稽古:疲れ',m:'fat',e:'+',A:allT(r=>r.it=1),B:allT(r=>r.it=3)},
/* --- けが(けがのしやすさを 40 倍にして数を比べる) --- */
{id:'I01',c:'けが',n:'強さ 軽め → 猛稽古',injX:8,sd:[11,22,33,44,55,66,77,88],m:'injN',e:'+',A:allT(r=>r.it=0),B:allT(r=>r.it=3)},
{id:'I02',c:'けが',n:'稽古日数 週 4 日 → 週 6 日',injX:8,sd:[11,22,33,44,55,66,77,88],m:'injN',e:'+',A:()=>G.kDays=4,B:()=>G.kDays=6},
{id:'I03',c:'けが',n:'基礎だけ → 申し合い',injX:8,sd:[11,22,33,44,55,66,77,88],m:'injN',e:'+',A:allT(r=>r.menu='基'),B:allT(r=>r.menu='申')},
{id:'I04',c:'けが',n:'医務室 段階 1 → 4',injX:8,sd:[11,22,33,44,55,66,77,88],m:'injN',e:'-',A:()=>G.fac.iryo=1,B:()=>G.fac.iryo=4},
{id:'I05',c:'けが',n:'師匠の稽古の型 理論派 → 猛稽古派',injX:8,sd:[11,22,33,44,55,66,77,88],m:'injN',e:'+',base:()=>{G.staff=G.staff.filter(s=>s.role!=='co');},A:()=>{const H=G.heya[ME()];H.kc='riro';H.kcO=H.o;H.kcSet=1;},B:()=>{const H=G.heya[ME()];H.kc='mou';H.kcO=H.o;H.kcSet=1;}},
/* --- けがの治り(全員に軽いけが 6 週をつけて、残りの週の合計) --- */
{id:'H01',c:'けがの治り',n:'午後 昼寝 → 治療',m:'injWk',e:'-',base:allT(r=>{r.inj={p:PARTS[0],s:1,wk:6};}),A:allT(r=>r.pm='昼'),B:allT(r=>r.pm='治')},
{id:'H02',c:'けがの治り',n:'治療に治療院の契約',m:'injWk',e:'-',base:allT(r=>{r.inj={p:PARTS[0],s:1,wk:6};r.pm='治';}),A:()=>{G.con={};},B:()=>{G.con={clinic:1};}},
{id:'H03',c:'けがの治り',n:'医務室 段階 1 → 4',m:'injWk',e:'-',base:allT(r=>{r.inj={p:PARTS[0],s:1,wk:6};}),A:()=>G.fac.iryo=1,B:()=>G.fac.iryo=4},
{id:'H04',c:'けがの治り',n:'かかりつけ医の契約',m:'injWk',e:'-',base:allT(r=>{r.inj={p:PARTS[0],s:1,wk:6};}),A:()=>{G.con={};},B:()=>{G.con={doc:1};}},
{id:'H05',c:'けがの治り',n:'稽古 → 休養',m:'injWk',e:'-',base:allT(r=>{r.inj={p:PARTS[0],s:1,wk:6};}),A:allT(r=>r.menu='基'),B:allT(r=>r.menu='休')},
/* --- 気力・調子・見極め --- */
{id:'M01',c:'気力',n:'強さ ふつう → 猛稽古',m:'mor',e:'-',A:allT(r=>r.it=1),B:allT(r=>r.it=3)},
{id:'M02',c:'気力',n:'午後 昼寝 → 自由時間',m:'mor',e:'+',A:allT(r=>r.pm='昼'),B:allT(r=>r.pm='自')},
{id:'M03',c:'気力',n:'申し合い → 休養',m:'mor',e:'+',A:allT(r=>r.menu='申'),B:allT(r=>r.menu='休')},
{id:'C01',c:'調子',n:'基礎だけ → 申し合い',m:'cond',e:'+',A:allT(r=>r.menu='基'),B:allT(r=>r.menu='申')},
{id:'K01',c:'見極め',n:'申し合い → 研究',m:'kn',e:'+',base:allT(r=>r.kn=20),A:allT(r=>r.menu='申'),B:allT(r=>r.menu='研')},
{id:'K02',c:'お金',n:'申し合い → 出稽古:費用(場所後に払う出稽古の回数 G.acc.dek)',m:T=>G.acc.dek||0,e:'+',tg:()=>own().filter(r=>r.d<=2),A:()=>own().filter(r=>r.d<=2).forEach(r=>r.menu='申'),B:()=>own().filter(r=>r.d<=2).forEach(r=>r.menu='出')},
];
/* ===== 第 2 段(本場所・経営・新弟子・育成の設計・付け人・週の予定) ===== */
const sek1=()=>own().filter(r=>r.d<=1&&!r.inj).sort((a,b)=>a.pos-b.pos)[0];
function foe(r){const L=G.order.map(id=>G.R[id]).filter(x=>x&&!x.ret&&x.h!==ME()&&x.d===r.d&&!x.inj);L.sort((a,b)=>Math.abs(ovr(a)-ovr(r))-Math.abs(ovr(b)-ovr(r)));return L[0];}
function winRate(A,ta,ota,n){const B=foe(A);let w=0;A.tac={ta:ta,kumi:'任'};B.tac={ta:ota||'真',kumi:'任'};for(let i=0;i<n;i++){const f=fight(A,B,{});if(f&&f.w&&f.w.id===A.id)w++;A.fat=40;B.fat=40;}return w/n;}
const bashoAll=()=>{let k=0;while(G.phase==='basho'&&k++<40)advanceDay();};
const cycle=()=>{let k=0;while(G.phase==='train'&&k++<10){G.ev=[];doWeek();}bashoAll();G.ev=[];if(!nextCycle()){G.ev=[];nextCycle();}};
const hp=()=>{if(!FX._hp){const L=G.pros.slice().sort((a,b)=>offerP(a,1)-offerP(b,1));FX._hp=(L.find(p=>offerP(p,1)>.2&&offerP(p,1)<.7)||L[Math.floor(L.length/2)]).cid;}return G.pros.find(x=>x.cid===FX._hp);};
const sch=()=>{const p=G.pros.find(x=>x.sch);return p;};
FX.tests.push(
{id:'S01',c:'本場所の作戦',n:'立ち合い 真っ向 → 張り差し(勝率、同じくらいの相手に 300 番)',snap:'B',abs:1,wk:0,tg:()=>[sek1()],m:T=>winRate(T[0],FX._ta,null,300),e:'≠',A:()=>{FX._ta='真';},B:()=>{FX._ta='張';}},
{id:'S02',c:'本場所の作戦',n:'立ち合い 真っ向 → 変化(勝率)',snap:'B',abs:1,wk:0,tg:()=>[sek1()],m:T=>winRate(T[0],FX._ta,null,300),e:'≠',A:()=>{FX._ta='真';},B:()=>{FX._ta='変';}},
{id:'S03',c:'本場所の作戦',n:'立ち合いの強さ taMod:真っ向 → 受ける(相手は真っ向)',abs:1,wk:0,tg:()=>[sek1()],m:T=>taMod(T[0],{ta:FX._ta},{ta:'真'}),e:'-',A:()=>{FX._ta='真';},B:()=>{FX._ta='受';}},
{id:'S04',c:'本場所の作戦',n:'研究の方針 稽古優先 → 映像研究:取組前の上乗せ kenB',abs:1,wk:0,tg:()=>[sek1()],m:T=>kenB(T[0]),e:'+',A:()=>{G.kpol='kei';},B:()=>{G.kpol='eizo';}},
{id:'S05',c:'場所中の朝稽古',n:'朝稽古 しっかり → 休む:疲れ(5 日)',snap:'B',m:'fat',tg:()=>own().filter(r=>r.d<=1),go:()=>{for(let i=0;i<5;i++)advanceDay();},e:'-',A:()=>own().forEach(r=>{r.bca='し';}),B:()=>own().forEach(r=>{r.bca='休';})},
{id:'S06',c:'場所中の朝稽古',n:'朝稽古 休む → しっかり:調子(5 日)',snap:'B',m:'cond',tg:()=>own().filter(r=>r.d<=1),go:()=>{for(let i=0;i<5;i++)advanceDay();},e:'+',A:()=>own().forEach(r=>{r.bca='休';}),B:()=>own().forEach(r=>{r.bca='し';})},
{id:'E01',c:'経営',n:'稽古場を広げる upFac:資金が減り段階が上がる',raw:1,abs:1,wk:0,m:T=>G.money-G.fac.keiko*1e5,e:'-',A:()=>{G.money=99999;},B:()=>{G.money=99999;upFac('keiko');try{closeM();}catch(e){}}},
{id:'E02',c:'経営',n:'1 場所回す:後援会 300 人 → 1500 人で資金',m:T=>G.money,go:cycle,e:'+',A:()=>{G.sup=300;},B:()=>{G.sup=1500;}},
{id:'E03',c:'経営',n:'1 場所回す:外との契約なし → 8 つ全部で資金',m:T=>G.money,go:cycle,e:'-',A:()=>{G.con={};},B:()=>{G.con={gym:1,clinic:1,diet:1,doc:1,mental:1,bed:1,sleep:1,o2:1};}},
{id:'E04',c:'経営',n:'1 場所回す:ちゃんこ ふつう → 多め・3 食・補食で資金',m:T=>G.money,go:cycle,e:'-',A:()=>{G.meal=Object.assign({},G.meal,{a:1,t:2,ex:0});},B:()=>{G.meal=Object.assign({},G.meal,{a:2,t:3,ex:1});}},
{id:'E05',c:'経営',n:'1 場所回す:借り入れ 1000 万円(返済が始まる)で資金',m:T=>G.money,go:cycle,e:'-',A:()=>{},B:()=>{G.loans=G.loans||[];G.loans.push({src:'bank',amt:1000,rest:1000,rate:(typeof LSRC!=='undefined'&&LSRC.bank)?LSRC.bank.r:.02,n:24,left:24,b0:G.bnum,why:''});}},
{id:'R01',raw:1,c:'新弟子',n:'勧誘の手厚さ ふつう → 手厚く:入門の見込み',abs:1,wk:0,tg:()=>[hp()],m:T=>offerP(T[0],FX._lv),e:'+',A:()=>{FX._lv=0;},B:()=>{FX._lv=2;}},
{id:'R02',raw:1,c:'新弟子',n:'学校とのつきあい 0 → 60:入門の見込み',abs:1,wk:0,tg:()=>[sch()],m:T=>offerP(T[0],1),e:'+',A:()=>{const p=sch();G.rel[p.sch]=0;},B:()=>{const p=sch();G.rel[p.sch]=60;}},
{id:'R03',raw:1,c:'新弟子',n:'親方が会いに行く:入門の見込み',abs:1,wk:0,tg:()=>[hp()],m:T=>offerP(T[0],1),e:'+',A:()=>{hp().visOy=0;},B:()=>{hp().visOy=1;}},
{id:'R04',raw:1,c:'新弟子',n:'最後のひと押し(後援会の口添え):入門の見込み',abs:1,wk:0,tg:()=>[hp()],m:T=>offerP(T[0],1),e:'+',A:()=>{hp().trPush=null;},B:()=>{hp().trPush='kou';}},
{id:'R05',raw:1,c:'新弟子',n:'評判 30 → 80:入門の見込み',abs:1,wk:0,tg:()=>[hp()],m:T=>offerP(T[0],1),e:'+',A:()=>{G.rep=30;},B:()=>{G.rep=80;}},
{id:'D01',c:'育成の設計',n:'合う法則 → 合わない法則:伸びの倍率 dsF(体の細い子の目方 増量 → 減量)',abs:1,wk:0,tg:()=>{const r=FX.T()[0];return [r];},m:T=>dsF(T[0]),e:'-',base:()=>{const r=FX.T()[0];r.w=(r.wT||150)-25;},A:()=>FX.T().forEach(r=>{r.wplan=2;}),B:()=>FX.T().forEach(r=>{r.wplan=0;})},
{id:'D02',c:'育成の設計',n:'合わない法則が効くと:稽古のけがのしやすさ dsInj',abs:1,wk:0,tg:()=>{const r=FX.T()[0];return [r];},m:T=>dsInj(T[0]),e:'+',base:()=>{const r=FX.T()[0];r.w=(r.wT||150)-25;},A:()=>FX.T().forEach(r=>{r.wplan=2;}),B:()=>FX.T().forEach(r=>{r.wplan=0;})},
{id:'P01',c:'付け人',n:'付け人の選び方 年上から → 若い子から:付け人の平均年齢(関取 1 人にして)',raw:1,abs:1,wk:0,base:()=>{own().filter(r=>r.d<=1).sort((a,b)=>a.pos-b.pos).slice(1).forEach(r=>{r.d=2;});},tg:()=>[0],m:T=>{tkAssign();const ids=Object.keys(G._tk.of);return ids.reduce((a,id)=>a+G.R[id].age,0)/Math.max(1,ids.length);},e:'-',A:()=>{G.tkPol='old';},B:()=>{G.tkPol='young';}},
{id:'P02',c:'付け人',n:'付け人になる:いちばん年上の幕下以下の疲れ(付け人は +2/週。関取 1 人にして、年上から → 若い子から)',base:()=>{own().filter(r=>r.d<=1).sort((a,b)=>a.pos-b.pos).slice(1).forEach(r=>{r.d=2;});},tg:()=>{const ms=divStart(2);return [own().filter(r=>r.d>=2&&!(r.d===2&&r.pos-ms<15)).sort((a,b)=>b.age-a.age||b.pos-a.pos)[0]];},m:'fat',e:'-',A:()=>{G.tkPol='old';},B:()=>{G.tkPol='young';}},
{id:'W01',c:'週の予定',n:'週の予定で「休養」にする:伸び',m:'abil',e:'-',A:()=>{},B:()=>{G.plan={};G.plan[G.bnum]={};for(let w=G.wk;w<=6;w++)G.plan[G.bnum][w]={mn:'休'};}},
{id:'W02',c:'週の予定',n:'週の予定で「週 4 日」にする:疲れ',m:'fat',e:'-',A:()=>{},B:()=>{G.plan={};G.plan[G.bnum]={};for(let w=G.wk;w<=6;w++)G.plan[G.bnum][w]={kd:4};}},
{id:'A01',c:'愛弟子',n:'愛弟子にする:毎週の伸びの記録 r.wk が付く',abs:1,tg:()=>[FX.T()[0]],m:T=>T[0].wk&&T[0].wk.b===G.bnum?1:0,e:'+',A:()=>{G.oshi=[];},B:()=>{G.oshi=[FX.T()[0].id];}}
);

})();
