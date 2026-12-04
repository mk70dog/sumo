/* v364 親方の徳と弟子の心(ダルマさん「適当にあしらうと後でひどい目に」「無難な選択がしにくい方が面白い」「親方の徳を取るか弟子第一か」「不満がちらほら」「後援会・タニマチはいいこともあるが同じくらい面倒」。見本 tk1+tk2)
 ・G.toku 親方の徳(外向き:角界・後援者からの信用、0〜100)。弟子の心 tkHeart()=弟子の信頼の平均 − 不満の平均×0.4(内向き)。
 ・r.fu 不満(0〜100)、r.fuW 不満のわけ(ことば)。たまると、ぼやきの知らせ・稽古の伸びが落ちる・信頼が下がる・移籍や廃業の相談。
 ・G.ayu 親方の歩み(大きな決断と、あとで返ってきたこと)。G.kari あとで返ってくること(場所の番号 at が来たら tkLater で起きる)。
 ・G.dtz どっちつかずの回数。中間の答えを 3 回重ねると、外からも中からも「どっちつかずの親方」と言われる。
 ・外からの圧の出来事 7 つ(TK_EVT)。いままでの出来事にも、選んだ答えごとに徳・不満・あとで返ってくることを付けた(TKX)。
 数字はすべて推定(ゲームの手ざわりに合わせた値)。 */
function tkSp(){return typeof spInit==='function'?(spInit()||{}):(G.sp||{});}
function tkTms(){return tkSp().tm||[];}
function tkKai(){return tkSp().kai||null;}
function tkInit(){if(G.toku==null)G.toku=cl(45+(me().oy&&me().oy.rk!=null?0:0)+(G.rep||40)*.15,20,80);if(!G.ayu)G.ayu=[];if(!G.kari)G.kari=[];if(G.dtz==null)G.dtz=0;}
function tkHeart(){const o=own();if(!o.length)return 50;let t=0,f=0;o.forEach(r=>{t+=(r.tr==null?50:r.tr);f+=(r.fu||0);});return Math.round(cl(t/o.length-f/o.length*.4,0,100));}
function tkToku(d,why){tkInit();G.toku=cl(G.toku+d*.6,0,100);}
function fuAdd(r,v,why){if(!r||r.ret)return;r.fu=cl((r.fu||0)+(v>0?v*1.5:v),0,100);if(v>0&&why){r.fuW=why;r.fuB=G.bnum;}}
function fuWho(w,e){const o=own();if(w==='sek')return o.filter(r=>r.d<=1);if(w==='young')return o.filter(r=>r.d>=2);if(w==='rid')return e&&G.R[e.rid]?[G.R[e.rid]]:[];if(w==='all')return o;return [];}
function tkAyu(t,later){tkInit();const a={b:G.bnum,t:t,r:[]};G.ayu.unshift(a);if(G.ayu.length>60)G.ayu.length=60;if(later){later.ai=a;}return a;}
function tkLaterAdd(k,dly,o){tkInit();const x=Object.assign({k:k,at:G.bnum+dly,from:G.bnum},o||{});G.kari.push(x);return x;}
/* 選んだ答えごとの効き目:j=徳、f=[誰,不満,わけ]、m=どっちつかず、L=[あとで返ってくる種類,何場所あと,確率]、a=親方の歩みに残す文(なければ残さない)、h=選ぶ前のことば、ar=矢印 */
const TKX={
 tanomi:[{j:3,f:['rid',12,'後援者の頼みで、休みの日に駆り出された'],L:['tmHelp',3,.35],h:'後援者は喜ぶ。行かされる関取は疲れる',ar:'徳↑ 心↓',a:'後援者の頼みに関取を行かせる'},
         {j:0,f:['young',3,'関取の代わりに行かされた'],m:1,L:['tmMiff',3,.35],h:'どちらにも少しずつ。あとで何か言われるかも',ar:'どっちつかず',a:'後援者の頼みを若い衆で済ませる'},
         {j:-3,L:['tmCut',3,.5],h:'関取は休める。後援者の顔はつぶれる',ar:'心↑ 徳↓',a:'後援者の頼みを断る'}],
 kifu:[{j:2,f:['all',2,'部屋のお金が付き合いに消えた'],h:'付き合いは保てる。お金が出ていく',ar:'徳↑'},{j:0,m:1,h:'少しだけ。中途半端と思われるかも',ar:'どっちつかず'},{j:-3,L:['ichiCold',4,.4],h:'お金は守れる。「付き合いが悪い」と言われそう',ar:'徳↓',a:'つき合いの頼みごとを断る'}],
 tmriv:[{j:1,L:['tmCut',3,.35],h:'片方は喜ぶ。もう片方は離れるかも',ar:'徳 ±'},{j:1,L:['tmCut',3,.35],h:'片方は喜ぶ。もう片方は離れるかも',ar:'徳 ±'},{j:3,h:'お金はかかるが、二人の顔を立てられる',ar:'徳↑'}],
 golf:[{j:3,f:['sek',8,'休みの日に後援会のゴルフに付き合わされた'],h:'後援会は喜ぶ。関取は休みがつぶれる',ar:'徳↑ 心↓'},{j:1,m:1,h:'親方だけ。関取が来ないと残念がられるかも',ar:'どっちつかず'},{j:-3,L:['tmMiff',3,.3],h:'みんな休める。後援会の印象は悪くなる',ar:'心↑ 徳↓'}],
 party:[{j:2,f:['young',3,'祝賀会の準備と片付けで休めなかった'],h:'後援会は喜ぶ。若い衆は準備で疲れる',ar:'徳↑ 心↓'},{j:0,m:1,h:'親方だけ。弟子が来ないと寂しがられる',ar:'どっちつかず'},{j:-4,L:['tmCut',2,.3],h:'みんな休める。後援会は不満',ar:'心↑ 徳↓',a:'千秋楽の祝賀会を欠席する'}],
 media:[{j:2,f:['all',3,'取材で稽古場が落ち着かなかった'],h:'部屋の名前が広まる。稽古場は落ち着かない',ar:'徳↑ 心↓'},{j:-1,h:'稽古に集中できる',ar:'心↑'}],
 joint:[{j:2,h:'一門の付き合いになる。費用と疲れ',ar:'徳↑'},{j:-2,L:['ichiCold',4,.3],h:'部屋の稽古に集中。一門では浮くかも',ar:'徳↓'}],
 retire:null,
 yame:[{j:0,h:'信頼があれば思い直すかも',ar:''},{j:0,h:'親御さんの力を借りる',ar:''},{j:2,L:['okuri',6,.5],h:'本人の気持ちを尊重する。よそで頑張るかも',ar:'徳↑',a:'辞めたいという弟子を送り出す'},{j:0,h:'協会の窓口に任せる',ar:''}],
 mendan:[{j:0,f:['rid',-15,''],h:'時間はかかるが、気持ちに寄り添える',ar:'心↑'},{j:0,f:['rid',8,'頭ごなしに叱られた'],h:'効くかもしれない。反発するかもしれない',ar:'心 ±'},{j:0,f:['rid',-10,''],h:'お金はかかる。気分は入れ替わる',ar:'心↑'}],
 soudan:[{j:0,f:['rid',-8,''],h:'本人は喜ぶ。稽古は少し空く',ar:'心↑'},{j:0,f:['rid',10,'頼みごとを後回しにされた'],L:['grudge',3,.25],h:'稽古は続く。本人は不満を抱えそう',ar:'心↓'}],
 kegaD:[{j:2,f:['rid',-5,''],L:['kegaBad',1,.35],h:'本人の気持ちは買える。けがが悪くなるかも',ar:'徳↑'},{j:-1,f:['rid',4,'出たかったのに休まされた'],h:'けがは治る。本人は悔しがる',ar:'心 ±'}],
 kekkon:[{j:3,h:'後援会が集まる。本人の負担も大きい',ar:'徳↑'},{j:0,h:'本人の負担は軽い',ar:'心↑'},{j:-1,f:['rid',18,'結婚を「待て」と言われた'],L:['grudge',4,.4],h:'関取として落ち着かせたい。本人は傷つく',ar:'心↓',a:'関取の結婚に「待て」と言う'}],
 kabe:[{j:0,f:['rid',4,'よその部屋で毎日もまれてつらい'],h:'伸びるが、つらい',ar:''},{j:0,f:['rid',-8,''],h:'親方が付きっきり。ほかの弟子の稽古は手薄に',ar:'心↑'},{j:0,f:['rid',-6,''],h:'気持ちは軽くなる',ar:'心↑'},{j:0,f:['rid',3,'壁にぶつかっているのに放っておかれた'],h:'本人次第',ar:''}]
};
/* 外からの圧の出来事(新しい 7 つ) */
const TK_EVT={
 tkKai:{t:'後援会長からの頼み',d:e=>'後援会長の'+e.nm+'さんから「祝賀会や年末の会、それに取引先の宴席にも、関取はみんな毎回出てほしい。そのぶん後援は厚くする」と言われました。関取たちは稽古で疲れがたまっています。',
  init:e=>{const K=tkKai();if(!K||!own().some(r=>r.d<=1))return false;e.nm=K.n||'会長';},
  c:()=>['引き受ける(関取は毎回出す)','月に一度だけ出す、とお願いする','関取は稽古が大事と、きっぱり断る'],
  x:[{j:5,f:['sek',22,'後援会の宴席に毎回出されて体が重い'],L:['sekTire',2,.6],h:'後援会は喜ぶ。関取は疲れ、不満がたまりそう',ar:'徳↑ 心↓',a:'後援会長の頼みを引き受け、関取を毎回宴席に出す'},
     {j:1,f:['sek',6,'宴席に出される'],m:1,L:['tmMiff',3,.4],h:'どちらにも少しずつ。あとで何か言われるかも',ar:'どっちつかず',a:'後援会長の頼みを月に一度だけにしてもらう'},
     {j:-6,f:['sek',-10,''],L:['kaiCut',2,.6],h:'関取は喜ぶ。後援会長の顔をつぶすことに',ar:'心↑ 徳↓',a:'後援会長の宴席の頼みを断る'}],
  ap:(e,i)=>{const K=tkKai();if(i===0){G.sup+=12;if(K)K.cl=cl((K.cl||50)+10,0,100);return '後援会長は大喜びです。関取たちは宴席続きになります。';}
   if(i===1){if(K)K.cl=cl((K.cl||50)-2,0,100);return '会長は「まあ、それでも」と言いましたが、少し物足りなさそうでした。';}
   if(K)K.cl=cl((K.cl||50)-15,0,100);return '会長は黙ってしまいました。関取たちはほっとしています。';}},
 tmKone:{t:'タニマチからの入門の頼み',d:e=>'タニマチの'+e.nm+'さんから「取引先の社長の息子が相撲をやりたいと言っている。ぜひ入れてやってほしい」と頼まれました。会ってみると、体も気持ちも、正直なところ力士向きではなさそうです。',
  init:e=>{const t=tkTms();if(!t.length)return false;e.nm=pick(t).n;if(ownAll().length>=cap())return false;},
  c:()=>['入門させる','まずは体験入門で様子を見る','力士向きではないと、正直に断る'],
  x:[{j:4,f:['young',6,'コネで入った新弟子の面倒を押し付けられた'],L:['koneTrouble',3,.5],h:'タニマチは喜ぶ。部屋の枠が埋まり、若い衆は面倒を見ることに',ar:'徳↑ 心↓',a:'タニマチの頼みで、力士向きでない若者を入門させる'},
     {j:1,m:1,L:['tmMiff',2,.4],h:'どちらにも角が立たない…かもしれない',ar:'どっちつかず'},
     {j:-4,L:['tmCut',3,.55],h:'弟子たちは納得する。タニマチは面子をつぶされる',ar:'心↑ 徳↓',a:'タニマチの入門の頼みを断る'}],
  ap:(e,i)=>{const t=tkTms().find(x=>x.n===e.nm);if(i===0){if(typeof mkProspect==='function'&&ownAll().length<cap()){const p=mkProspect(-1,false);p.int=95;p.kone=1;G.pros.unshift(p);}if(t)t.cl=cl(t.cl+12,0,100);return '若者は「新弟子」の候補に入りました(本人はとても乗り気です)。'+e.nm+'さんは上機嫌です。';}
   if(i===1){if(t)t.cl=cl(t.cl+2,0,100);return '体験入門で 1 週間過ごしてもらいました。本人は「考えます」と帰っていきました。';}
   if(t)t.cl=cl(t.cl-12,0,100);return e.nm+'さんは「そうか」とだけ言いました。';}},
 tmKuchi:{t:'タニマチの口出し',d:e=>'タニマチの'+e.nm+'さんが稽古場に来て「'+e.rn+'をもっと鍛えてやってくれ。あいつはうちが応援しているんだ。ほかの若いのより先に、関取にしてやってほしい」と言い出しました。ほかの弟子たちも聞いています。',
  init:e=>{const t=tkTms();const c=own().filter(r=>r.d>=2);if(!t.length||!c.length)return false;e.nm=pick(t).n;const r=pick(c);e.rid=r.id;e.rn=r.n;},
  c:()=>['言われたとおり、特別に目をかける','笑って聞き流す','稽古場では親方がすべて決めると、はっきり言う'],
  x:[{j:3,f:['young',7,'タニマチのひいきで差をつけられた'],L:['hiiki',2,.5],h:'タニマチは喜ぶ。ほかの弟子はおもしろくない',ar:'徳↑ 心↓',a:'タニマチに言われ、一人の弟子を特別扱いする'},
     {j:0,m:1,L:['tmMiff',2,.35],h:'その場はしのげる。どちらも納得はしていない',ar:'どっちつかず'},
     {j:-4,f:['young',-5,''],L:['tmCut',3,.45],h:'弟子たちは親方を見直す。タニマチは気を悪くする',ar:'心↑ 徳↓',a:'タニマチの口出しを、稽古場ではっきり断る'}],
  ap:(e,i)=>{const t=tkTms().find(x=>x.n===e.nm);const r=G.R[e.rid];if(i===0){if(r){r.mor=cl(r.mor+5,0,100);fuAdd(r,-5);}if(t)t.cl=cl(t.cl+10,0,100);return (r?r.n:'')+'に特別に目をかけることにしました。';}
   if(i===1)return '笑って聞き流しました。';if(t)t.cl=cl(t.cl-10,0,100);return '稽古場の空気が引き締まりました。';}},
 tkKashi:{t:'一門の親方の頼み',d:e=>'一門の'+e.nm+'親方から「うちの部屋は人が足りない。若い衆を一人、2 週間ほど稽古相手に貸してくれないか」と頼まれました。貸すとその弟子は向こうの雑用もすることになります。',
  init:e=>{const c=own().filter(r=>r.d>=3&&!r.inj);if(!c.length)return false;e.rid=pick(c).id;e.nm=pick(['山科','荒磯','若松','千田川','大島','錦島','谷川','清見潟']);},
  c:()=>['2 週間貸す','1 週間だけならと、条件をつける','うちも手いっぱいだと断る'],
  x:[{j:4,f:['rid',12,'よその部屋に貸し出され、雑用ばかりさせられた'],L:['ichiWarm',4,.5],h:'一門での顔が立つ。貸した弟子は大変',ar:'徳↑ 心↓',a:'一門の親方に、若い衆を稽古相手として貸す'},
     {j:1,f:['rid',4,'よその部屋に貸し出された'],m:1,h:'中途半端。向こうも少し不満かも',ar:'どっちつかず'},
     {j:-4,L:['ichiCold',4,.5],h:'弟子は守れる。一門では浮くかも',ar:'心↑ 徳↓',a:'一門の親方の頼みを断る'}],
  ap:(e,i)=>{const r=G.R[e.rid];if(!r)return '';if(i===0){r.fat=cl(r.fat+12,0,100);grow(r,'exp',.05);return r.n+'を 2 週間貸しました。';}if(i===1){r.fat=cl(r.fat+6,0,100);grow(r,'exp',.02);return r.n+'を 1 週間だけ貸しました。';}return '断りました。';}},
 tkKyo:{t:'協会の仕事',d:()=>'協会から、場所前の 2 週間、巡業や行事の仕事を手伝ってほしいと頼まれました。引き受けると、その間は親方が部屋を空けることになります。',
  init:e=>{if(G.phase!=='train')return false;},
  c:()=>['引き受ける(2 週間、部屋を空ける)','1 週間だけ手伝う','部屋の稽古が大事と断る'],
  x:[{j:5,f:['young',5,'親方が留守で、稽古を見てもらえなかった'],L:['kyoGood',6,.4],h:'協会での信用が上がる。弟子の稽古は手薄に',ar:'徳↑ 心↓',a:'協会の仕事を引き受け、場所前に部屋を空ける'},
     {j:1,f:['young',2,'親方が留守がちだった'],m:1,h:'どちらにも少しずつ',ar:'どっちつかず'},
     {j:-4,f:['young',-3,''],L:['kyoCold',6,.35],h:'弟子は喜ぶ。協会の覚えは悪くなる',ar:'心↑ 徳↓',a:'協会の仕事を断る'}],
  ap:(e,i)=>{if(i===0){G.awayN=(G.awayN||0)+2;G.rep=cl(G.rep+1,0,100);return '親方は 2 週間、協会の仕事で部屋を空けます。';}if(i===1){G.awayN=(G.awayN||0)+1;return '1 週間だけ手伝いました。';}return '断りました。';}},
 tkKegaP:{t:'けが人を祝賀会に',d:e=>'後援会長から「'+e.rn+'は人気者だから、けがをしていても祝賀会に顔を出させてくれ。みんな楽しみにしている」と言われました。本人は足を引きずっています。',
  init:e=>{const c=own().filter(r=>r.inj&&r.d<=2);if(!c.length||!tkKai())return false;const r=pick(c);e.rid=r.id;e.rn=r.n;},
  c:()=>['出させる','顔を見せて、すぐ帰らせる','けがを治すのが先と、休ませる'],
  x:[{j:4,f:['rid',15,'けがをしているのに祝賀会に出された'],L:['kegaBad',1,.4],h:'後援会は喜ぶ。本人はつらい',ar:'徳↑ 心↓',a:'けがをした弟子を、後援会の祝賀会に出させる'},
     {j:1,f:['rid',5,'けがなのに顔を出させられた'],m:1,h:'どちらにも少しずつ',ar:'どっちつかず'},
     {j:-3,f:['rid',-6,''],L:['kaiCut',3,.3],h:'本人は休める。会長はがっかりする',ar:'心↑ 徳↓',a:'後援会長の頼みを断り、けが人を休ませる'}],
  ap:(e,i)=>{const r=G.R[e.rid];const K=tkKai();if(i===0){if(K)K.cl=cl((K.cl||50)+8,0,100);G.sup+=6;if(r)r.pop=cl((r.pop||20)+2,0,100);return '祝賀会は大いに盛り上がりました。';}if(i===1){if(K)K.cl=cl((K.cl||50)+2,0,100);return '少しだけ顔を出させました。';}if(K)K.cl=cl((K.cl||50)-8,0,100);return '休ませました。';}},
 tkWed:{t:'結婚式と宴席が重なる',d:e=>e.rn+'の結婚披露宴の日に、タニマチの'+e.nm+'さんの大事な宴席(取引先を招く会)が重なってしまいました。'+e.nm+'さんは「親方にはぜひこちらに来てほしい」と言っています。',
  init:e=>{const c=own().filter(r=>r.d<=2&&r.age>=24);const t=tkTms();if(!c.length||!t.length)return false;const r=pick(c);e.rid=r.id;e.rn=r.n;e.nm=pick(t).n;},
  c:()=>['弟子の披露宴に出る','タニマチの宴席に出る','披露宴は乾杯だけで抜け、宴席に回る'],
  x:[{j:-3,f:['rid',-12,''],L:['tmCut',3,.45],h:'弟子は一生忘れない。タニマチは面子をつぶされる',ar:'心↑ 徳↓',a:'タニマチの宴席より、弟子の披露宴を選ぶ'},
     {j:4,f:['rid',25,'親方が自分の披露宴に来てくれなかった'],L:['grudge',4,.5],h:'タニマチは喜ぶ。弟子は深く傷つく',ar:'徳↑ 心↓',a:'弟子の披露宴を欠席し、タニマチの宴席に出る'},
     {j:1,f:['rid',6,'披露宴を途中で抜けられた'],m:1,h:'どちらにも顔は出せる。どちらも物足りない',ar:'どっちつかず'}],
  ap:(e,i)=>{const t=tkTms().find(x=>x.n===e.nm);const r=G.R[e.rid];if(i===0){if(t)t.cl=cl(t.cl-12,0,100);if(r)trAdd(r,8,'親方が披露宴に来てくれた');return '親方のあいさつに、'+(r?r.n:'')+'は涙ぐんでいました。';}
   if(i===1){if(t)t.cl=cl(t.cl+10,0,100);if(r)trAdd(r,-8,'親方が披露宴に来なかった');return e.nm+'さんの宴席は盛会でした。';}return '慌ただしく両方を回りました。';}}
};
Object.assign(EVT,TK_EVT);
/* あとで返ってくること */
const TK_LATER={
 tmHelp:x=>{const g=RI(3,8)*10;G.money+=g;return ['後援者の恩返し','前に頼みを聞いてもらった後援者から、部屋に '+man(g)+' の寄付が届きました。','good'];},
 tmMiff:x=>{G.sup=Math.max(30,G.sup-RI(3,8));tkToku(-1);return ['後援者の不満','「あの部屋は、いつも中途半端だ」と後援者のあいだで言われています。後援会員が少し減りました。','bad'];},
 tmCut:x=>{const t=tkTms();const n=RI(8,20);G.sup=Math.max(30,G.sup-n);let m='';if(t.length){const a=t.sort((p,q)=>p.cl-q.cl)[0];a.cl=cl(a.cl-15,0,100);m='タニマチの'+a.n+'さんが、支援を減らすと言ってきました。';}tkToku(-2);return ['支援の打ち切り',m+'前のことを根に持つ人がいるようです。後援会員が '+n+' 人減りました。','bad'];},
 kaiCut:x=>{const n=RI(15,30);G.sup=Math.max(30,G.sup-n);const K=tkKai();if(K)K.cl=cl((K.cl||50)-10,0,100);tkToku(-2);return ['後援会長の怒り','後援会長が「顔をつぶされた」と周りにこぼしています。会員が '+n+' 人やめました。','bad'];},
 sekTire:x=>{const s=own().filter(r=>r.d<=1);s.forEach(r=>{r.fat=cl(r.fat+12,0,100);r.cond=cl(r.cond-8,0,100);});const r=s.length?pick(s):null;if(r&&Math.random()<.35)injure(r,'宴席続きの疲れ');return ['宴席続きの疲れ',(r?r.n+'ら関取は':'関取たちは')+'宴席続きで体が重く、稽古でも動きが鈍っています。','bad'];},
 ichiCold:x=>{G.rep=cl(G.rep-1.5,0,100);tkToku(-2);return ['一門で浮く','一門の会合で、親方に声をかける人が減りました。合同稽古にも呼ばれにくくなっています。','bad'];},
 ichiWarm:x=>{own().forEach(r=>{if(r.d>=2)grow(r,'exp',.02);});tkToku(1);return ['一門の恩返し','前に稽古相手を貸した親方が、今度はうちの若い衆を出稽古に呼んでくれました。','good'];},
 kyoGood:x=>{tkToku(2);G.rep=cl(G.rep+1,0,100);return ['協会での信用','協会の仕事ぶりが認められ、親方は一目置かれるようになりました。','good'];},
 kyoCold:x=>{tkToku(-2);return ['協会の覚え','「あの親方は協会の仕事をしない」という声が出ています。','bad'];},
 okuri:x=>{if(Math.random()<.6){tkToku(2);return ['送り出した弟子','前に送り出した元弟子が、地元で「あの親方には感謝している」と話しているそうです。','good'];}G.jin=cl((G.jin==null?50:G.jin)-1,0,100);return ['送り出した弟子','前に送り出した元弟子が、週刊誌に部屋の悪口を話したようです。','bad'];},
 koneTrouble:x=>{own().filter(r=>r.d>=3).forEach(r=>fuAdd(r,4,'コネで入った新弟子の面倒を見させられている'));return ['コネの新弟子','タニマチの紹介で来た若者のことで、若い衆から「特別扱いだ」と不満の声が出ています。','bad'];},
 hiiki:x=>{own().filter(r=>r.d>=2&&r.id!==x.rid).forEach(r=>fuAdd(r,5,'タニマチのひいきで差をつけられた'));return ['ひいきの噂','「あの部屋はタニマチのひいきで決まる」と、若い衆が陰で言っています。','bad'];},
 grudge:x=>{const r=G.R[x.rid];if(!r||r.ret||r.h!==ME())return null;fuAdd(r,10,r.fuW||'前のことを根に持っている');trAdd(r,-5,'前のことを根に持っている');return ['根に持つ',r.n+'は前のことをまだ根に持っているようで、親方と目を合わせません。','bad'];},
 kegaBad:x=>{const r=G.R[x.rid];if(!r||r.ret||!r.inj)return null;r.inj.wk+=RI(2,5);r.inj.t=Math.max(r.inj.t||0,r.inj.wk);return ['けがの悪化',r.n+'のけがが思ったより長引いています。','bad'];}
};
function tkLater(){tkInit();const due=G.kari.filter(x=>x.at<=G.bnum);G.kari=G.kari.filter(x=>x.at>G.bnum);
 due.forEach(x=>{const f=TK_LATER[x.k];if(!f)return;const r=f(x);if(!r)return;addNews(r[0]+':'+r[1]);const a=G.ayu.find(y=>y.b===x.from&&y.lk===x.lid);if(a)a.r.push({b:G.bnum,t:r[1],c:r[2]});else if(x.ai)x.ai.r.push({b:G.bnum,t:r[1],c:r[2]});});}
/* 出来事に答えたとき */
function tkApply(e,i){tkInit();const X=(TK_EVT[e.k]&&TK_EVT[e.k].x)||TKX[e.k];if(!X||!X[i])return;const x=X[i];
 if(x.j)tkToku(x.j);
 if(x.f){fuWho(x.f[0],e).forEach(r=>fuAdd(r,x.f[1],x.f[2]));}
 let ai=null;if(x.a){ai=tkAyu(x.a);ai.lk=Math.random().toString(36).slice(2,7);}
 if(x.L&&Math.random()<x.L[2]){const l=tkLaterAdd(x.L[0],x.L[1]+RI(0,2),{rid:e.rid,lid:ai?ai.lk:null});if(ai)l.ai=null;if(!ai){const b=tkAyu(x.a||((EVT[e.k]&&EVT[e.k].t)||'')+':'+(typeof EVT[e.k].c==='function'?EVT[e.k].c(e):EVT[e.k].c)[i]);b.lk=Math.random().toString(36).slice(2,7);l.lid=b.lk;}}
 if(x.m){G.dtz++;if(G.dtz>=3){G.dtz=0;tkToku(-3);own().forEach(r=>fuAdd(r,4,'親方がはっきりしない'));tkAyu('「どっちつかずの親方」と言われる').r.push({b:G.bnum,t:'中途半端な答えが続き、後援者からも弟子からも頼りなく見られています。',c:'bad'});addNews('どっちつかず:「あの親方は、いつも中途半端だ」と、後援者からも弟子からも言われ始めています。');}}
 else if(G.dtz>0&&Math.random()<.3)G.dtz--;}
const _tkRes=resolveEv;
resolveEv=function(id,i){const e=G.ev.find(x=>x.id===id);let pre=null;if(e){pre={k:e.k,rid:e.rid,id:e.id};Object.assign(pre,e);}const m=_tkRes(id,i);if(pre)try{tkApply(pre,i);}catch(err){}return m;};
/* 出来事の作り方に、外からの圧を足す */
const _tkGen=genEvents;
genEvents=function(){_tkGen();try{tkGenX();}catch(err){}};
function tkGenX(){tkInit();const P=[['tkKai',.12],['tmKone',.08],['tmKuchi',.1],['tkKashi',.1],['tkKegaP',.12],['tkWed',.06]];
 let n=0;for(const [k,p] of P){if(n>=1)break;if(G.ev.some(e=>e.k===k))continue;if(Math.random()<p){const e={k:k};if(EVT[k].init&&EVT[k].init(e)===false)continue;e.id=Math.random().toString(36).slice(2,8);G.ev.push(e);n++;}}}
/* 毎週:不満の効き目と、ちらほら出るぼやき */
const FU_LINES=['「最近、親方は後援者のほうばかり見ている気がします」','「言っても無駄だと思うようになりました」','「この部屋にいて、いいのかなと思うことがあります」','「稽古に身が入らないんです」','「親方には、もう少し話を聞いてほしいです」'];
function tkWeek(){tkInit();own().forEach(r=>{const f=r.fu||0;if(!f)return;
  const t=r.tr==null?50:r.tr;r.fu=cl(f-(t>=60?.35:t>=40?.2:.1),0,100);
  if(f>=40){r.tr=cl(t-(f>=60?.3:.15),0,100);r.mor=cl(r.mor-.4,0,100);}
  if(f>=40&&Math.random()<.025){addNews('ぼやき:'+r.n+(r.fuW?'('+r.fuW+')':'')+pick(FU_LINES));}});}
const _tkWeek=doWeek;
doWeek=function(){const v=_tkWeek.apply(this,arguments);try{tkWeek();}catch(err){}return v;};
/* 場所ごと:あとで返ってくること、徳の効き目、不満が高い弟子の相談 */
const _tkNext=nextCycle;
nextCycle=function(){const v=_tkNext.apply(this,arguments);if(v===false)return v;try{tkLater();tkInit();
  G.toku=cl(G.toku+(50-G.toku)*.07,0,100);G.sup=Math.max(30,G.sup+Math.round((G.toku-50)*.08));
  const hi=own().filter(r=>(r.fu||0)>=75);if(hi.length&&Math.random()<.35){const r=pick(hi);if(r.d>=3&&!G.ev.some(e=>e.k==='yame')){const e={k:'yame',rid:r.id,id:Math.random().toString(36).slice(2,8)};G.ev.push(e);}else addNews('不満:'+r.n+'が「ほかの部屋に移りたい」と周りにもらしているようです。');}
 }catch(err){}return v;};
/* 不満が高いと稽古の伸びが落ちる(weekR の伸びの係数に掛ける) */
function fuGrow(r){const f=r.fu||0;return f>=70?.9:f>=50?.95:1;}
