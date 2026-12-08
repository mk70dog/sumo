/* v481 海外スカウトを「1 週間の旅 → 次の週に報告」に(ダルマさん「すぐに結果が出て面白くない。海外視察は一週間かかるので一週間後に結果を表示。結果の内容ももう少し詳しく、バリエーションが欲しい」→ 見本 fs2 →「実施」)。
 出発した週は留守(5 日。v477 と同じ)。週を進めると報告が届く:旅の日記(1〜5 日目)、会った子ひとりずつの札(力の特徴・家族の気持ち・よその部屋・行った人の見立て)、現地のつながり。
 つながり(G.fsCon[国]、0〜3)があると、次に同じ国へ行ったとき見つかりやすい。日記の文・家族・つながりの効き目は推定。実在の人物の名前は出さない。 */
(function(){
 const DAYS=5;
 const pk=a=>a[Math.floor(Math.random()*a.length)];
 const mon=()=>{try{return MONTH[(G.bnum-1)%6];}catch(e){return 0;}};
 const winter=()=>[1,3,11].includes(mon()),summer=()=>[7,9].includes(mon());
 /* 国ごとの日記の材料。{K}=つながりの人 */
 const D={
  mn:{city:'ウランバートル',con:['ウランバートルのジムの会長','地方の学校の体育の先生','元力士の通訳','日本語学校の先生'],
   d1:['ウランバートルに着いた。空港で元力士の通訳と落ち合った。','ウランバートルに着いた。日本語学校の先生が車を出してくれた。','{K}が空港まで迎えに来てくれた。まずは羊の料理でもてなされた。'],
   d2:['市内の高校の柔道部とレスリング部を回った。体の大きい子が多い。','モンゴル相撲(ブフ)の道場を見学。腰の強い子がそろっている。','バスケットボール部に背の高い子がいると聞いて、体育館をのぞいた。'],
   d3w:['地方の大会へ向かったが、大雪で道が閉ざされた。宿で一日待つ。','零下 30 度の朝。草原の村の道場で、子どもたちが湯気を立てて組み合っていた。'],
   d3s:['ナーダム(夏の祭り)の地方の大会を見た。決勝まで残った少年の足腰が目についた。','草原の祭りの相撲を見た。土の上で裸足の子が大人を投げていた。'],
   d3:['地方の町の大会を見た。押しの強い子が一人、目についた。','郊外のゲルの村へ。牧畜を手伝う子の体つきが見事だった。','市場で荷物を運ぶ少年の力に通訳が目をとめた。'],
   no:['目当ての子は、もう日本の高校へ相撲留学が決まっていた。','大会が延期になり、会えるはずの子たちに会えなかった。','よさそうな子は、もうよその部屋の親方が押さえていた。','家族に「遠い国へはやれない」と断られた。']},
  eu:{city:'トビリシ',con:['柔道クラブのコーチ','レスリング協会の役員','元力士の通訳','日本大使館の知り合い'],
   d1:['トビリシに着いた。元力士の通訳が空港まで来てくれた。','キーウに着いた。柔道クラブのコーチが駅で待っていた。','ソフィアに着いた。{K}が古い車で迎えに来てくれた。'],
   d2:['レスリングの道場を 2 つ回った。体の強い子は多いが、みんなオリンピックを目指している。','柔道クラブの練習を見た。組み手の強い子がいる。','重量挙げのジムをのぞいた。力はすごいが、体が硬い。'],
   d3w:['雪の中、山あいの村まで車で 4 時間。村いちばんの力持ちに会いに行った。','雪で飛行機が遅れ、半日空港で足止め。待合室で地元のレスリングのコーチと知り合った。'],
   d3s:['夏の国民的なレスリング大会(チダオバの大会)を見た。投げの鋭い子がいた。'],
   d3:['柔道の地方大会。決勝で負けた子の粘り腰に目がとまった。','レスリングの国内大会。重い階級の若手に話しかけた。','学校の体育館で、通訳の知り合いの息子に会った。'],
   no:['いい子はいたが、オリンピックを目指したいと断られた。','大会の日程が変わって、目当ての子に会えなかった。','家族に「日本の言葉も食べ物も心配だ」と断られた。','よその部屋の親方が先に来て、話をまとめていた。']},
  us:{city:'ホノルル',con:['ハワイの相撲クラブの世話役','高校のフットボールのコーチ','日系人会の人','元力士の通訳'],
   d1:['ホノルルに着いた。日系人会の人が空港でレイをかけてくれた。','ホノルルに着いた。{K}が出迎えてくれた。'],
   d2:['高校のアメリカンフットボールの練習を見た。体の大きい選手ばかりだ。','相撲クラブの稽古を見学。日系の子が多い。','レスリング部の練習を見た。体重 130 キロの高校生がいた。'],
   d3w:['大雨で練習が中止。日系人会の集まりで相撲の話をした。','風が強く、島をわたる飛行機が欠航。一日、浜辺の公園で走る高校生を眺めた。'],
   d3s:['夏のアマチュア相撲大会を見た。体の大きい子が、技はないが前へ出ていた。'],
   d3:['ほかの島の高校まで飛行機で行った。','ラグビーの試合を見た。当たりの強い子がいた。','相撲クラブの大会。勝ち上がった子は家族そろって応援に来ていた。'],
   no:['大きい子はいたが、みんな大学のフットボールを目指していた。','家族に「日本の生活はきびしすぎる」と断られた。','目当ての子は、もう大学の奨学金が決まっていた。']},
  br:{city:'サンパウロ',con:['日系の相撲クラブの会長','日本人会の人','柔道の先生','元力士の通訳'],
   d1:['サンパウロに着いた。日系の相撲クラブの会長が迎えてくれた。','サンパウロに着いた。日本人会の人が案内してくれた。'],
   d2:['日系の相撲クラブの稽古を見た。土俵があって驚いた。','柔道の道場を回った。体の大きい子が多い。','日本人会の運動会で、力持ちの少年を紹介された。'],
   d3w:['雨季の大雨で道が水びたし。クラブの子たちと雨やどりしながら話した。','大雨で大会が一日のびた。その間に、クラブの子の家でシュラスコをごちそうになった。'],
   d3s:['南米の相撲大会を見た。決勝の子は日系三世だった。'],
   d3:['内陸の日系の町まで車で 6 時間。小さな土俵で稽古していた。','ブラジル全国の相撲大会を見た。','サッカーの盛んな町で、体の大きいゴールキーパーに声をかけた。'],
   no:['よさそうな子は、家族の店を継ぐことになっていた。','大会が延期になり、目当ての子に会えなかった。','家族に「地球の反対側は遠すぎる」と断られた。']},
  sa:{city:'マニラ',con:['日本人会の人','柔道の先生','バスケットボールのコーチ','現地の旅行会社の人'],
   d1:['マニラに着いた。蒸し暑い。日本人会の人が迎えてくれた。','バンコクに着いた。{K}が空港で待っていた。','ジャカルタに着いた。渋滞で宿まで 3 時間かかった。'],
   d2:['バスケットボールの学校の大会を見た。背の高い子が多い。','柔道の道場を回った。体は小さいが、すばしこい。','ムエタイのジムをのぞいた。足腰は強いが、体が軽い。'],
   d3w:['大雨の季節。学校が休みで、子どもたちに会えない日もあった。','台風が近づき、外に出られなかった。宿の主人の甥が力自慢だと聞いた。'],
   d3s:['暑さで練習は夕方から。夕方の道場で、がっちりした子を見つけた。'],
   d3:['田舎の町の祭りで、力くらべをしていた若者に声をかけた。','漁村で網を引く少年の体つきが見事だった。','レスリング部の練習を見た。'],
   no:['体の大きい子が見つからなかった。','家族に「家の仕事を手伝ってほしい」と断られた。','目当ての子は、もう別の国のクラブに入っていた。']},
  ca:{city:'アルマトイ',con:['レスリング協会の役員','内モンゴルの体育学校の先生','元力士の通訳','日本語学校の先生'],
   d1:['アルマトイに着いた。山がきれいだ。{K}が迎えてくれた。','フフホト(内モンゴル)に着いた。体育学校の先生が案内してくれた。','ビシュケクに着いた。元力士の通訳と落ち合った。'],
   d2:['レスリングの体育学校を回った。技の切れる子が多い。','柔道の道場を見た。組み手がうまい。','民族の格闘技の道場を見学した。'],
   d3w:['大雪で移動ができず、通訳の家で過ごした。そこで近所の力持ちの話を聞いた。','吹雪の中、体育学校の寮へ。寒い体育館で黙々と稽古する子がいた。'],
   d3s:['夏の祭りの格闘技の大会を見た。投げのうまい子がいた。'],
   d3:['地方の大会へ。レスリングで負けなしの子がいた。','草原の村の祭りで、若者の力くらべを見た。','体育学校の寮で、相撲の映像を見せた。目を輝かせた子がいた。'],
   no:['よさそうな子は、軍の体育学校に入ることが決まっていた。','大会が中止になり、会えなかった。','家族に「一人息子なので遠くへはやれない」と断られた。']}};
 const D5=['よその部屋の親方も来ていたと聞いた。急いで帰る。','帰りの空港で、もらった名刺を整理した。','最後の夜、つながりのできた人たちと食事をした。','帰りの飛行機で、会った子のことを手帳に書いた。'];
 const FAM=[['乗り気','父は乗り気、母も「行っておいで」と言った',18,''],['迷い','家族は「少し考えさせてほしい」',0,'y'],['迷い','父は乗り気、母は「遠すぎる」と泣いた',-5,'y'],['反対','家族は反対。本人だけが「行きたい」と言っている',-15,'r']];
 const TR=[['str','力が強い'],['kos','腰が重い'],['exp','当たりが速い'],['flx','体が柔らかい'],['end','スタミナがある'],['nag','投げがうまい'],['ash','足技が出る'],['gam','負けん気が強い'],['tos','闘志がある']];
 const traits=r=>{const a=r.a||{};const L=TR.filter(([k])=>a[k]!=null).sort((x,y)=>a[y[0]]-a[x[0]]).slice(0,2).map(x=>x[1]);if(r.ht>=188)L.push('背が高い');if(r.w>=130)L.push('体が大きい');return L.slice(0,3);};
 const opin=(p,mk)=>{let v=0;try{v=potOf(p.r);}catch(e){v=10;}v+=(Math.random()-.5)*Math.max(0,16-mk)*.35;
  return v>=13?pk(['「これは化ければ大きい。3 年はかかるが、関取も夢ではない」','「体の芯が違う。じっくり育てたい」']):v>=10?pk(['「押しは素人だが、腰の重さは本物」','「地道にやれば十両も見えてくる」']):pk(['「体はあるが、相撲はこれから。気持ちは強い」','「すぐには難しい。だが本人のやる気はある」']);};
 /* 出発 */
 window.fsGo=function(){return fsGo2();};
 let SELc='mn',SELw='oy';
 const ui0=fsUI;fsUI=function(c,w){if(c)SELc=c;if(w!=null)SELw=w;if(G.fsT){alertM('いま海外に出かけています',G.fsT.nm+'が'+G.fsT.cn+'へ出かけています。来週戻ります。');return;}return ui0.apply(this,arguments);};
 window.fsGo2=function(){const C=FSC.find(x=>x.k===SELc)||FSC[0];if(G.fsT||frSlot()||G.phase!=='train'||G.money<C.c)return;
  const cos=(G.staff||[]).filter(s=>s.role==='co');let nm,mk;
  if(SELw==='oy'){if(!(oyD()===0&&!(G.tmp&&G.tmp.away)))return;nm='親方';mk=me().oy.meki||10;addOyD(DAYS,'海外スカウト('+C.n+')');}
  else{const s=cos.find(x=>String(x.sid)===String(SELw));if(!s||coD(s.sid)!==0)return;nm='部屋付き親方の'+s.n;mk=s.sk.meki||8;addCoD(s.sid,DAYS,'海外スカウト('+C.n+')');}
  G.money-=C.c;G.fsT={k:C.k,cn:C.n,c:C.c,w:SELw,nm:nm,mk:mk,wn:G.wn,b:G.bnum,wk:G.wk};
  addNews('海外スカウト:'+nm+'が'+C.n+'へ出発しました(旅費 '+C.c+' 万円)。来週戻ります。');save();closeM();render();
  alertM(C.n+'へ出発',nm+'が'+C.n+'へ発ちました。1 週間かけて回り、来週戻って報告します。今週はその分、稽古が手薄になります。');};
 /* 次の週に報告を作る */
 function resolve(){const T=G.fsT;if(!T)return;G.fsT=null;const C=FSC.find(x=>x.k===T.k)||FSC[0],X=D[T.k]||D.mn;
  G.fsCon=G.fsCon||{};const lv=G.fsCon[T.k]||0;
  const w=C.w.slice();const sh=Math.min(w[0]*.8,w[0]*.25*lv);w[0]-=sh;w[2]+=sh*.6;w[1]+=sh*.4;
  let n=0;{let t=w.reduce((a,b)=>a+b,0),x=Math.random()*t;for(let i=0;i<w.length;i++){x-=w[i];if(x<0){n=i;break;}}}
  if(n<3&&Math.random()<Math.max(0,T.mk-10)*.02)n++;
  if(frSlot())n=0;
  const conN=pk(X.con);const fill=s=>s.replace('{K}',conN);
  const kids=[];
  for(let i=0;i<n;i++){try{const p=mkProspect(6);const r=p.r;const home=pk(C.h);r.home=home;
    const HN={ブルガリア:[['ディミタル','イヴァン','ゲオルギ','ストヤン'],['ペトロフ','イワノフ','ディミトロフ','ゲオルギエフ']],フィリピン:[['ホセ','マーク','ジョン','ミゲル','ジェイ'],['サントス','レイエス','ガルシア','クルス','ラモス']],タイ:[['ソムチャイ','アーティット','チャイ','ナロン'],['ブンミー','サクダー','シーサワット','ウォンサー']],インドネシア:[['アディ','ワヤン','ブディ','リズキ'],['プトラ','スリヤ','サプトラ','ヌグロホ']]};
    if(C.nm&&/ハワイ|米国|フィリピン|タイ|インドネシア|ブルガリア/.test(home)){const P=HN[home]||C.nm;p.n=pk(P[0])+'・'+pk(P[1]);}else{try{p.n=nameFor(home==='中国'?'モンゴル':home,true);}catch(e){}}
    if(C.big){r.ht=Math.min(200,r.ht+RI(3,8));r.w=Math.round(r.w+R(10,30));r.wT=Math.max(r.wT,r.w+R(10,40));}
    if(C.str&&r.a&&r.cap){['str','kos'].forEach(k=>{if(r.cap[k]!=null){r.cap[k]=Math.min(20,r.cap[k]+C.str);r.a[k]=Math.min(r.cap[k],(r.a[k]||0)+C.str*.6);}});}
    if(C.tech&&r.a&&r.cap){['tsk','nag','ash'].forEach(k=>{if(r.cap[k]!=null)r.cap[k]=Math.min(20,r.cap[k]+C.tech);});}
    const F=pk(FAM);const riv=Math.random()<.3?1:0;
    p.src='海外スカウト('+C.n+')';p.int=Math.max(0,Math.min(95,(p.int||0)+R(15,30)+F[2]));p.lastV=vWk();p.seenV=1;p.fam=F[0];if(riv)p.riv=(p.riv||0)+1;
    viewPros(p,T.mk);G.pros.push(p);
    kids.push({cid:p.cid,n:p.n,age:Math.floor(p.age),home:home,ht:r.ht,w:Math.round(r.w),tr:traits(r),fam:F,riv:riv,op:opin(p,T.mk)});}catch(e){console.error(e);}}
  /* 日記 */
  const d3=winter()&&X.d3w?X.d3w:summer()&&X.d3s?X.d3s:X.d3;
  const days=[['1 日目',fill(pk(X.d1))],['2 日目',pk(X.d2)],['3 日目',pk(Math.random()<.35?d3:X.d3)]];
  if(n){const k=kids[0];days.push(['4 日目',k.n+'の家へ。'+k.fam[1]+'。']);days.push(['5 日目',k.riv?'よその部屋の親方も来ていたと聞いた。急いで帰る。':pk(D5.slice(1))]);}
  else{days.push(['4 日目',pk(X.no)]);days.push(['5 日目',pk(D5.slice(1))]);}
  /* つながり */
  let gain=null;if(lv<3&&Math.random()<(n?.45:.6)){G.fsCon[T.k]=lv+1;gain=conN;}
  const rep={k:T.k,cn:C.n,nm:T.nm,c:T.c,b:T.b,wk:T.wk,days:days,kids:kids,gain:gain,lv:G.fsCon[T.k]||0,id:Math.random().toString(36).slice(2,8)};
  G.fsRep=rep;G.fsRepNew=1;
  addNews('海外スカウト:'+T.nm+'が'+C.n+'から戻りました。'+(n?n+' 人に会ってきました('+kids.map(k=>k.n).join('・')+')。':'今回は部屋に誘えそうな子はいませんでした。')+(gain?'現地の'+gain+'とつながりができました。':''));}
 ['doWeek','nextCycle'].forEach(fn=>{const f0=window[fn];if(typeof f0!=='function')return;window[fn]=function(){const r=f0.apply(this,arguments);try{if(G.fsT&&(G.wn!==G.fsT.wn||G.phase!=='train'))resolve();}catch(e){console.error(e);}return r;};});
 /* 報告の窓 */
 window.fsRepOpen=function(){const R=G.fsRep;if(!R)return;G.fsRepNew=0;save();
  let h='<h2>海外スカウトの報告 '+esc(R.cn)+'</h2><p class="kaku" style="font-size:12px;opacity:.7">'+esc(R.nm)+' ・ 旅費 '+R.c+' 万円'+(R.b?' ・ '+esc(BASHO[(R.b-1)%6])+'場所 稽古 第 '+R.wk+' 週に出発':'')+'</p><div class="fsd">';
  R.days.forEach(d=>{h+='<div><b>'+d[0]+'</b>'+esc(d[1])+'</div>';});h+='</div>';
  R.kids.forEach(k=>{h+='<div class="fsk"><b class="n">'+esc(k.n)+'</b> '+k.age+' 歳・'+esc(k.home)+'・'+k.ht+'cm '+k.w+'kg<div>'+k.tr.map(t=>'<span class="fst">'+esc(t)+'</span>').join('')+'<span class="fst '+k.fam[3]+'">家族:'+esc(k.fam[0])+'</span>'+(k.riv?'<span class="fst r">よその部屋も声</span>':'')+'</div><div class="op">'+esc(k.op)+'(見立て)</div></div>';});
  h+='<div class="fsg2">'+(R.kids.length?'会った子は新弟子の候補に入れました(会ったことがある扱い)。入門できるのは 1 人だけ(外国出身の枠)。':'今回は部屋に誘えそうな子はいなかった。')+(R.gain?'<br>収穫:<b>現地の'+esc(R.gain)+'とつながりができた</b>(次に'+esc(R.cn)+'へ行くと見つかりやすい。つながり '+R.lv+'/3)':R.lv?'<br>つながり '+R.lv+'/3(次も見つかりやすい)':'')+'</div>';
  h+='<div class="btns" style="margin-top:10px"><button class="btn main" onclick="closeM();render()">OK</button>'+(R.kids.length?'<button class="btn" onclick="closeM();UI.view=\'scout\';render()">新弟子タブへ</button>':'')+'</div>';
  openM(h);render();};
 /* 帯:出かけている/報告が届いた(新弟子タブ・部屋タブ) */
 const bandH=()=>{if(!G)return '';if(G.fsT)return '<div class="pn fsx">✈ '+esc(G.fsT.nm)+'が'+esc(G.fsT.cn)+'へ出かけています(来週戻ります)。今週はその分、稽古が手薄です。</div>';
  if(G.fsRep&&G.fsRepNew)return '<div class="pn fsx on">📮 '+esc(G.fsRep.nm)+'が'+esc(G.fsRep.cn)+'から戻りました。<button class="btn sm" onclick="fsRepOpen()">報告を読む ›</button></div>';return '';};
 const fb0=fsBand;fsBand=function(){let h=fb0.apply(this,arguments);try{h=bandH()+h;if(G.fsRep&&!G.fsRepNew)h=h.replace('海外へスカウトに行く ›</button>','海外へスカウトに行く ›</button><button class="btn sm" onclick="fsRepOpen()">前の報告</button>');}catch(e){}return h;};
 const rd0=render;render=function(){const x=rd0.apply(this,arguments);try{if(UI.view==='home'&&G&&(G.fsT||(G.fsRep&&G.fsRepNew))){const app=document.getElementById('app');if(!app.querySelector('.fsx')){
   const hero=app.querySelector('.hbs.fcover')||(app.querySelector('.hbp.hbt')||{}).parentElement;const w=document.createElement('div');w.innerHTML=bandH();const el=w.firstChild;if(el&&hero&&hero.parentNode)hero.parentNode.insertBefore(el,hero.nextSibling);}}}catch(e){console.error(e);}return x;};
 document.head.insertAdjacentHTML('beforeend','<style>.fsx{padding:10px 14px!important;font-size:14px;border-color:#3d6ea8!important;background:#16213a!important;color:#cfe3ff;margin:10px 0}.fsx.on{border-color:#c9a24a!important;background:rgba(201,162,74,.12)!important;color:inherit;display:flex;gap:10px;align-items:center;flex-wrap:wrap}.fsd>div{display:flex;gap:10px;font-size:14px;line-height:1.6;margin:4px 0}.fsd b{flex:none;width:52px;color:#e7b94a}.fsk{border:1px solid rgba(201,162,74,.35);border-radius:9px;padding:8px 10px;margin-top:8px;font-size:13px;line-height:1.6}.fsk .n{font-size:15px}.fsk .op{font-size:12px;opacity:.75}.fst{display:inline-block;font-size:11px;padding:0 7px;border-radius:8px;margin:2px 4px 0 0;border:1px solid #3c7a48;color:#8fe0a0}.fst.y{border-color:#8a6e2a;color:#f0c860}.fst.r{border-color:#7a4438;color:#e8a090}.fsg2{margin-top:10px;font-size:13px;border-top:1px solid rgba(201,162,74,.25);padding-top:8px}.fsg2 b{color:#8fe0a0}</style>');
})();
