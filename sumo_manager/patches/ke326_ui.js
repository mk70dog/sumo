<script>/* v323 経営タブの見直し(見本 ks1〜ks4。ダルマさん「実施」「お任せで実施」「施設の画像を追加するといいかも」)
 ・経営タブを分類のタブに:まとめ・お金・施設・後援会・評判・部屋と一門(UI.keT)。
 ・まとめ:いまの資金・前の場所の差し引き・この 1 年(年末の税金の見込み)、マネージャーの助言、収入と支出の帯、資金の移り変わり(G.mh。−2,000 万円の線)。
 ・マネージャーの助言 keAdv():実際の数字から。能力(事務+営業)で数と先の見通しが変わる(推定)。マネージャーがいなければおかみさんが 1 つだけ。急ぎ(赤字・閉じる線)は番付発表のときに知らせにも。
 ・借り入れ G.loans:銀行(年 4%・上限は 1 年の収入×0.8×評判/100+関取×300 万円)、建物を担保に(自前の建物だけ・年 3%・2 億円まで)、後援者(後援会 300 人以上・年 1%・後援会の人数×1 万円まで、最大 3,000 万円。返済のときに資金がマイナスだと後援会が 3% 減る)。
   返済は場所ごとに元金(借りた額÷場所の数)+利息(残り×年利÷6)を支出に。fin256 を包んで入れる。利率・上限はすべて推定(日本政策金融公庫の無担保の基準利率 3.95〜5.35%〈2026-11〉を参考)。
 ・新しい施設 G.fac2(はじめて見たとき、関取の個室はそのときの関取の数だけあることにする):トレーニング室(ジム契約と同じ効き目)・風呂と水風呂(疲れ −2/週)・関取の個室(数だけ。足りないと関取のやる気が下がる)・見学席(見学を受け入れられる)。
   設定 G.facS:朝稽古の見学(受けない・週 1 回・毎日)、冷暖房(なし・ふつう・強め)。数字はすべて推定。
 ・施設の絵 FACIMG(あとで本物の絵に差し替える。いまは簡単な線の絵 facPic)。 */
(function(){
const F2={train:{n:'トレーニング室',c:800,m:10,d:'筋トレの器具。トレーニングジムと契約したのと同じ効き目(契約は要らなくなる)',max:1},
 furo:{n:'風呂・水風呂',c:500,m:5,d:'稽古のあとに体を温め・冷やす。疲れが抜けやすい(疲れ −2/週)',max:1},
 kosh:{n:'関取の個室',c:300,m:3,d:'関取は個室で暮らすのがならわし。足りないと関取のやる気が下がる(1 室ずつ)',max:10},
 ken:{n:'見学席',c:400,m:3,d:'朝稽古の見学を受け入れる席。後援会と評判が伸びる(見学の設定で)',max:1}};
const LSRC={bank:{n:'地元の信用金庫・銀行',r:.04},tanpo:{n:'自前の建物を担保に',r:.03},tani:{n:'後援者(タニマチ)',r:.01}};
const fac2=()=>{if(!G.fac2){let k=0;try{k=Math.min(10,own().filter(r=>r.d<=1).length);}catch(e){}G.fac2={train:0,furo:0,kosh:k,ken:0};}return G.fac2;};/* 個室は、はじめにいる関取の数だけあることにする(いまの部屋にもあるはず) */
const facS=()=>{G.facS=G.facS||{ken:0,air:1};return G.facS;};
const loans=()=>{G.loans=G.loans||[];return G.loans;};
const sekN=()=>own().filter(r=>r.d<=1).length;
const yrIn=()=>{const y=(G.yfin||[]).slice(-1)[0];return y?y.i:(G.fin?G.fin.tin*6:0);};
const lRest=k=>loans().filter(l=>l.src===k).reduce((s,l)=>s+l.rest,0);
window.loanLim=function(k){const own0=(G.bld||{}).k==='own';
 if(k==='bank')return Math.max(0,Math.round(Math.max(500,yrIn()*.8*(G.rep||0)/100+sekN()*300)/100)*100-lRest('bank'));
 if(k==='tanpo')return own0?Math.max(0,20000-lRest('tanpo')):0;
 if(k==='tani')return (G.sup||0)>=300?Math.max(0,Math.min(3000,Math.round(G.sup/100)*100)-lRest('tani')):0;return 0;};
const pay1=l=>Math.round(l.amt/l.n)+Math.round(l.rest*l.rate/6);
const loanPay=()=>loans().reduce((s,l)=>s+pay1(l),0);
/* お金の計算に足す(場所ごと) */
const f256=fin256;fin256=function(F,o,n){const r=f256.apply(this,arguments);try{
  const L=loans();if(L.length){let pr=0,it=0;L.forEach(l=>{const p=Math.min(l.rest,Math.round(l.amt/l.n));const i=Math.round(l.rest*l.rate/6);pr+=p;it+=i;l.rest-=p;l.left=(l.left==null?l.n:l.left)-1;
    if(l.src==='tani'&&G.money<0){G.sup=Math.round(G.sup*.97);}});
   if(pr)F.out.push(['借り入れの返済(元金)',pr]);if(it)F.out.push(['借り入れの利息',it]);
   const done=L.filter(l=>l.rest<=0||l.left<=0);done.forEach(l=>addNews(LSRC[l.src].n+'からの借り入れ('+man(l.amt)+')を返し終えました。'));G.loans=L.filter(l=>l.rest>0&&l.left>0);}
  const f=fac2();const mt=Object.keys(F2).reduce((s,k)=>s+(f[k]||0)*F2[k].m,0);if(mt)F.out.push(['新しい施設の維持費',mt]);
  const S=facS();if(S.air)F.out.push(['冷暖房の電気代('+['なし','ふつう','強め'][S.air]+')',[0,20,40][S.air]]);
  if(f.ken&&S.ken){const add=Math.round((G.sup||0)*[0,.01,.025][S.ken]);G.sup=(G.sup||0)+add;G.rep=Math.min(100,(G.rep||0)+[0,.3,.8][S.ken]);}
 }catch(e){console.error(e);}return r;};
/* 週ごと:新しい施設と設定の効き目 */
const dw0=doWeek;doWeek=function(){const f=fac2(),S=facS();const c=G.con=G.con||{};const g0=c.gym,k0=G.fac.keiko;
 if(f.train&&!c.gym)c.gym=1;if(f.ken&&S.ken===2&&G.fac.keiko>1)G.fac.keiko=k0-1;
 let res;try{res=dw0.apply(this,arguments);}finally{if(f.train&&!g0)c.gym=g0||0;if(G.fac.keiko!==k0)G.fac.keiko=k0;}
 try{const bi=(G.bnum-1)%6;const summer=bi===3||bi===4;const L=own().filter(r=>!r.ret);
  L.forEach(r=>{let d=0;if(f.furo)d-=2;if(summer)d+=[1,-1,-2][S.air||0];else if(S.air===2)d-=1;if(d)r.fat=Math.max(0,Math.min(100,(r.fat||0)+d));});
  const sek=L.filter(r=>r.d<=1).sort((a,b)=>(a.d-b.d)||((a.pos||0)-(b.pos||0)));sek.forEach((r,i)=>{r.mor=Math.max(0,Math.min(100,(r.mor||50)+(i<(f.kosh||0)?.15:-.5)));});}catch(e){}
 return res;};
/* ジム契約の費用:トレーニング室があれば要らない(契約していれば知らせる) */
/* ---------- 助言 ---------- */
function mgr(){const M=(G.staff||[]).filter(s=>s.role==='sc').sort((a,b)=>(b.sk.jim+b.sk.eig)-(a.sk.jim+a.sk.eig));return M[0]||null;}
window.keAdv=function(){const A=[];const F=G.fin;const m=mgr();const pw=m?m.sk.jim+m.sk.eig:0;const far=m&&m.sk.jim>=12;
 const net=F?F.net:0;
 if(G.money<0)A.push(['r','資金がマイナス('+man(G.money)+')です。','借金には利息がかかります。マイナスが 2,000 万円をこえると、部屋を閉じることになります。']);
 if(F&&net<0){const t=far&&G.money>-2000?Math.floor((G.money+2000)/(-net)):null;A.push(['r','前の場所は赤字('+man(net)+')でした。',(t!=null?'このままだと約 '+t+' 場所で、部屋を閉じる線(−2,000 万円)に届きます。':'')+'支出の大きいものから見直しましょう。','oka']);}
 if(F&&loans().length&&net>0&&loanPay()>net*.5)A.push(['y','借り入れの返済が重くなっています(場所ごとに '+man(loanPay())+')。','もうけの半分をこえています。期間の長い借り入れに借り換えるか、まとめて返すことも考えましょう。','oka']);
 const ups=Object.keys(FAC).filter(k=>G.fac[k]<5&&!(k==='shuku'&&own().length<cap()-3)).map(k=>[k,FCOST[G.fac[k]]]).sort((a,b)=>a[1]-b[1]);
 if(G.money>3000&&ups.length&&ups[0][1]<G.money*.4){const k=ups[0][0];A.push(['y','資金がたまっています。'+FAC[k].n+'を広げませんか。','いま段階 '+G.fac[k]+'。'+man(ups[0][1])+'で段階 '+(G.fac[k]+1)+'に。'+(typeof facVal==='function'?'('+facVal(k,G.fac[k])+' → '+facVal(k,G.fac[k]+1)+')':''),'fac']);}
 else if(ups[0]&&G.money<ups[0][1]&&pw>=24&&net>0&&loanLim('bank')>=ups[0][1])A.push(['g',FAC[ups[0][0]].n+'は、借りて広げることもできます。','銀行からあと '+man(loanLim('bank'))+' まで借りられます。','fac']);
 const nn=own().length;if(nn>=cap())A.push(['y','宿舎がいっぱいです(弟子 '+nn+' 人)。','このままでは新弟子を取れません。宿舎を広げるか、建物を考えましょう。','fac']);
 else if(cap()-nn>=5&&(G.pros||[]).length)A.push(['g','宿舎にあと '+(cap()-nn)+' 人の空きがあります。','新弟子の候補が '+G.pros.length+' 人います。','pros']);
 if(F){const tk=F.out.find(x=>/付け人の借り受け/.test(x[0]));if(tk&&tk[1]>=40)A.push(['y','付け人の借り受けに場所ごと '+man(tk[1])+' かかっています。','関取の数に対して、部屋の若い衆が足りません。新弟子が増えれば、この出費が減ります。','pros']);
  const fd=F.out.find(x=>/ちゃんこの食費/.test(x[0]));if(fd&&F.tin>0&&fd[1]>F.tin*.35)A.push(['y','食費が収入の '+Math.round(fd[1]/F.tin*100)+'% になっています。','食事の回数や量を見直すか、後援会を増やして差し入れを増やしましょう。']);}
 const f=fac2();const sk=sekN();if(sk>(f.kosh||0))A.push(['y','関取 '+sk+' 人に対して、個室が '+(f.kosh||0)+' 室です。','個室のない関取は、やる気が少しずつ下がります。','fac']);
 if((G.con||{}).gym&&f.train)A.push(['g','トレーニング室があるので、ジムとの契約は要りません。','「スタッフ」の外部契約でやめると、その分の出費が減ります。']);
 if(far&&G.bnum%6>=4&&G.yacc){const p=(G.yacc.i||0)-(G.yacc.o||0);if(p>2000&&typeof taxY==='function')A.push(['g','年末に税金が約 '+man(Math.round(taxY(Math.max(0,p-150))))+' かかる見込みです。','施設に使ったお金は、その年のもうけから引かれます(推定)。','fac']);}
 const n=m?(pw>=32?4:pw>=24?3:2):1;const ord={r:0,y:1,g:2};A.sort((a,b)=>ord[a[0]]-ord[b[0]]);
 if(!m){const ok=G.okami;return {who:ok?'おかみさん':'',L:ok?A.slice(0,1):[],none:!ok};}
 return {who:m.n,m:m,L:A.slice(0,n)};};
/* 番付発表のときに、急ぎの助言を知らせに */
const nc0=nextCycle;nextCycle=function(){const res=nc0.apply(this,arguments);try{if(res!==false){const a=keAdv();const r=a.L.find(x=>x[0]==='r');if(r&&a.who)addNews((a.m?'マネージャーの':'')+a.who+'「'+r[1]+r[2]+'」');}}catch(e){}return res;};
/* ---------- 絵(仮の線の絵。本物の絵が来たら FACIMG に入れる) ---------- */
window.FACIMG=window.FACIMG||{};
const PIC={keiko:'<rect x="8" y="40" width="104" height="30" rx="2"/><ellipse cx="60" cy="52" rx="34" ry="9"/><line x1="20" y1="40" x2="20" y2="14"/><line x1="100" y1="40" x2="100" y2="14"/><path d="M14 14h92"/>',
 iryo:'<rect x="20" y="22" width="80" height="44" rx="4"/><path d="M60 32v24M48 44h24"/>',
 shoku:'<path d="M22 44h76a38 18 0 0 1-76 0z"/><path d="M40 30c0-8 6-8 6-14M60 30c0-8 6-8 6-14M80 30c0-8 6-8 6-14"/>',
 shuku:'<path d="M14 42L60 16l46 26"/><rect x="24" y="42" width="72" height="28"/><rect x="52" y="52" width="16" height="18"/>',
 train:'<path d="M26 44h68"/><rect x="16" y="32" width="10" height="24" rx="2"/><rect x="94" y="32" width="10" height="24" rx="2"/><rect x="8" y="36" width="8" height="16" rx="2"/><rect x="104" y="36" width="8" height="16" rx="2"/>',
 furo:'<path d="M14 40h92v14a12 12 0 0 1-12 12H26a12 12 0 0 1-12-12z"/><path d="M40 30c-4-6 4-8 0-14M60 30c-4-6 4-8 0-14M80 30c-4-6 4-8 0-14"/>',
 kosh:'<rect x="18" y="18" width="84" height="52"/><path d="M60 18v52M18 44h84"/><rect x="30" y="54" width="18" height="10"/>',
 ken:'<path d="M10 66h100M20 66v-10h80v10M30 56v-10h60v10"/><circle cx="45" cy="30" r="5"/><circle cx="60" cy="28" r="5"/><circle cx="75" cy="30" r="5"/>'};
window.facPic=function(k){if(FACIMG[k])return '<img class="fpi" src="'+FACIMG[k]+'" alt="">';return '<svg class="fpi" viewBox="0 0 120 80"><g fill="none" stroke="#e0b44a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'+(PIC[k]||'')+'</g></svg>';};
/* ---------- 画面 ---------- */
const dots=(v,mx)=>{let s='';for(let i=0;i<mx;i++)s+=i<v?'■':'□';return s;};
function facTab(){const f=fac2(),S=facS();let h='<div class="pn"><h2>部屋の施設<span class="sub">資金 '+man(G.money)+'</span></h2><div class="fgrid">';
 Object.keys(FAC).forEach(k=>{const lv=G.fac[k],c=FCOST[lv];h+='<div class="fcd">'+facPic(k)+'<div class="fb"><b>'+FAC[k].n+'</b> <span class="fdot">'+dots(lv,5)+'</span><div class="kssm">'+FAC[k].d+'</div>'+(typeof facNum==='function'?facNum(k):'')+
  '<div class="btns">'+(lv>=5?'<span class="kin">最高</span>':G.money>=c?'<button class="btn sm main" onclick="upFac(\''+k+'\')">広げる '+man(c)+'</button>':'<button class="btn sm" onclick="loanOpen(\'fac:'+k+'\','+c+')">借りて広げる '+man(c)+'</button>')+'</div></div></div>';});
 Object.keys(F2).forEach(k=>{const v=f[k]||0,o=F2[k];const can=v<o.max;h+='<div class="fcd new">'+facPic(k)+'<div class="fb"><b>'+o.n+'</b> '+(o.max>1?'<span class="fdot">'+v+' 室</span>':v?'<span class="fdot">あり</span>':'<span class="kssm">まだない</span>')+'<div class="kssm">'+o.d+'</div><div class="kssm">維持費 場所ごと '+man(o.m)+(o.max>1?'(1 室)':'')+'</div>'+
  '<div class="btns">'+(!can?'<span class="kin">'+(o.max>1?'最大':'あり')+'</span>':G.money>=o.c?'<button class="btn sm main" onclick="f2Buy(\''+k+'\')">'+(o.max>1?'1 室ふやす ':'つくる ')+man(o.c)+'</button>':'<button class="btn sm" onclick="loanOpen(\'f2:'+k+'\','+o.c+')">借りてつくる '+man(o.c)+'</button>')+'</div></div></div>';});
 h+='</div><h3 class="ksh3">細かい設定</h3><div class="fset"><div><b>朝稽古の見学</b>'+(f.ken?'':'<span class="kssm">(見学席をつくると選べます)</span>')+'<div class="btns">'+['受けない','週 1 回','毎日'].map((t,i)=>'<button class="btn sm'+((S.ken||0)===i?' main':'')+'" '+(f.ken||i===0?'':'disabled')+' onclick="facSet(\'ken\','+i+')">'+t+'</button>').join('')+'</div><div class="kssm">毎日だと後援会が場所ごと +2.5%・評判 +0.8 。その代わり稽古場が 1 段階ぶん効きにくくなる(推定)。</div></div>'+
  '<div><b>冷暖房</b><div class="btns">'+['なし','ふつう','強め'].map((t,i)=>'<button class="btn sm'+((S.air==null?1:S.air)===i?' main':'')+'" onclick="facSet(\'air\','+i+')">'+t+'</button>').join('')+'</div><div class="kssm">夏(名古屋場所・秋場所の前)の疲れ:なし +1/週・ふつう −1・強め −2(強めは冬も −1)。電気代 場所ごと 0・20・40 万円(推定)。</div></div></div>'+
  '<p class="kaku kssm">施設は場所ごとに維持費(もとの 4 つは段階 × 8 万円)がかかります。資金が足りないときは「借りて広げる」で借り入れの窓に進みます。絵はいまは仮の線の絵です。</p></div>';return h;}
window.f2Buy=function(k,paid){const o=F2[k];const f=fac2();if((f[k]||0)>=o.max)return;if(!paid){if(G.money<o.c){alertM('資金が足りません',man(o.c)+' が必要です。');return;}G.money-=o.c;G.yacc=G.yacc||{i:0,o:0};G.yacc.o+=o.c;}
 f[k]=(f[k]||0)+1;addNews(o.n+(o.max>1?'を 1 室ふやしました(いま '+f[k]+' 室)':'をつくりました')+'。');save();render();};
window.facSet=function(k,v){facS()[k]=v;save();render();};
window.keTab=function(t){UI.keT=t;render();try{const p=document.querySelector('.pvb');if(p)p.scrollTop=0;else scrollTo(0,0);}catch(e){}};
function loanBox(){const L=loans();return '<div class="pn"><h2>借り入れ<span class="sub">'+(L.length?'残り '+man(L.reduce((s,l)=>s+l.rest,0)):'いまはありません')+'</span></h2>'+
 (L.length?'<table class="kstb"><tr><th>借りた先</th><th>残り</th><th>利息(年)</th><th>場所ごとの返済</th><th>あと</th></tr>'+L.map(l=>'<tr><td>'+esc(LSRC[l.src].n)+(l.why?'<br><span class="kssm">'+esc(l.why)+'</span>':'')+'</td><td class="r">'+man(l.rest)+'</td><td class="r">'+(l.rate*100).toFixed(1)+'%</td><td class="r">'+man(pay1(l))+'</td><td>'+l.left+' 場所</td></tr>').join('')+'</table>':'')+
 '<p class="kaku kssm" style="margin:6px 0">借りられるのは あと 銀行 '+man(loanLim('bank'))+'・建物を担保に '+(G.bld&&G.bld.k==='own'?man(loanLim('tanpo')):'(自前の建物がないので借りられません)')+'・後援者 '+((G.sup||0)>=300?man(loanLim('tani')):'(後援会 300 人から)')+'。返済は場所ごとに支出に入ります。払えないと資金がマイナスになり、マイナスが 2,000 万円をこえると部屋を閉じることになります。利率・上限は推定です。</p>'+
 '<div class="btns"><button class="btn main" onclick="loanOpen()">借りる</button>'+(L.length?'<button class="btn" onclick="loanRepay()">まとめて返す</button>':'')+'</div></div>';}
let LO={src:'bank',amt:1000,y:5,why:''};
window.loanOpen=function(why,need){LO={src:'bank',amt:1000,y:5,why:why||''};if(need){const lack=Math.max(500,Math.ceil((need-Math.max(0,G.money))/500)*500);LO.amt=lack;}loanDraw();};
window.loanSet=function(k,v){LO[k]=v;loanDraw();};
function loanDraw(){const lim=loanLim(LO.src);const n=LO.y*6,r=LSRC[LO.src].r;const amt=LO.amt;const p1=Math.round(amt/n)+Math.round(amt*r/6);let it=0,rest=amt;for(let i=0;i<n;i++){it+=Math.round(rest*r/6);rest-=amt/n;}
 const net=G.fin?G.fin.net:0;const m=mgr();const ok=amt<=lim&&amt>0;
 const say=!m?'':net-p1>0?(net-p1>net*.5?'いまの収入なら無理なく返せます。':'返せますが、もうけはかなり減ります。'):'いまの収入では返済が苦しくなります。ほかの出費を減らすか、期間を長くしましょう。';
 const why=LO.why.startsWith('fac:')?FAC[LO.why.slice(4)].n+'を広げる':LO.why.startsWith('f2:')?F2[LO.why.slice(3)].n+'をつくる':'';
 openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>お金を借りる'+(why?'('+why+')':'')+'</h2><label class="kaku">借りる先</label><div class="ksopt">'+
  Object.keys(LSRC).map(k=>{const l=loanLim(k);return '<div class="'+(LO.src===k?'on':'')+(l<=0?' off':'')+'" onclick="'+(l>0?'loanSet(\'src\',\''+k+'\')':'')+'"><b>'+LSRC[k].n+'</b>利息 年 '+(LSRC[k].r*100).toFixed(1)+'%(推定)<br>'+(l>0?'あと '+man(l)+' まで':k==='tanpo'?'自前の建物がある部屋だけ':k==='tani'?'後援会 300 人から':'いまは借りられません')+(k==='tani'?'<br><span class="kssm">返済のときに資金がマイナスだと、後援会が減る</span>':'')+'</div>';}).join('')+'</div>'+
  '<label class="kaku">借りる金額</label><div class="btns">'+[500,1000,3000,5000,10000].concat(LO.amt%500===0&&[500,1000,3000,5000,10000].indexOf(LO.amt)<0?[LO.amt]:[]).sort((a,b)=>a-b).map(v=>'<button class="btn sm'+(LO.amt===v?' main':'')+'" '+(v>lim?'disabled':'')+' onclick="loanSet(\'amt\','+v+')">'+man(v)+'</button>').join('')+'</div>'+
  '<label class="kaku">返す期間</label><div class="btns">'+[3,5,10].map(y=>'<button class="btn sm'+(LO.y===y?' main':'')+'" onclick="loanSet(\'y\','+y+')">'+y+' 年('+y*6+' 場所)</button>').join('')+'</div>'+
  '<div class="ksbx"><table class="kstb"><tr><td>場所ごとの返済(はじめ)</td><td class="r"><b>約 '+man(p1)+'</b>(元金 '+man(Math.round(amt/n))+'+利息)</td></tr><tr><td>利息の合計</td><td class="r">約 '+man(Math.round(it))+'</td></tr><tr><td>前の場所の差し引きとくらべて</td><td class="r">'+(net>=0?'+':'')+man(net)+' → '+(net-p1>=0?'+':'')+man(net-p1)+'</td></tr></table>'+
  (m?'<p class="kaku" style="margin:6px 0 0;font-size:14px"><b>'+esc(m.n)+'</b>「'+say+'」</p>':'')+'</div>'+
  '<div class="btns"><button class="btn main" '+(ok?'':'disabled')+' onclick="loanDo()">'+man(amt)+'を借りる'+(why?'('+why+')':'')+'</button><button class="btn" onclick="closeM()">やめる</button></div>'+(ok?'':'<p class="kaku kssm" style="color:#e8806a">この先からは、その金額を借りられません。</p>'));}
window.loanDo=function(){const lim=loanLim(LO.src);if(LO.amt<=0||LO.amt>lim)return;const n=LO.y*6;const why=LO.why;
 loans().push({src:LO.src,amt:LO.amt,rest:LO.amt,rate:LSRC[LO.src].r,n:n,left:n,b0:G.bnum,why:why.startsWith('fac:')?FAC[why.slice(4)].n+'を広げる':why.startsWith('f2:')?F2[why.slice(3)].n+'をつくる':''});
 G.money+=LO.amt;addNews(LSRC[LO.src].n+'から '+man(LO.amt)+' を借りました('+LO.y+' 年で返す)。');closeM();
 if(why.startsWith('fac:')){const k=why.slice(4);if(G.money>=FCOST[G.fac[k]]){upFac(k);return;}}
 if(why.startsWith('f2:')){const k=why.slice(3);if(G.money>=F2[k].c){f2Buy(k);return;}}
 save();render();};
window.loanRepay=function(){const L=loans();const t=L.reduce((s,l)=>s+l.rest,0);if(!t)return;if(G.money<t){alertM('資金が足りません','まとめて返すには '+man(t)+' が必要です。');return;}
 openM('<h2>借り入れをまとめて返しますか?</h2><p class="kaku">残り '+man(t)+' を、いま全部返します(この先の利息はかかりません)。</p><div class="btns"><button class="btn main" onclick="loanRepay2()">返す</button><button class="btn" onclick="closeM()">やめる</button></div>');};
window.loanRepay2=function(){const t=loans().reduce((s,l)=>s+l.rest,0);G.money-=t;G.loans=[];addNews('借り入れ '+man(t)+' をまとめて返しました。');closeM();save();render();};
const pal=['#c9a24a','#7fa8d8','#8fd08f','#d88fb8','#e8a86a','#9a8f7a'];
const bars=(L,tot)=>{if(!L||!tot)return '';const T=L.slice().sort((a,b)=>b[1]-a[1]);const top=T.slice(0,5);const rest=T.slice(5).reduce((s,x)=>s+x[1],0);if(rest)top.push(['そのほか',rest]);
 return '<div class="ksbar">'+top.map((x,i)=>'<span style="width:'+(x[1]/tot*100)+'%;background:'+pal[i]+'"></span>').join('')+'</div><div class="kslg">'+top.map((x,i)=>'<span><i style="background:'+pal[i]+'"></i>'+esc(x[0].replace(/\(.*$/,''))+' '+man(x[1])+'</span>').join('')+'</div>';};
function chart(){const H=(G.mh||[]).slice(-30);if(H.length<2)return '<p class="kaku kssm">場所を重ねると、ここに資金の移り変わりが出ます。</p>';
 const mx=Math.max(1000,...H),mn=Math.min(-2000,...H);const W=600,Ht=170,x=i=>50+i*(W-60)/(H.length-1),y=v=>10+(mx-v)/(mx-mn)*(Ht-30);
 const step=Math.pow(10,Math.floor(Math.log10((mx-mn)/4)));const st=Math.ceil((mx-mn)/4/step)*step;let g='';for(let v=Math.ceil(mn/st)*st;v<=mx;v+=st)g+='<line x1="50" x2="'+W+'" y1="'+y(v)+'" y2="'+y(v)+'" stroke="#4a3f2c"/><text x="44" y="'+(y(v)+4)+'" text-anchor="end">'+man(v)+'</text>';
 return '<svg viewBox="0 0 '+W+' '+Ht+'" style="width:100%;height:auto"><g font-size="10" fill="#bfae86">'+g+'<line x1="50" x2="'+W+'" y1="'+y(-2000)+'" y2="'+y(-2000)+'" stroke="#e8806a" stroke-dasharray="4 3"/><text x="'+W+'" y="'+(y(-2000)-4)+'" text-anchor="end" fill="#e8806a">−2,000万円で部屋を閉じる</text><text x="50" y="'+(Ht-4)+'">'+H.length+' 場所前</text><text x="'+W+'" y="'+(Ht-4)+'" text-anchor="end">いま</text></g><polyline fill="none" stroke="#f0d68a" stroke-width="2.5" points="'+H.map((v,i)=>x(i)+','+y(v)).join(' ')+'"/></svg>';}
function sumTab(){const F=G.fin;const yl=(G.yfin||[]).slice(-1)[0];const yn=G.yacc?(G.yacc.i||0)-(G.yacc.o||0):0;const tax=typeof taxY==='function'&&yn>150?Math.round(taxY(yn-150)):0;const L=loans();const lr=L.reduce((s,l)=>s+l.rest,0);
 let h='<div class="kssum"><div><small>いまの資金</small><b class="'+(G.money<0?'m':'')+'">'+man(G.money)+'</b><i>'+(lr?'借り入れ残り '+man(lr):'借り入れなし')+'</i></div>'+
  '<div><small>前の場所の差し引き</small>'+(F?'<b class="'+(F.net>=0?'p':'m')+'">'+(F.net>=0?'+':'')+man(F.net)+'</b><i>収入 '+man(F.tin)+'・支出 '+man(F.tout)+'</i>':'<b>—</b><i>場所が終わると出ます</i>')+'</div>'+
  '<div><small>今年ここまで</small><b class="'+(yn>=0?'p':'m')+'">'+(yn>=0?'+':'')+man(yn)+'</b><i>'+(tax?'年末に税金 約 '+man(tax)+'(推定)':yl?'去年 '+(yl.i-yl.o>=0?'+':'')+man(yl.i-yl.o):'')+'</i></div></div>';
 const a=keAdv();h+='<div class="pn"><h2>'+(a.m?'マネージャーの助言':a.who?'おかみさんのひとこと':'経営の助言')+'</h2>';
 if(a.m)h+='<div class="kswho"><b>'+esc(a.who)+'</b>マネージャー・事務 '+a.m.sk.jim+'・営業 '+a.m.sk.eig+'(場所ごとに見直します)</div>';
 h+=(a.L.length?a.L.map(x=>'<div class="ksadv"><span class="ic '+x[0]+'">'+(x[0]==='g'?'○':'!')+'</span><div class="t"><b>'+esc(x[1])+'</b><br>'+esc(x[2])+'</div>'+(x[3]?'<button class="btn sm'+(x[0]==='r'?' main':'')+'" onclick="'+(x[3]==='pros'?'UI.view=\'scout\';render()':'keTab(\''+x[3]+'\')')+'">'+({oka:'お金を見る',fac:'施設を見る',pros:'新弟子を見る'}[x[3]])+'</button>':'')+'</div>').join(''):'<p class="kaku">'+(a.none?'マネージャーを雇うと、お金の見通しや施設のことを助言してくれます(「スタッフ」から)。':'いまは特に気になることはありません。')+'</p>')+
  '<p class="kaku kssm" style="margin:6px 0 0">助言は実際の数字から。事務と営業が高いマネージャーほど、気づくことが増え、先の見通し(閉じる線までの場所の数・年末の税金)まで出します(推定)。急ぎの助言は、番付発表のときに部屋の知らせにも出ます。</p></div>';
 if(F)h+='<div class="pn"><h2>前の場所のお金の出入り</h2><div class="kssm">収入 '+man(F.tin)+'</div>'+bars(F.in,F.tin)+'<div class="kssm" style="margin-top:8px">支出 '+man(F.tout)+'</div>'+bars(F.out,F.tout)+'</div>';
 h+='<div class="pn"><h2>資金の移り変わり<span class="sub">場所ごと</span></h2>'+chart()+'</div>';return h;}
const TABS=[['sum','まとめ'],['oka','お金'],['fac','施設'],['sup','後援会・評判'],['ich','部屋と一門']];
const k0=keieiHTML;keieiHTML=function(){const h=k0();let d;try{d=document.createElement('div');d.innerHTML=h;}catch(e){return h;}
 try{for(let n=0;n<3;n++)[...d.children].forEach(p=>{if(!p.matches('.pn,.grid2'))return;[...p.children].filter(c=>c.matches('.pn,.grid2')&&c.querySelector('h2')).reverse().forEach(c=>p.after(c));});
  /* grid2 の中の欄をばらす */[...d.querySelectorAll(':scope > .grid2')].forEach(g=>{[...g.children].reverse().forEach(c=>g.after(c));g.remove();});
  const t=c=>(((c.querySelector('h2')||{}).childNodes||[])[0]||{}).textContent||'';
  const grp=c=>{const s=t(c).trim();if(/^部屋の施設/.test(s))return 'drop';if(/^前の場所の収支/.test(s))return 'oka';if(/^評判と後援会/.test(s))return 'sup';if(/^部屋の建物/.test(s))return 'fac';if(!s)return /設定/.test(c.textContent)?'drop':'ich';return 'ich';};
  let T=UI.keT;if(!TABS.some(x=>x[0]===T))T='sum';
  let out='<div class="krt">'+TABS.map(x=>'<button class="'+(x[0]===T?'on':'')+'" onclick="keTab(\''+x[0]+'\')">'+x[1]+'</button>').join('')+'</div>';
  if(T==='sum')out+=sumTab();else if(T==='fac')out+=facTab();else if(T==='oka')out+=loanBox();
  [...d.children].forEach(c=>{if(grp(c)===T)out+=c.outerHTML;});return out;
 }catch(e){try{sysLog('エラー','経営タブ:'+(e&&e.message||e));}catch(z){}return h;}};
})();
</script><style>
.kssum{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:4px 0 8px}.kssum div{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:8px 12px}.kssum small{display:block;font:12px var(--kaku);opacity:.8}.kssum b{font:bold 26px var(--min);color:#f0d68a}.kssum b.p{color:#8fd08f}.kssum b.m{color:#e8806a}.kssum i{display:block;font-style:normal;font-size:12px;opacity:.75}
.ksbar{display:flex;height:22px;border-radius:4px;overflow:hidden;margin:4px 0 2px}.ksbar span{display:block;height:100%}.kslg{display:flex;flex-wrap:wrap;gap:4px 12px;font:12px var(--kaku)}.kslg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}
.ksadv{display:flex;gap:10px;align-items:flex-start;border-top:1px dotted #4a3f2c;padding:8px 0}.ksadv .ic{flex:none;width:26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:bold 14px var(--kaku)}.ksadv .ic.r{background:#7a1d10;color:#fff}.ksadv .ic.y{background:#c9a24a;color:#1d1a16}.ksadv .ic.g{background:#3f6b4a;color:#fff}.ksadv .t{flex:1;font:14px/1.6 var(--kaku)}.ksadv .t b{font-size:15px}.ksadv .btn{flex:none}
.kswho{display:flex;gap:10px;align-items:center;margin-bottom:4px;font:13px var(--kaku);opacity:.85}.kswho b{font:bold 15px var(--min);opacity:1}
.kstb{width:100%;border-collapse:collapse;font:14px var(--kaku)}.kstb td,.kstb th{padding:5px 8px;border-bottom:1px solid #4a3f2c;text-align:left}.kstb th{color:#e0b44a;font-weight:normal;font-size:13px}.kstb td.r{text-align:right}
.kssm{font-size:12px;opacity:.75}.ksbx{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:10px 12px;margin:8px 0}
.ksopt{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:6px 0}.ksopt div{border:1px solid #6b5a33;border-radius:6px;padding:8px 10px;font:13px/1.5 var(--kaku);cursor:pointer}.ksopt div.on{border-color:#e0b44a;background:rgba(201,162,74,.12)}.ksopt div.off{opacity:.45;cursor:default}.ksopt b{font:bold 16px var(--min);display:block}
.fgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}.fcd{display:flex;gap:10px;border:1px solid #6b5a33;border-radius:6px;padding:8px;background:rgba(20,16,12,.6)}.fcd.new{border-style:dashed}.fcd .fpi{flex:none;width:120px;height:80px;border-radius:4px;background:#1a1611;object-fit:cover}.fcd .fb{flex:1;min-width:0;font:13px/1.5 var(--kaku)}.fcd .fb>b{font:bold 17px var(--min)}.fdot{color:#e0b44a;letter-spacing:1px;margin-left:4px}.fcd .facn{font-size:12px}
.ksh3{margin:12px 0 4px;font:bold 16px var(--min);color:#e0b44a}.fset{display:grid;grid-template-columns:1fr 1fr;gap:10px}.fset>div{border:1px solid #6b5a33;border-radius:6px;padding:8px 10px;font:14px var(--kaku)}
@media(max-width:700px){.kssum,.ksopt,.fgrid,.fset{grid-template-columns:1fr}.fcd .fpi{width:90px;height:60px}}</style>
