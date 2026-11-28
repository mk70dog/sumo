/* ========== v219 遊びの手応え(ダルマさん「1〜2 年遊んだが今ひとつ。なぜ?」→ 理由と案 A〜E →「全て実施」)。数字はすべて推定 ==========
 ・A 今場所の目標:番付発表のあと、師匠が目標を 3 つ出し、プレイヤーが 1 つ選ぶ(出来事 mok。選ばなければ初日に師匠が 1 つ目に決める)。
     達成すると評判・後援会・お金、力士の目標なら物語の行。部屋ごとに h.mok(今場所)・h.mokH(これまで)。
     1 年の章:九州場所のあと、その年のまとめ(目標の達成・勝ち越し・新弟子・関取・ライバル・名場面 3 つ)を h.yrQ に置き、画面がまどで見せる。
 ・B 大きな決断(出来事):けがを押して出るか(kegaD)、逸材を無理してでも口説くか(muri)、横綱・大関の胸を借りに行かせるか(deg)。
     結果はあとで物語の行になる。
 ・C 小さい部屋の見せ場:部屋の力士の取組に見せ場の札 b.mb(勝ち越しを懸けた一番・関取が見えてきた一番・初白星・全勝・ライバル部屋との一番)。
     見せ場の一番は本場所の画面で最初に土俵で流れる(b.big)。初白星は物語の行。
 ・D ライバル部屋:同じ一門で大きさの近い部屋を 1 つ(h.rvh)。場所ごとに勝ち越し率をくらべて勝敗(h.rvT=[勝,敗,分])、直接の取組も数える。
     1 年ごとに大きさが離れすぎたら選び直す。
 ・E 早送り(画面の部品):次の出来事まで週を進める・見せ場の日まで本場所を進める。 */
function omH(){return me();}
function omSx(r,t,s){r.stoX=r.stoX||[];r.stoX.push({b:G.bnum,t:t,s:s||50});if(r.stoX.length>40)r.stoX.shift();}
function omEvId(e){if(!e.id)e.id=Math.random().toString(36).slice(2,8);return e;}
/* ---------- D ライバル部屋 ---------- */
function omSize(i){let n=0,s=0;for(const id of G.order){const r=G.R[id];if(r.h===i&&!r.ret){n++;if(r.d<=1)s++;}}return [n,s];}
function omRvPick(force){const h=omH();if(h.rvh!=null&&!force&&G.heya[h.rvh]&&!G.heya[h.rvh].closed)return h.rvh;const m=ME();const [n0,s0]=omSize(m);
 let best=-1,bs=1e9;G.heya.forEach((x,i)=>{if(i===m||x.closed||isPH(i))return;const [n,s]=omSize(i);if(n<3)return;let sc=Math.abs(n-n0)+3*Math.abs(s-s0)+(x.ic===h.ic&&h.ic>=0?0:6)+Math.random()*1.5;if(sc<bs){bs=sc;best=i;}});
 if(best>=0&&best!==h.rvh){const old=h.rvh;h.rvh=best;h.rvT=[0,0,0];h.rvS=0;if(old!=null)addNews('部屋の大きさが離れたので、これからのライバルは'+G.heya[best].n+'部屋です。');}
 return h.rvh;}
function omKKR(i,B){let k=0,n=0,w=0,t=0;for(const id of G.order){const r=G.R[id];if(r.h!==i||r.ret)continue;const c=B.rec[id];if(!c||c.ky&&c.w===0)continue;n++;if(c.w>c.l+c.ab)k++;w+=c.w;t+=c.w+c.l;}return {k,n,r:n?k/n:0,wr:t?w/t:0};}
/* ---------- A 今場所の目標 ---------- */
const OMRW={e:{rep:.5,sup:5,m:0},n:{rep:1,sup:10,m:20},h:{rep:2,sup:20,m:50}};
function omGoals(){const o=own().filter(r=>!r.inj||r.inj.s<2);const L=[];if(!o.length)return L;const h=omH();
 const dv=r=>r.d,top=o.slice().sort((a,b)=>a.pos-b.pos)[0];
 /* 1 人の勝ち越し:前の場所に負け越した力士か、部屋頭 */
 const lose=o.filter(r=>{const x=r.hist&&r.hist[r.hist.length-1];return x&&x.w<x.l;}).sort((a,b)=>a.pos-b.pos)[0];
 const a=lose||top;if(a)L.push({k:'kk1',rid:a.id,lv:lose?'n':'e',t:a.n+'('+a.rkS+')を勝ち越させる'});
 /* 部屋の勝ち越しの人数 */
 const N=Math.max(1,Math.round(o.length*.55));L.push({k:'kkN',n:N,lv:o.length>=6?'n':'e',t:'部屋で '+N+' 人以上が勝ち越す'});
 /* 昇進:各段の上のほうにいる力士 */
 const up=o.filter(r=>r.d>=1&&r.d<=4&&(r.pos-divStart(r.d))<Math.max(6,divSz(r.d)*.12)).sort((a,b)=>a.pos-b.pos)[0];
 if(up)L.push({k:'up',rid:up.id,d:up.d,lv:'h',t:up.n+'を'+(DN[up.d-1]||'上')+'に上げる'});
 /* 各段優勝:段の中で力が上の方の力士 */
 const yu=o.filter(r=>r.d>=1).map(r=>{const ids=divIds(r.d);const my=ovr(r);let rk=0;for(const id of ids){if(ovr(G.R[id])>my)rk++;if(rk>4)break;}return [r,rk];}).filter(x=>x[1]<=4).sort((a,b)=>a[1]-b[1])[0];
 if(yu)L.push({k:'yu',rid:yu[0].id,d:yu[0].d,lv:'h',t:yu[0].n+'に'+DN[yu[0].d]+'優勝をとらせる'});
 /* 新弟子 */
 if(ownAll().length<cap())L.push({k:'shin',lv:'n',t:'この場所の前に新弟子を 1 人入れる'});
 /* 休場を出さない(けが人がいないときだけ) */
 if(!own().some(r=>r.inj))L.push({k:'zero',lv:'e',t:'休場する力士を出さない'});
 /* 3 つにしぼる(種類が重ならないように、やさしい・ふつう・むずかしいを混ぜる) */
 const pickL=[];['n','h','e'].forEach(lv=>{const x=L.find(g=>g.lv===lv&&!pickL.includes(g));if(x)pickL.push(x);});
 for(const g of L){if(pickL.length>=3)break;if(!pickL.includes(g))pickL.push(g);}
 return pickL.slice(0,3);}
function omStart(){const h=omH();try{omRvPick();}catch(e){}if(h.mok&&h.mok.b===G.bnum)return;const opts=omGoals();if(!opts.length){h.mok=null;return;}
 h.mok={b:G.bnum,opts:opts,pick:null,j0:ownAll().length};if(!G.ev.some(e=>e.k==='mok'))G.ev.push(omEvId({k:'mok'}));}
function omJudge(B,phase){const h=omH();const M=h.mok;if(!M||M.done||M.b!==(phase==='cycle'?G.bnum-1:G.bnum))return;if(M.pick==null)M.pick=0;const g=M.opts[M.pick];if(!g)return;
 let ok=null;const r=g.rid!=null?G.R[g.rid]:null;
 if(phase==='basho'){const c=r&&B.rec[r.id];
  if(g.k==='kk1')ok=!!(c&&c.w>c.l+c.ab);
  else if(g.k==='kkN')ok=omKKR(ME(),B).k>=g.n;
  else if(g.k==='yu')ok=!!(c&&c.yu);
  else if(g.k==='shin')ok=ownAll().some(x=>x.join===G.bnum);
  else if(g.k==='zero')ok=!own().some(x=>{const cc=B.rec[x.id];return cc&&cc.ab>0;});
  else return;}
 else if(phase==='cycle'&&g.k==='up'){ok=!!(r&&!r.ret&&r.d<g.d);}else return;
 M.done=ok?1:-1;const W=OMRW[g.lv]||OMRW.n;h.mokH=h.mokH||[];h.mokH.push({b:M.b,t:g.t,ok:ok?1:0,lv:g.lv});if(h.mokH.length>60)h.mokH.shift();
 if(ok){G.rep=cl(G.rep+W.rep,0,100);G.sup+=W.sup;G.money+=W.m;if(r)omSx(r,'今場所の目標「'+g.t.replace(r.n,'').replace(/^\(.*?\)/,'')+'」を果たす',g.lv==='h'?70:45);
  addNews('今場所の目標「'+g.t+'」を果たしました。評判 +'+W.rep+'・後援会 +'+W.sup+' 人'+(W.m?'・ご祝儀 '+W.m+' 万円':'')+'。');}
 else addNews('今場所の目標「'+g.t+'」は届きませんでした。');}
/* 1 年の章(九州場所のあと) */
function omYear(B){const h=omH();const y0=G.bnum-5;const H=(h.mokH||[]).filter(x=>x.b>=y0);const o=own();
 const mem=[];o.forEach(r=>(r.stoX||[]).forEach(x=>{if(x.b>=y0)mem.push({b:x.b,t:r.n+':'+x.t,s:x.s||50});}));(h.oyX||[]).forEach(x=>{if(x.b>=y0)mem.push({b:x.b,t:x.t,s:x.s||40});});
 const seen={};const top=mem.sort((a,b)=>b.s-a.s).filter(x=>{if(seen[x.t])return false;seen[x.t]=1;return true;}).slice(0,3).sort((a,b)=>a.b-b.b);
 const sek=o.filter(r=>r.d<=1).length;const nj=ownAll().filter(r=>r.join>=y0).length;
 h.yrQ={yr:(G.y0?G.y0+Math.floor((G.bnum-1)/6):Math.floor((G.bnum-1)/6)+1),ok:H.filter(x=>x.ok).length,n:H.length,sek:sek,nj:nj,
  rv:h.rvh!=null&&G.heya[h.rvh]?{n:G.heya[h.rvh].n,t:(h.rvY||[0,0,0]).slice()}:null,mem:top.map(x=>bname(x.b)+'、'+x.t),kk:h.kkY||[0,0]};
 h.rvY=[0,0,0];h.kkY=[0,0];}
/* ---------- B 大きな決断 ---------- */
function omDecide(){if(!own().length)return;const h=omH();
 /* けがを押して出るか:場所前の最後の週、軽いけがの幕下以上 */
 if(G.wk===WEEKS-1){const r=own().find(x=>x.inj&&x.inj.s===1&&x.d<=2&&!x.osuQ);if(r&&!G.ev.some(e=>e.k==='kegaD')){r.osuQ=G.bnum;G.ev.push(omEvId({k:'kegaD',rid:r.id}));}}
 /* 逸材の取り合い:候補にほかの部屋も声をかけている逸材がいるとき、場所ごとに 1 回まで */
 if(G.wk===2&&h.muriB!==G.bnum&&Math.random()<.5){const p=(G.pros||[]).filter(x=>(x.ep||0)>=14.5&&prosRiv(x)>0&&(x.ng||0)<2&&!x.muri).sort((a,b)=>b.ep-a.ep)[0];
  if(p&&ownAll().length<cap()){h.muriB=G.bnum;G.ev.push(omEvId({k:'muri',cid:p.cid}));}}
 /* 横綱・大関の胸を借りに行かせる:若い有望な力士がいて、同じ一門に横綱・大関がいるとき */
 if(G.wk===3&&h.degB!==G.bnum&&Math.random()<.45){const yo=G.order.map(i=>G.R[i]).find(x=>(x.t==='Y'||x.t==='O')&&!x.ret&&x.h!==ME()&&(me().ic<0||G.heya[x.h].ic===me().ic));
  const r=own().filter(x=>!x.inj&&x.d>=1&&x.d<=3&&x.age<=24).sort((a,b)=>potOf(b)-potOf(a))[0];
  if(yo&&r){h.degB=G.bnum;G.ev.push(omEvId({k:'deg',rid:r.id,yo:yo.id}));}}}
Object.assign(EVT,{
 mok:{t:'今場所の目標',d:()=>'今場所は、どれを目指そうか。目標を 1 つ選ぶ。果たせば評判と後援会が増える(むずかしいほど大きい)。選ばなければ初日の前に 1 つ目に決める。',
  c:()=>{const M=omH().mok;return M?M.opts.map(g=>({e:'やさしい',n:'ふつう',h:'むずかしい'}[g.lv])+':'+g.t):['おまかせ'];},
  ap:(e,i)=>{const M=omH().mok;if(!M)return '';M.pick=Math.min(i,M.opts.length-1);return '今場所の目標は「'+M.opts[M.pick].t+'」。';}},
 kegaD:{t:'けがを押して出るか',d:e=>{const r=G.R[e.rid];if(!r||!r.inj)return '';return r.n+'('+r.rkS+')は'+r.inj.p+'を痛めたまま、初日を迎えます。本人は「出ます」と言っています。休めば番付は下がりますが、無理をすれば長引くかもしれません。';},
  c:()=>['出場させる(本人の気持ちを買う)','休ませる(けがを治すのが先)'],
  ap:(e,i)=>{const r=G.R[e.rid];if(!r)return '';if(G.phase!=='train')return '場所はもう始まっていました。';if(i===0){r.osu=G.bnum;r.mor=cl(r.mor+6,0,100);r.tr=cl((r.tr==null?50:r.tr)+2,0,100);return r.n+'はけがを押して出場します。';}
   r.kyuP=G.bnum;if(r.inj)r.inj.wk=Math.max(0,r.inj.wk-2);return r.n+'は休場させ、けがを治します。';}},
 muri:{t:'逸材の取り合い',d:e=>{const p=(G.pros||[]).find(x=>x.cid===e.cid);if(!p)return '';return '有望な候補の'+p.n+'('+(p.sch?schLabel(p.sch):p.kind)+')に、ほかに '+(p.riv||1)+' 部屋が声をかけています。どうしますか。';},
  c:()=>['支度金を積み増して口説く(倍額・評判 −1)','親方が通い詰める(2 週、稽古が手薄に)','見送る'],
  ap:(e,i)=>{const p=(G.pros||[]).find(x=>x.cid===e.cid);if(!p)return 'その候補は、もうほかに決まっていました。';if(i===2)return p.n+'は見送りました。';
   if(ownAll().length>=cap())return '宿舎がいっぱいで、話を進められませんでした。';
   p.muri=i===0?.25:.15;p.cool=0;if(i===0){G.money-=offerCost(p,2);G.rep=cl(G.rep-1,0,100);}else{p.visOy=1;G.tmp.away=(G.tmp.away||0)+2;}
   const m=offerPros(p.cid,2);p.muri=0;
   if(m==='OK'){const r=Object.values(G.R).find(x=>x.real===p.n&&x.h===ME()&&x.join===G.bnum);if(r)omSx(r,'ほかの部屋と取り合いになった末に入門',55);return p.n+'が入門を決めました。'+(i===0?'積み増した支度金がものを言いました。':'親方が通い詰めた熱意が通じました。');}
   return m;}},
 deg:{t:'横綱・大関の胸を借りる',d:e=>{const r=G.R[e.rid],y=G.R[e.yo];if(!r||!y)return '';return y.n+'('+G.heya[y.h].n+'部屋)が、'+r.n+'('+r.rkS+')に「胸を出してやろう」と言ってくれています。大きく伸びるきっかけになりそうですが、けがの心配もあります。';},
  c:()=>['胸を借りに行かせる','今は部屋で地道に'],
  ap:(e,i)=>{const r=G.R[e.rid],y=G.R[e.yo];if(!r)return '';if(i===1)return r.n+'は部屋で地道に稽古を続けます。';
   for(const k in MENU['申'].w)grow(r,k,GR*1.8*MENU['申'].w[k]);r.mor=cl(r.mor+5,0,100);
   if(Math.random()<.12&&!r.inj){r.inj={p:'肩',s:1,wk:2,t:2};addNews(r.n+'は'+(y?y.n:'横綱')+'との稽古で肩を痛めました(軽いけが・2 週)。');omSx(r,(y?y.n:'横綱')+'の胸を借り、肩を痛める',35);return r.n+'はたっぷり胸を借りましたが、肩を痛めました。';}
   omSx(r,(y?y.n+'('+G.heya[y.h].n+'部屋)':'横綱')+'の胸を借りて、ぶつかり稽古',40);return r.n+'は'+(y?y.n:'横綱')+'の胸を借り、土まみれになって帰ってきました。';}}
});
/* 支度金を積み増した・通い詰めた分の見込み */
{const op0=offerP;offerP=function(p,lv,pv){return cl(op0(p,lv,pv)+(p&&p.muri?p.muri:0),.05,.97);};}
/* 休ませると決めた力士は初日から休場 */
{const sb0=startBasho;startBasho=function(){const r0=sb0.apply(this,arguments);try{forP(()=>{own().forEach(r=>{if(r.kyuP===G.bnum&&G.B&&G.B.rec[r.id]&&!G.B.rec[r.id].ky){goKyujo(r,0);addNews(r.n+'は初日から休場します。');}});});}catch(e){console.error(e);}return r0;};}
/* ---------- C 見せ場 ---------- */
function omMB(a,o,c,day){/* c は取組の前の成績 */const h=omH();const L=[];
 const half=Math.floor(c.nb/2);
 if(c.l===0&&c.w>=(c.nb===7?5:10))L.push('全勝で優勝争い');
 if(a.d===2&&(a.pos-divStart(2))<15&&c.w>=3&&c.l<=3&&c.w+c.l>=5)L.push('関取が見えてきた一番');
 if(c.w===half&&c.l===half)L.push('勝ち越しを懸けた一番');
 if(h.rvh!=null&&o.h===h.rvh&&(omTop(ME())===a.id||omTop(h.rvh)===o.id))L.push('ライバル部屋との一番');
 if(!a.cw&&c.w===0&&a.d>=3)L.push('初白星を懸けて');
 return L[0]||'';}
window.omMB=omMB;
function omTop(i){let b=null;for(const id of G.order){const r=G.R[id];if(r.h===i&&!r.ret){b=r.id;break;}}return b;}
{const ad0=advanceDay;advanceDay=function(){const B=G.B;const pre={};if(B){forP(()=>{own().forEach(r=>{const c=B.rec[r.id];if(c)pre[r.id]={w:c.w,l:c.l,ab:c.ab,nb:c.nb};});});}
 const bouts=ad0.apply(this,arguments);
 try{if(B&&bouts&&bouts.length){bouts.forEach(b=>{const W=G.R[b.w],L=G.R[b.l];if(!W||!L)return;[W,L].forEach(m=>{if(!isPH(m.h)||!pre[m.id])return;inP(m.h,()=>{const o=m===W?L:W;const t=omMB(m,o,pre[m.id],b.day);if(t&&!b.fus){b.mb=b.mb||t;b.big=true;}
   if(m===W&&!m.cw&&!m.fw1&&!b.fus){m.fw1=1;omSx(m,'初白星('+(b.k||'')+'、'+o.n+'に)',30);}
   const h=omH();if(h.rvh!=null&&o.h===h.rvh&&!b.fus){h.rvD=h.rvD||[0,0];h.rvD[m===W?0:1]++;}});});});}}catch(e){console.error(e);}
 return bouts;};}
/* ---------- 場所のあと・番付発表 ---------- */
{const eb0=endBasho;endBasho=function(){const B=G.B;const rk=!!G._rkYu;const r0=eb0.apply(this,arguments);
 try{if(B&&!rk)forP(()=>{const h=omH();omJudge(B,'basho');
  /* けがを押して出た力士 */
  own().forEach(r=>{if(r.osu!==G.bnum)return;const c=B.rec[r.id];if(Math.random()<.3){r.inj=r.inj||{p:'膝',s:1,wk:0,t:0};r.inj.s=2;r.inj.wk+=4;r.inj.t=r.inj.wk;omSx(r,'けがを押して出場したが、無理がたたって長引く',45);addNews(r.n+'はけがを押して出場しましたが、無理がたたってけがが長引きそうです。');}
   else if(c&&c.w>c.l+c.ab)omSx(r,'けがを押して出場し、勝ち越して番付を守る',60);});
  /* ライバル部屋 */
  const rv=omRvPick();if(rv!=null){const a=omKKR(ME(),B),b=omKKR(rv,B);const d=a.r-b.r;const t=Math.abs(d)<.03?2:d>0?0:1;h.rvT=h.rvT||[0,0,0];h.rvT[t]++;h.rvY=h.rvY||[0,0,0];h.rvY[t]++;
   h.rvS=t===0?Math.max(1,(h.rvS||0)+1):t===1?Math.min(-1,(h.rvS||0)-1):0;h.rvL={b:G.bnum,a:Math.round(a.r*100),o:Math.round(b.r*100),t:t,d:h.rvD||[0,0]};h.rvD=[0,0];
   if(t===0){G.sup+=5;G.rep=cl(G.rep+.5,0,100);}
   addNews('ライバルの'+G.heya[rv].n+'部屋との勝負:勝ち越し '+Math.round(a.r*100)+'%対'+Math.round(b.r*100)+'%で'+['勝ち','負け','引き分け'][t]+'('+h.rvT[0]+'勝'+h.rvT[1]+'敗'+(h.rvT[2]?h.rvT[2]+'分':'')+')。'+(t===0&&h.rvS>=3?'これで '+h.rvS+' 場所続けて勝ちました。':t===1&&h.rvS<=-3?G.heya[rv].n+'部屋に '+(-h.rvS)+' 場所続けて負けています。':''));}
  h.kkY=h.kkY||[0,0];const k=omKKR(ME(),B);h.kkY[0]+=k.k;h.kkY[1]+=k.n;
  if(G.bnum%6===0){omYear(B);omRvPick(Math.abs(omSize(ME())[0]-omSize(h.rvh)[0])>Math.max(8,omSize(ME())[0]));}});}catch(e){console.error(e);}
 return r0;};}
{const nc0=nextCycle;nextCycle=function(){const res=nc0.apply(this,arguments);try{if(res!==false)forP(()=>{omJudge(null,'cycle');omStart();});}catch(e){console.error(e);}return res;};}
/* 週の初め:決断の出来事。初日を迎えるとき目標が決まっていなければ師匠が選ぶ */
{const dw0=doWeek;doWeek=function(){try{if(G.phase==='train')forP(()=>{omDecide();if(G.wk===WEEKS){const M=omH().mok;if(M&&M.b===G.bnum&&M.pick==null){M.pick=0;G.ev=G.ev.filter(e=>e.k!=='mok');addNews('今場所の目標は、親方が「'+M.opts[0].t+'」に決めました。');}}});}catch(e){console.error(e);}return dw0.apply(this,arguments);};}
