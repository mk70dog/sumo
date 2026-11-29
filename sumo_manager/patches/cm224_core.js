/* ========== v221 土俵の場面(ダルマさん「1 2 3 5」→ 設計案 →「実施」)==========
 ・懸賞:1 本 7 万円、勝った力士の取り分 6 万円・協会の手数料 1 万円(デイリー 2026/5/9)。幕内の取組ごとに本数 b.ksn を決めて勝った力士に。
   本数の目安(推定):上の地位の側で 横綱 22・大関 16・関脇 10・小結 8・前頭上位 6・前頭 4 本 ×(1+人気/150)×相撲人気(G.boom)、
   注目の一番は ×1.3、無観客は半分。2026 年夏場所は申し込み 4221 本で過去最多、大の里 408 本(同)。力士の懸賞の収入は 1 本 6 万円に(前は手取り 3 万円で計算)。
 ・物言い:関取どうしの取組で、土俵際の決まり手のとき 7.5%(推定。関取の取組の 3% ほど)。軍配どおり 6 割・差し違え 3 割・取り直し 1 割(推定)。
   取り直しは、計算した一番を「取り直しの一番」とみなす。b.mono = g|s|t。
 ・座布団:横綱が平幕に負けた一番(金星)で b.zab。 */
const KSB={Y:22,O:16,S:10,K:8};
function ksnBase(A,B){if(A.d!==0||B.d!==0)return 0;const t=r=>KSB[r.t]||(r.pos-divStart(0)<16?6:4);const pop=Math.max(A.pop||0,B.pop||0);return Math.max(t(A),t(B))*(1+pop/150)*(G.boom||1)*(G.tmp&&G.tmp.muk?.5:1);}
const MONO_K=['突き落とし','はたき込み','引き落とし','上手投げ','下手投げ','すくい投げ','小手投げ','突き倒し','押し倒し','寄り倒し','浴びせ倒し','肩透かし','上手出し投げ','下手出し投げ','とったり','引っ掛け','送り倒し','うっちゃり','網打ち','首投げ','打っ棄り'];
{const sb1=startBasho;startBasho=function(){const r0=sb1.apply(this,arguments);try{for(const id of G.order){const r=G.R[id];if(r.d<=1)r.ksnB=0;}}catch(e){}return r0;};}
{const db0=doBout;doBout=function(a,b,day){const res=db0.apply(this,arguments);try{const W=G.R[res.w],L=G.R[res.l];
 const x=ksnBase(W,L);if(x){const n=Math.max(1,Math.round(x*(res.big?1.3:1)*R(.7,1.3)));res.ksn=n;W.ksnB=(W.ksnB||0)+n;}
 if(W.d<=1&&L.d<=1&&MONO_K.includes(res.k)&&Math.random()<.075){const u=Math.random();res.mono=u<.6?'g':u<.9?'s':'t';
  if(res.nar)res.nar.push(res.mono==='g'?'物言いがついた。協議の結果、軍配どおり'+W.n+'の勝ち。':res.mono==='s'?'物言いがついた。行司は'+L.n+'に軍配を上げていたが、協議の結果、差し違えで'+W.n+'の勝ち。':'物言いがついた。協議の結果、同体と見て取り直し。取り直しの一番は'+W.n+'が制した。');
  if(res.mono!=='g'&&isPH(W.h))inP(W.h,()=>omSx(W,'物言いの末、'+(res.mono==='s'?'差し違え':'取り直し')+'で'+L.n+'に勝つ',35));}
 if(L.t==='Y'&&W.d===0&&!W.t)res.zab=1;}catch(e){console.error(e);}return res;};}
