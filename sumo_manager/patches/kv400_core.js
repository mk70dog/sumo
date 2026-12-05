/* v397 弟子の声と相談のバリエーション(ダルマさん「体重が増えなくて苦労している」「稽古がきつすぎる」「最近あまり眠れない…」→ 設計案 →「実施」12-05)
   弟子 1 人ずつの「気がかり」を状態から見つけ、本人・おかみさん・兄弟子・部屋付き親方が話す。相談の出来事に 6 種を足す。数字は推定。 */
(function(){
const rnd=a=>a[Math.floor(Math.random()*a.length)];
const nm=r=>r.n;
/* 気がかり(上ほど先) */
function worries(r){if(!r||r.ret||r.h!==ME())return [];const W=[];const yrs=G.bnum-(r.join||G.bnum);const lh=(r.hist||[]).slice(-2);
 const an=r.ani!=null?G.R[r.ani]:null;
 if(r.mor<25&&r.d>=3&&r.age>=22)W.push('yame');
 if(typeof isNewbie==='function'&&isNewbie(r)&&an&&!an.ret&&(an.tr==null?50:an.tr)<40&&(r.tr==null?50:r.tr)<45)W.push('ani');
 if(r.inj&&r.inj.s>=1)W.push('inj');
 if(!r.inj&&r.injLog&&r.injLog[0]&&G.bnum-r.injLog[0].b<=2&&r.injLog[0].s>=1)W.push('kowai');
 if(yrs<=3&&r.age<=18&&r.d>=3)W.push('home');
 if(r.wT&&r.w<r.wT-15&&yrs<=12)W.push('taiju');
 if(r.mor<35&&r.fat>55)W.push('nemu');
 if(r.fat>65&&r.d>=3)W.push('kitsui');
 if(lh.length===2&&lh.every(h=>h.l+(h.ab||0)>h.w))W.push('make');
 if(r.mor<35&&!W.length)W.push('down');
 if(!W.length){const h=lh[lh.length-1];if((h&&h.w>h.l&&r.mor>=60)||(r.wT&&r.w>=r.wT-2&&yrs<=12))W.push('good');}
 return W;}
window.kvWorries=worries;
/* 話す人ごとの文({n}=名前・{w}=体重・{t}=目標・{y}=何場所目・{p}=けがの場所) */
const T={
 taiju:{hon:['どんぶり 3 杯がやっとで…。体重が {w} キロから増えないんです','食べても食べても、稽古で落ちちゃって…','兄弟子に「もっと食え」って言われるんですが、胃が受けつけなくて','目標の {t} キロまで、まだ遠いです…'],
  ok:['{n}、ご飯を残しがちなのよ。体重も {w} キロのまま','{n}はちゃんこのあと、こっそり残りを片づけてるみたい。かわいそうで','{n}の体重がなかなか増えなくて。夜食でも出してあげようかしら'],
  ani:['{n}のやつ、食が細くて。あれじゃ当たり負けしますよ','{n}にはおかわりさせてるんですが、なかなか体が大きくならないですね'],
  co:['{n}はまだ線が細いですね。体ができるまで、無理な当たりはさせません','{n}は {w} キロ。この体重だと、上ではきついですね']},
 kitsui:{hon:['朝、体が起き上がらなくて…','正直、稽古がきつすぎます…','四股を踏んでいても、足が言うことをきかないんです','雑用のあと昼寝もできなくて、体が持たないです'],
  ok:['{n}、最近ふらふらしてるわ。少し休ませてあげて','{n}が夕方、玄関で寝ちゃってたのよ'],
  ani:['{n}、最近ふらふらですよ。申し合いの途中で足が止まってます','{n}の顔色が悪いっす。少し軽くしてやってください'],
  co:['{n}は疲れが抜けていません。親方、少し軽めにしましょうか','{n}の動きが重いですね。このままだとけがが怖い']},
 nemu:{hon:['最近あまり眠れなくて…','夜中に何度も目が覚めるんです','布団に入っても、相撲のことばかり考えてしまって'],
  ok:['{n}、夜中に起きているみたい。何か悩んでいるのかしら','{n}の部屋の明かりが、遅くまでついてるのよ'],
  ani:['{n}、夜中にトイレの前でぼーっとしてましたよ'],
  co:['{n}は寝不足の顔をしています。気持ちのほうが心配ですね']},
 home:{hon:['実家の夢を見ました…','母ちゃんの料理が食べたいなあ…','{y} 場所目ですけど、まだ部屋の暮らしに慣れなくて'],
  ok:['{n}、実家の話をすると黙っちゃうの。まだ子どもなのよね','{n}がこっそり実家に電話してたわ。声が震えてた','{n}には、ちゃんこの味を少し田舎風にしてあげようかしら'],
  ani:['{n}、夜に電話しながら泣いてましたよ。そっとしておきました'],
  co:['{n}はまだ {y} 場所目ですからね。里心がつく時期です']},
 inj:{hon:['{p}が痛くて…。早く土俵に戻りたいです','{p}は少しずつ良くなっています。焦らないようにします','{p}を痛めて、みんなに迷惑をかけてすみません'],
  ok:['{n}の{p}、まだ腫れてるみたい。湿布を替えてあげたわ'],
  ani:['{n}が{p}をかばって四股を踏んでます。まだ痛いんでしょうね'],
  co:['{n}の{p}は、無理をさせないほうがいいですね']},
 kowai:{hon:['また{p}を痛めそうで、思い切り当たれません','{p}は治ったはずなのに、立ち合いで体が止まるんです','けがが怖くて…。情けないです'],
  ok:['{n}、けがのあとから元気がないのよ'],
  ani:['{n}、立ち合いで腰が引けてますね。けがのことが頭にあるんでしょう'],
  co:['{n}はけが明けで、当たりに迷いがありますね。少しずつ慣らしましょう']},
 make:{hon:['また負け越してしまいました…','何を変えればいいのか、わからなくなってきました','次こそは勝ち越したいです'],
  ok:['{n}、2 場所続けて負け越して、すっかりしょげてるの'],
  ani:['{n}は考えすぎですよ。もっと思い切っていけばいいのに'],
  co:['{n}は立ち合いで迷いが出ていますね','{n}は前に出る相撲を思い出させたいです']},
 ani:{hon:['兄弟子に、なかなか認めてもらえなくて…','いえ、なんでもないです…','付け人の仕事で、怒られてばかりです'],
  ok:['{n}と付いている兄弟子、最近ぎくしゃくしてるみたい','{n}、兄弟子の前だと縮こまってるのよ。少し気になるわ'],
  ani:[],
  co:['{n}と兄弟子の間が、少しよくないようです。目を配っておきます']},
 yame:{hon:['もう、相撲を続ける自信がありません…','このまま続けていいのか、わからなくて','親方に、話したいことがあるんですが…'],
  ok:['{n}、荷物をまとめていたのよ…。親方、話を聞いてあげて','{n}が「田舎に帰ろうかな」って言ってたの。冗談だといいけど'],
  ani:['{n}、最近ほとんどしゃべらないですよ。辞めるなんて言い出さなきゃいいですけど'],
  co:['{n}は気持ちが切れかけています。親方から一度話してください']},
 down:{hon:['最近、うまくいかなくて…','気持ちが乗らないんです'],ok:['{n}が、このところ少し落ち込んでいるみたい'],ani:['{n}、元気ないっすね'],co:['{n}は気持ちが沈んでいますね']},
 good:{hon:['体重、ついに {w} キロを超えました!','調子いいです! 今場所も勝ち越したいです','稽古が楽しくなってきました','兄弟子に、少し当たりが強くなったって言われました'],
  ok:['{n}、ちゃんこをおかわりしてたわ。顔つきが変わってきたわね','{n}がうれしそうに体重計に乗ってたのよ'],
  ani:['{n}、当たりが強くなりましたよ。胸を出していても痛いです','{n}はいい稽古してますよ'],
  co:['{n}は伸びてきましたね。もう一段上を目指せます','{n}は体ができてきました。相撲も前に出られています']}};
function fill(t,r){const p=r.inj?r.inj.p:(r.injLog&&r.injLog[0]?r.injLog[0].p:'けが');return t.replace(/\{n\}/g,r.n).replace(/\{w\}/g,Math.round(r.w)).replace(/\{t\}/g,Math.round(r.wT||r.w+20)).replace(/\{y\}/g,Math.max(1,G.bnum-(r.join||G.bnum)+1)).replace(/\{p\}/g,p);}
function say(k,who,r,seed){const L=(T[k]&&T[k][who])||[];if(!L.length)return null;G._kvRH=G._kvRH||[];const f=L.filter(x=>!G._kvRH.includes(x+r.id));const P=f.length?f:L;const t=P[Math.abs(seed)%P.length];G._kvRH.push(t+r.id);if(G._kvRH.length>40)G._kvRH.shift();return fill(t,r);}
/* 部屋の声を作り直す:弟子の行を気がかりから・おかみさん/部屋付き親方/兄弟子にも 1〜2 文 */
const kp0=koePeople;koePeople=function(){const P=kp0.apply(this,arguments);try{if(!G||G.over)return P;
 const o=own().filter(r=>!r.ret);const sd=G.bnum*7+(G.wk||0)+(G.B?G.B.day||0:0);
 const L=o.map(r=>({r,w:worries(r)})).filter(x=>x.w.length);
 /* 弟子の行(本人) */
 const Q=P.filter(p=>!/^弟子・/.test(p.role));const D=[];
 L.slice().sort((a,b)=>{const pr=k=>['yame','ani','inj','kowai','home','taiju','nemu','kitsui','make','down','good'].indexOf(k);return pr(a.w[0])-pr(b.w[0]);}).slice(0,4).forEach((x,i)=>{const t=say(x.w[0],'hon',x.r,sd+i+x.r.id);if(t)D.push({who:x.r.n,role:'弟子・'+x.r.rk,lines:[t]});});
 /* おかみさん・部屋付き親方の文を足す */
 const ok=Q.find(p=>p.role==='おかみさん');const co=Q.find(p=>p.role==='部屋付き親方');
 const pickW=(skip)=>L.filter(x=>x.w[0]!=='good'&&x.w[0]!==skip);
 if(ok){ok.lines=ok.lines.filter(t=>!/少し落ち込んでいるみたい/.test(t));const c=pickW();c.slice(0,2).forEach((x,i)=>{const t=say(x.w[0],'ok',x.r,sd+3+i);if(t)ok.lines.push(t);});const g=L.find(x=>x.w[0]==='good');if(g&&ok.lines.length<4){const t=say('good','ok',g.r,sd);if(t)ok.lines.push(t);}}
 if(co){const c=pickW('inj');if(c.length){const x=c[Math.abs(sd)%c.length];const t=say(x.w[0],'co',x.r,sd+5);if(t)co.lines.unshift(t);}}
 /* 兄弟子(部屋頭)からひとこと */
 const top=heyaTop();if(top&&!top.inj&&!D.some(d=>d.who===top.n)){const c=L.filter(x=>x.r!==top&&x.w[0]!=='ani');if(c.length){const x=c[Math.abs(sd+1)%c.length];const t=say(x.w[0],'ani',x.r,sd+7);if(t)D.push({who:top.n,role:'兄弟子・'+top.rk,lines:[t]});}}
 return Q.concat(D);}catch(e){console.error(e);return P;}};
/* ========== 相談の出来事に 6 種 ========== */
const S=EVT.soudan;if(S&&!S._kv){S._kv=1;const d0=S.d,c0=S.c,i0=S.init,a0=S.ap;
 const NEW={taiju:1,kitsui:1,nemu:1,kowai:1,ani:1,yame:1};
 const D={taiju:['{n}が「体重が {w} キロから増えないんです。どうしたら…」と相談に来ました。','{n}が「食べても体が大きくならない」と悩んでいます。目標は {t} キロです。','{n}が、ちゃんこを無理に流しこんで、戻してしまったそうです。本人は「体重を増やしたい」と言っています。'],
  kitsui:['{n}が「稽古がきつすぎて、体が持ちません」と打ち明けてきました。','{n}が「雑用と稽古で、昼寝の時間も取れない」とこぼしています。','{n}が稽古場で倒れこみました。本人は「大丈夫です」と言っていますが…。'],
  nemu:['{n}が「最近あまり眠れなくて…」と相談に来ました。','{n}が夜中に何度も起きているようです。本人は「眠れない」と言っています。','おかみさんから「{n}が眠れていないみたい」と聞きました。'],
  kowai:['{n}が「{p}をまた痛めそうで、思い切り当たれない」と打ち明けてきました。','{n}がけが明けから、立ち合いで体が止まると悩んでいます。'],
  ani:['{n}が「兄弟子の{a}さんと、うまくいかなくて」と小さな声で相談してきました。','おかみさんから「{n}と{a}の間が、ぎくしゃくしている」と聞きました。'],
  yame:['{n}が「相撲を辞めたい」と言ってきました。','{n}が「田舎に帰りたい」と荷物をまとめ始めているそうです。','{n}が「このまま続けていいのか、わからない」と思いつめています。']};
 const C={taiju:['夜食を出す(1 場所 20 万円)','ちゃんこ番を外して、食べる時間を作る','「焦るな」と言って様子を見る'],
  kitsui:['しばらく稽古を軽くする','「ここが踏ん張りどころだ」と励ます'],
  nemu:['部屋付き親方に話を聞いてもらう','病院で診てもらう(5 万円)','様子を見る'],
  kowai:['トレーナーに診てもらう(5 万円)','申し合いを減らして、少しずつ慣らす','「気持ちの問題だ」と言う'],
  ani:['部屋付き親方に間に入ってもらう','付け人を別の兄弟子に替える','本人同士に任せる'],
  yame:['親方がじっくり話を聞く','家族に連絡して、相談する','本人の気持ちに任せる']};
 const fillE=(t,e)=>{const r=G.R[e.rid];const a=e.aid!=null&&G.R[e.aid]?G.R[e.aid].n:'兄弟子';return fill(t,r).replace(/\{a\}/g,a);};
 S.d=e=>{if(NEW[e.tp]){const r=G.R[e.rid];if(!r)return '';if(e.di==null)e.di=Math.floor(Math.random()*D[e.tp].length);return r.n+'('+r.rkS+')の相談:'+fillE(D[e.tp][e.di%D[e.tp].length],e).replace(new RegExp('^'+r.n),'本人');}return d0(e);};
 S.c=e=>{if(NEW[e.tp]){const L=C[e.tp].slice();if(e.tp==='nemu'&&!(G.staff||[]).some(s=>s.role==='co'))L[0]='親方が話を聞く';return L;}return c0(e);};
 S.init=e=>{const o=own().filter(r=>!r.ret);const cand=[];o.forEach(r=>{const w=worries(r).filter(k=>NEW[k]);if(w.length)cand.push([[r,w[0]],w[0]==='yame'?4:2]);});
  if(cand.length&&Math.random()<.75){const [r,k]=wpick(cand);e.rid=r.id;e.tp=k;if(k==='ani')e.aid=r.ani;return;}return i0(e);};
 S.ap=(e,i)=>{if(!NEW[e.tp])return a0(e,i);const r=G.R[e.rid];if(!r||r.ret)return '';const per=r.per||'';const tough=/負けず嫌い|職人肌|野心家|根性/.test(per);const n=r.n;
  if(e.tp==='taiju'){if(i===0){if(G.money<20)return '資金が足りず、夜食は出せませんでした。';G.money-=20;r.w+=R(2,4);trAdd(r,4,'夜食を出してもらった');return n+'は夜食を食べるようになり、少しずつ体重が増えてきました。';}
   if(i===1){r.w+=R(1,3);r.fat=cl(r.fat-5,0,100);trAdd(r,3,'食べる時間を作ってもらった');return n+'はちゃんこ番を外れ、ゆっくり食べられるようになりました。ほかの若い衆の番が少し増えました。';}
   if(tough){r.mor=cl(r.mor+3,0,100);return n+'は「自分でなんとかします」と、食べる量を少しずつ増やしています。';}trAdd(r,-2,'体重の悩みを流された');r.mor=cl(r.mor-3,0,100);return n+'はまだ悩んでいるようです。';}
  if(e.tp==='kitsui'){if(i===0){r.fat=cl(r.fat-15,0,100);trAdd(r,4,'稽古を軽くしてもらった');r.mor=cl(r.mor+3,0,100);return n+'の稽古をしばらく軽くしました。顔色が戻ってきました(そのぶん伸びは少しゆっくりになります)。';}
   if(tough){r.mor=cl(r.mor+5,0,100);grow(r,pick(TECH),.01);return n+'は「はい!」と歯を食いしばって稽古を続けています。';}r.mor=cl(r.mor-6,0,100);r.fat=cl(r.fat+5,0,100);trAdd(r,-4,'きついと言ったのに励まされただけだった');return n+'はうなずきましたが、表情は暗いままです。';}
  if(e.tp==='nemu'){if(i===0){r.mor=cl(r.mor+8,0,100);r.cond=cl(r.cond+5,0,100);trAdd(r,5,'話を聞いてもらえた');return n+'は話を聞いてもらい、少し眠れるようになったそうです。';}
   if(i===1){if(G.money<5)return '資金が足りませんでした。';G.money-=5;r.cond=cl(r.cond+10,0,100);r.mor=cl(r.mor+4,0,100);trAdd(r,3,'病院に連れて行ってもらった');return n+'は病院で診てもらい、生活のリズムを整えるよう言われました。';}
   if(Math.random()<.5){r.mor=cl(r.mor-5,0,100);r.cond=cl(r.cond-5,0,100);return n+'はまだ眠れていないようです。';}return n+'は少しずつ落ち着いてきたようです。';}
  if(e.tp==='kowai'){if(i===0){if(G.money<5)return '資金が足りませんでした。';G.money-=5;r.mor=cl(r.mor+6,0,100);trAdd(r,4,'けがを診てもらえた');return n+'は「もう大丈夫」と言われ、思い切り当たれるようになってきました。';}
   if(i===1){r.fat=cl(r.fat-8,0,100);r.mor=cl(r.mor+3,0,100);return n+'は軽い稽古から少しずつ慣らしています。';}
   if(tough){r.mor=cl(r.mor+2,0,100);return n+'は「気持ちで負けません」と言いました。';}r.mor=cl(r.mor-4,0,100);trAdd(r,-3,'けがの不安をわかってもらえなかった');return n+'はうつむいてしまいました。';}
  if(e.tp==='ani'){const a=e.aid!=null?G.R[e.aid]:null;if(i===0){trAdd(r,6,'部屋付き親方が間に入ってくれた');if(a)trAdd(a,2,'');return '部屋付き親方が二人と話し、少しずつ雰囲気が良くなってきました。';}
   if(i===1){const c=own().filter(x=>x!==r&&x!==a&&x.d<r.d&&!x.inj);if(c.length){r.ani=c[0].id;trAdd(r,5,'付け人を替えてもらった');if(a)trAdd(a,-3,'付け人を外された');return n+'は'+c[0].n+'に付くことになりました。';}return 'ほかに付ける兄弟子がいませんでした。';}
   trAdd(r,-5,'兄弟子とのことを放っておかれた');r.mor=cl(r.mor-5,0,100);return '二人の間は、まだぎくしゃくしたままです。';}
  if(e.tp==='yame'){const go=p=>{if(Math.random()<p){doRetire(r,'本人の希望');return true;}return false;};
   if(i===0){if(go(.15))return n+'と夜遅くまで話しましたが、気持ちは変わりませんでした。'+n+'は部屋を去りました。';r.mor=cl(r.mor+12,0,100);trAdd(r,8,'親方がじっくり話を聞いてくれた');return n+'は「もう少しがんばってみます」と言いました。';}
   if(i===1){if(go(.3))return '家族とも話しましたが、'+n+'は田舎へ帰ることになりました。';r.mor=cl(r.mor+8,0,100);trAdd(r,4,'家族と話す場を作ってもらった');return '家族に励まされ、'+n+'はもう少し続けることにしました。';}
   if(go(.55))return n+'は荷物をまとめて、部屋を去りました。';r.mor=cl(r.mor+2,0,100);return n+'は悩んだ末、もう少し続けることにしたようです。';}
  return '';};
 /* 選んだときの見通し(あれば) */
 try{if(typeof EVH==='object'){}}catch(e){}
}
})();
