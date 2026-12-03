/* v353 新弟子(候補・アマチュアの選手)の名前を豊かに(ダルマさん「新弟子の名前が似たような名前やみよじが多いのでバリエーションを豊富にする」→「名字を約 500 個 下の名前を約 500個」)
   名字 約 520(多い名字ほど出やすい。上位 13 の人数は名字由来net、それより下は順位からの推定)。出身の都道府県で出やすい名字を 4 倍(秋田・愛知・静岡・大分・富山・石川・沖縄は名字由来net の県別ランキング、ほかは推定)。
   沖縄出身は 85% が沖縄の名字(比嘉・金城・大城…)。沖縄の名字はほかの県ではめったに出ない。
   下の名前 約 500(生まれ年 2000〜2011 年ごろによくある名前。とても多い×6・多い×3・ふつう×1。重みは推定)。
   外国出身は国ごとの名前(モンゴル・ジョージアなど・カザフスタンなど・ブラジルなど・ウクライナなど)。前はどの国もモンゴル風だった。
   いまの候補・アマチュアの選手・弟子の本名と同じ名前は作らない。同じ名字が候補一覧に 2 人いたら選び直す。データは data/names356.json(data/names356_src.py で作る)。 */
(function(){const N=NAMES356;const NAT=Object.keys(N.W);const cache={};
 function wsel(L){let t=0;for(const x of L)t+=x[1];let r=Math.random()*t;for(const x of L){r-=x[1];if(r<=0)return x[0];}return L[L.length-1][0];}
 function seiList(home){if(cache[home])return cache[home];const boost=new Set((N.PB[home]||[]));
  const L=NAT.map(s=>[s,N.W[s]*(boost.has(s)?4:1)]);cache[home]=L;return L;}
 const OKL=N.OKI.map((s,i)=>[s,Math.round(46000*Math.pow(1/(i+1),.6))]);
 function sei(home){if(home==='沖縄'&&Math.random()<.85)return wsel(OKL);return wsel(seiList(home||''));}
 function used(){const S=new Set(),F={};try{(allPK('pros')||[]).forEach(p=>{if(p&&p.n){S.add(p.n);const f=p.n.split(' ')[0];F[f]=(F[f]||0)+1;}});}catch(e){}
  try{(G.ama||[]).forEach(a=>a&&a.n&&S.add(a.n));}catch(e){}try{Object.values(G.R||{}).forEach(r=>r&&r.real&&S.add(r.real));}catch(e){}return [S,F];}
 window.nameFor=function(home,fr){let k='jp';if(fr){try{k=frReg({home:home||''});}catch(e){k='mn';}if(!N.FN[k])k=(k==='cn'||k==='pac')?'eu':'mn';}
  const [S,F]=used();let n='';
  for(let i=0;i<12;i++){if(k==='jp'){const s=sei(home);if((F[s]||0)>=2&&i<10)continue;n=s+' '+wsel(N.G);}
   else{const P=N.FN[k];n=k==='mn'?pick(P[0])+pick(P[1]):pick(P[0])+'・'+pick(P[1]);}
   if(!S.has(n))return n;}
  return n;};
 personName=function(reg){return nameFor(reg===6?'モンゴル':pick(REG[reg>=0&&reg<6?reg:RI(0,5)].p),reg===6);};
 try{FAM.length=0;NAT.forEach(s=>FAM.push(s));}catch(e){}
 const wrapN=(fn,get)=>function(){const x=fn.apply(this,arguments);try{const o=get(x);if(o)o.t.n=nameFor(o.home,o.fr);}catch(e){}return x;};
 mkProspect=wrapN(mkProspect,p=>p&&p.r?{t:p,home:p.r.home,fr:!!p.r.fr}:null);
 mkAma=wrapN(mkAma,a=>a?{t:a,home:a.home,fr:!!a.fr}:null);
 if(typeof mkOsp==='function')mkOsp=wrapN(mkOsp,p=>p&&p.r?{t:p,home:p.r.home,fr:!!p.r.fr}:null);
 if(typeof mkNiseiPros==='function')mkNiseiPros=wrapN(mkNiseiPros,p=>p&&p.r?{t:p,home:p.r.home,fr:!!p.r.fr}:null);
})();
/* v353 ②二人相撲:v352 より前にプレイヤーごとに別々に作られた大会の選手(同じ amaId で体がちがう)を、1 人にそろえる(ダルマさん「2人相撲 同じ新弟子で同一人物だが身長体重が違う」)。
   最初のプレイヤーの候補の体・素質を、ほかのプレイヤーの同じ選手に写す(見立て・関心・見に行った回数はそのまま)。描くときに 1 回調べる。 */
function prosUnify(){if(!G||!G.P||G.P.length<2)return;const first={};
 forP(()=>{(G.pros||[]).forEach(p=>{if(!p||p.amaId==null||!p.r)return;const f=first[p.amaId];
  if(!f){first[p.amaId]=p;return;}
  if(p.r.id!==f.r.id){const h=p.r.h;const r=JSON.parse(JSON.stringify(f.r));r.h=h;r.amaId=p.amaId;p.r=r;p.n=f.n;}});});}
{const r0=render0;render0=function(){try{if(!UI.title)prosUnify();}catch(e){}return r0.apply(this,arguments);};}
