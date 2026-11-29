/* ========== v223 育てる手応え(ダルマさん「ダビスタ・フットボールマネージャーにはハマったが sumo は何かが違う」→ 案 A・B・C →「全部 全てがハマった時は突き抜ける状態にする」)。数字はすべて推定 ==========
 ・A 育て方の設計:力士ごとに「稽古の方針」r.ds.m(std おまかせ/jitsu 実戦で磨く/kiso 基礎で土台/butsu ぶつかりで鍛える/ken 研究と実戦)。
     型(r.tk)・体重の方針(r.wplan)・立ち合い(r.tac.ta)と合わせて、隠れた法則(C)に合うほど伸びる。合い具合 dsF(r) は 0.75〜1.5 倍(土台 0.94、法則 1 つで +0.13〜0.26。ダルマさん「法則の効き目を強める」で 2 倍に)。
     方針は伸びの倍率として効く(毎週の稽古の中身はこれまでどおり)。場所のあと愛弟子の「設計の通信簿」。
 ・B 愛弟子:注目選手(3 人まで)を愛弟子として、毎週の伸び r.wk、場所ごとの力 r.ovH、通信簿、取組はいつも土俵で流す。入門のとき四股名を自分で付けられる(画面)。
 ・C 発見できる法則 LAWS(16):体格・性格・出身・目方・立ち合い・兄弟子・師匠の型と、設計の組み合わせ。強さはゲームごとに 0.6〜1.4 倍(G.lawK)。
     見つけ方:番付発表のとき、効いているのにまだ知らない法則を、目利きに応じて師匠がほのめかす(ヒント)。場所のあと、法則が合っていてよく伸びた力士がいれば
     「育成ノート」に書き込まれる(発見)。部屋ごとに h.law={id:0|1|2}。
 ・伸びしろ:設計がかみ合っている 27 歳以下の力士は、伸びの上限が毎週 0.03×(合い具合−1) ずつ上がる(合い具合 1.3 なら 1 年で約 +0.3)。合っていなければ下がる。
 ・突き抜ける:愛弟子で、設計の合い具合 1.35 以上、発見した法則が 2 つ以上合っていて、その場所よく伸びた(力 +0.07 以上) 25 歳以下の力士は、8% で「突き抜ける」
     (一生に一度。伸びの上限が全分野 +1.5、3 場所のあいだ伸び ×1.4)。物語の行とまど。 */
function dsP(r){return r.tk&&r.tk.p?r.tk.p:tkNat(r);}
function dsM(r){return (r.ds&&r.ds.m)||'std';}
function dsTa(r){return (r.tac&&r.tac.ta)||'任';}
function dsKyo(r){try{const h=G.heya[r.h];const p=(h.kyo||[]).find(x=>x.b===r.id);if(!p)return false;const a=G.R[p.a];return !!(a&&!a.ret&&a.tk&&r.tk&&a.tk.p===r.tk.p);}catch(e){return false;}}
function dsOy(r){const t=(G.heya[r.h]||{}).oyT;const p=dsP(r);return t==='押'?p==='O':t==='四'?(p==='R'||p==='L'||p==='X'):t==='技'?p==='W':false;}
const LAWS=[
 {id:'hikui',n:'背が低めで目方のある子は、押し相撲で生きる',h:'「この子は低い重心が武器になりそうだ…」',c:r=>(r.ht||180)<179&&(r.w||140)>=140,m:r=>dsP(r)==='O',v:0.256},
 {id:'nagai',n:'長身の子は、四つで懐の深さを生かす',h:'「この背丈なら、まわしを取ったほうが…」',c:r=>(r.ht||180)>=186,m:r=>dsP(r)==='R'||dsP(r)==='L',v:0.192},
 {id:'karui',n:'目方の軽い子は、業師で生きる',h:'「この子は正面からぶつかるより…」',c:r=>(r.w||140)<128,m:r=>dsP(r)==='W',v:0.256,bad:r=>dsP(r)==='O',bv:-0.128},
 {id:'makezu',n:'負けず嫌いは、ぶつかりで鍛えるほど伸びる',h:'「あいつは厳しくされるほど燃えるな…」',c:r=>r.per==='負けず嫌い',m:r=>dsM(r)==='butsu',v:0.224},
 {id:'sensai',n:'繊細な子は、基礎を丁寧に積ませる',h:'「あの子に荒っぽい稽古は向かないかもしれん…」',c:r=>r.per==='繊細',m:r=>dsM(r)==='kiso',v:0.224,bad:r=>dsM(r)==='butsu',bv:-0.192},
 {id:'reisei',n:'冷静な子は、研究で化ける',h:'「よく相手を見ている子だ。頭を使わせると…」',c:r=>r.per==='冷静',m:r=>dsM(r)==='ken',v:0.224},
 {id:'majime',n:'真面目な子は、基礎で土台を作る',h:'「言われたことを黙々とやる子は…」',c:r=>r.per==='真面目',m:r=>dsM(r)==='kiso',v:0.16},
 {id:'akarui',n:'明るい子は、申し合いの数で伸びる',h:'「あいつは相撲を取るのが楽しくて仕方ないらしい…」',c:r=>r.per==='明るい',m:r=>dsM(r)==='jitsu',v:0.192},
 {id:'chusotsu',n:'中学を出てすぐの子は、最初の 2 年を基礎に',h:'「まだ体ができていない。焦らずに…」',c:r=>r.kind==='中学'&&(G.bnum-(r.join||0))<12,m:r=>dsM(r)==='kiso',v:0.256,bad:r=>dsM(r)==='jitsu',bv:-0.128},
 {id:'gakusei',n:'学生出身は、実戦で磨く',h:'「相撲はもうできている。あとは場数か…」',c:r=>r.kind==='大学'||r.kind==='社会人',m:r=>dsM(r)==='jitsu',v:0.192},
 {id:'judo',n:'柔道出身の子は、四つと投げで生きる',h:'「組んだときの足さばきがいい…」',c:r=>!!(r.osp&&r.osp.s==='柔道'),m:r=>dsP(r)==='R'||dsP(r)==='L',v:0.224},
 {id:'wres',n:'レスリング出身の子は、出足の押しで生きる',h:'「低く入る出足は、ほかの子にない…」',c:r=>!!(r.osp&&r.osp.s==='レスリング'),m:r=>dsP(r)==='O',v:0.192},
 {id:'zoryo',n:'体の細い子は、まず目方を増やす',h:'「まだ目方が足りんな…」',c:r=>(r.w||140)<(r.wT||150)-15,m:r=>r.wplan===2,v:0.16,bad:r=>r.wplan===0,bv:-0.128},
 {id:'makkou',n:'押し相撲の子は、真っ向から当たらせる',h:'「押しで行くなら、立ち合いは…」',c:r=>dsP(r)==='O',m:r=>dsTa(r)==='真',v:0.128,bad:r=>dsTa(r)==='変',bv:-0.16},
 {id:'aniki',n:'同じ型の兄弟子がいると、型が早く身につく',h:'「兄弟子の相撲をよく見ている…」',c:r=>dsKyo(r),m:r=>true,v:0.128},
 {id:'shisho',n:'師匠と同じ型の子は、教えが通りやすい',h:'「わしの相撲と同じ型なら、教えやすいんだが…」',c:r=>true,m:r=>dsOy(r),v:0.096}];
function lawK(id){G.lawK=G.lawK||{};if(G.lawK[id]==null)G.lawK[id]=Math.round(R(.6,1.4)*100)/100;return G.lawK[id];}
function dsLaws(r){const L=[];for(const w of LAWS){let c=false;try{c=w.c(r);}catch(e){}if(!c)continue;let st=0;try{if(w.m(r))st=1;else if(w.bad&&w.bad(r))st=-1;}catch(e){}if(st)L.push([w,st]);}return L;}
function dsF0(r){let f=.94;for(const [w,st] of dsLaws(r))f+=(st>0?w.v:w.bv)*lawK(w.id);return cl(f,.75,1.5);}
function dsF(r){if(!isPH(r.h))return 1;let f=dsF0(r);if(r.kak&&G.bnum<=r.kak)f*=1.4;return f;}
/* 設計が合っていない(合わない法則が効いている)と:けがをしやすい(稽古のけが)、親方への信頼が下がる、不祥事が起きやすい(ダルマさん「稽古や育成方針が合っていないと怪我がしやすい、絆が薄れる、不祥事などが発生しやすくなる」) */
function dsBad(r){if(!isPH(r.h))return 0;let b=0;for(const [w,st] of dsLaws(r))if(st<0)b+=-w.bv*lawK(w.id);return b;}
function dsInj(r){return Math.min(1.8,1+dsBad(r)*4);}
function dsSc(r){return Math.min(2,1+dsBad(r)*5);}
function lawSt(h,id){return (h.law||{})[id]||0;}
/* 稽古の方針は、伸びの倍率(合い具合)として効かせる。毎週の稽古の中身はこれまでどおり(おまかせなら師匠が決める)。 */
/* 愛弟子の毎週の伸び */
{const dw2=doWeek;doWeek=function(){const snap={};try{if(G.phase==='train')forP(()=>{oshiIds().forEach(id=>{const r=G.R[id];snap[id]=Object.assign({},r.a);});});}catch(e){}
 const res=dw2.apply(this,arguments);
 try{for(const id in snap){const r=G.R[id];if(!r||r.ret)continue;const d=[];for(const k in snap[id]){const v=r.a[k]-snap[id][k];if(Math.abs(v)>=.005)d.push([k,Math.round(v*100)/100]);}d.sort((a,b)=>Math.abs(b[1])-Math.abs(a[1]));
  r.wk={b:G.bnum,w:G.wk,d:d.slice(0,4),f:Math.round(dsF(r)*100)/100,menu:r.lw||''};}
 /* 伸びしろ:設計がかみ合っている若い力士は、伸びの上限そのものが少しずつ上がる(合っていなければ下がる)。27 歳まで */
 forP(()=>{own().forEach(r=>{if(r.age<=27&&r.cap){const f=dsF0(r);const dc=f>1.05?.03*(f-1):f<.95?-.02*(.95-f):0;if(dc){for(const k in r.cap)r.cap[k]=cl(r.cap[k]+dc,r.a[k],20);}}});});
 forP(()=>{own().forEach(r=>{const b=dsBad(r);if(b>0){r.tr=cl((r.tr==null?50:r.tr)-b*3,0,100);if(!r.dsW||G.bnum-r.dsW>=6){if((r.tr||50)<40&&Math.random()<.15){r.dsW=G.bnum;addNews(r.n+'は稽古の方針に不満を抱えているようです。「自分には合っていない気がします」。');}}}else if(dsF0(r)>=1.2)r.tr=cl((r.tr==null?50:r.tr)+.2,0,100);});});}catch(e){console.error(e);}return res;};}
/* 力の記録・通信簿・発見・突き抜ける */
{const eb2=endBasho;endBasho=function(){const B=G.B;const rk=!!G._rkYu;const r0=eb2.apply(this,arguments);try{if(B&&!rk)forP(()=>{const h=me();h.law=h.law||{};const os=new Set(oshiIds());const rep=[];
 own().forEach(r=>{const o=ovr(r);r.ovH=r.ovH||[];r.ovH.push({b:G.bnum,o:Math.round(o*100)/100});if(r.ovH.length>60)r.ovH.shift();
  const d=r.ovB!=null?o-r.ovB:0;const L=dsLaws(r);
  /* 発見:法則が合っていてよく伸びた/合っていなくて伸びなかった */
  for(const [w,st] of L){if(lawSt(h,w.id)===2)continue;if((st>0&&d>=.1&&Math.random()<.35*lawK(w.id))||(st<0&&d<.03&&Math.random()<.25)){h.law[w.id]=2;h.lawB=h.lawB||{};h.lawB[w.id]={b:G.bnum,r:r.n};
   addNews('育成ノートに書き込みました:「'+w.n+'」('+r.n+'の'+(st>0?'伸び':'伸び悩み')+'から)。');break;}}
  if(os.has(r.id)){const known=L.filter(([w,st])=>st>0&&lawSt(h,w.id)===2).length;const f0=dsF0(r);
   rep.push({id:r.id,n:r.n,d:Math.round(d*100)/100,f:Math.round(f0*100)/100,good:L.filter(x=>x[1]>0).map(([w])=>lawSt(h,w.id)===2?w.n:null),bad:L.filter(x=>x[1]<0).map(([w])=>lawSt(h,w.id)===2?w.n:null)});
   if(!r.kakD&&f0>=1.35&&known>=2&&d>=.07&&r.age<=25&&Math.random()<.08){r.kakD=G.bnum;r.kak=G.bnum+3;for(const k in r.cap)r.cap[k]=Math.min(20,r.cap[k]+1.5);
    omSx(r,'すべてがかみ合い、突き抜ける。設計の合い具合 ×'+f0.toFixed(2),100);addNews(r.n+'が突き抜けました。育て方・型・性格がすべてかみ合い、別人のような相撲を取り始めています。');h.kakQ=(h.kakQ||[]).concat([r.id]);}}});
 if(rep.length)h.rpQ=rep;});}catch(e){console.error(e);}return r0;};}
/* 番付発表:場所の始めの力を覚える・師匠のほのめかし(ヒント) */
{const nc2=nextCycle;nextCycle=function(){const res=nc2.apply(this,arguments);try{if(res!==false)forP(()=>{const h=me();h.law=h.law||{};own().forEach(r=>{r.ovB=ovr(r);});
 const mk=(me().oy||{}).meki||10;const C=[];own().forEach(r=>{dsLaws(r).forEach(([w])=>{if(!lawSt(h,w.id))C.push([w,r]);});});
 if(C.length&&Math.random()<.25+mk*.02){const [w,r]=pick(C);h.law[w.id]=1;addNews((typeof oyN==='function'?'':'')+'親方が'+r.n+'を見て、ぽつりと:'+w.h+'(育成ノートにヒント)');}});}catch(e){console.error(e);}return res;};}
/* 愛弟子の取組は、部屋の画面でいつも土俵で流す */
{const ad2=advanceDay;advanceDay=function(){const bs=ad2.apply(this,arguments);try{if(bs&&bs.length){const S=new Set();forP(()=>{oshiIds().forEach(id=>S.add(id));});bs.forEach(b=>{if(!b.fus&&(S.has(b.w)||S.has(b.l))){b.big=true;b.ai=1;}});}}catch(e){}return bs;};}
