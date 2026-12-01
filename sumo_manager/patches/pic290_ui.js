<script>/* v287 ジェミニの新しい絵(ダルマさんが Gemini で作った架空の人物。依頼書 docs/gemini_staff284.txt・gemini_rikishi100b.txt・gemini_foreign287.txt・gemini_more287.txt)。
 絵そのものは patch290 で FACE.oy・OKIMG・STF・TRIMG・SCENE・FACE2 に入れた(元 data/pic287.json、作り方 tools/mkpic287.py)。
 ここでは:①ざんばら(日本)は新しい絵だけから選ぶ ②部屋の声の窓に 記者・商店街の人・床山・呼出・後援会長の絵 ③記者の記事とかかりつけ医の札に絵
 ④新しい場面 8 枚:けがの知らせ・スカウト・入門・朝稽古(週の予定の窓)・大関昇進の伝達式・座布団(金星)・千秋楽の祝賀会・ご祝儀(今場所の目標を果たした/タニマチからのご祝儀) */
(function(){
/* ① ざんばら */
const gp0=genPic;genPic=function(r){if(r&&!r.fr&&inZB(r)&&FACE2.zb.length)return FACE2.zb[((r.id||0)*7)%FACE2.zb.length];return gp0(r);};
/* ② 部屋の声 */
const KOEP={'仲の良い記者':()=>STF.ki,'となりの商店街':()=>STF.sh,'部屋付きの床山':()=>STF.ura[2],'一門の呼出':()=>STF.ura[1],
 '後援会':()=>{try{const P=spInit();return P.kai?kaiPic(P.kai.job):STF.kai[3];}catch(e){return null;}}};
const km=koeModal;koeModal=function(i){km(i);try{const p=koePeople()[i];if(!p)return;let f=KOEP[p.role];
 if(!f&&p.role==='トレーナー'&&p.trk==='doc')f=()=>TRIMG.doc;if(!f)return;const src=f();const hh=document.querySelector('#mbox h2');
 if(src&&hh&&!hh.querySelector('.kmi')){hh.classList.add('kmh');hh.insertAdjacentHTML('afterbegin','<img class="kmi" src="'+src+'" alt="">');}}catch(e){}};
/* ③ 記者の記事・かかりつけ医 */
const kc=kiCom;kiCom=function(r){const h=kc.apply(this,arguments);try{if(h&&h.indexOf('<div class="wh">')>=0)return h.replace('<div class="cm">','<div class="cm kicm"><img class="kip" src="'+STF.ki+'" alt="">');}catch(e){}return h;};
const sc0=spCard;spCard=function(t){let h=sc0.apply(this,arguments);try{if(t==='かかりつけ医'&&G.con&&G.con.doc&&TRIMG.doc&&h.indexOf('spcp')<0)h=h.replace('<div class="spc">','<div class="spc spcp"><img class="spi" src="'+TRIMG.doc+'" alt="">');}catch(e){}return h;};
/* ④ 場面 */
Object.assign(SCT2,{dentatsu:'大関昇進',zabuton:'金星',goshugi:'ご祝儀'});
const st0=scText;scText=function(x,r){const n=r?esc(r.n):'';
 if(x.k==='dentatsu')return [n+' 大関に','理事会で大関昇進が決まり、協会の使者を迎えて伝達式が開かれました。紋付き袴で深く頭を下げ、口上を述べます。'];
 if(x.k==='zabuton')return [n+' 金星','平幕の'+n+'が横綱を破りました。館内に座布団が舞い、大歓声がしばらくやみません。'];
 if(x.k==='goshugi')return ['今場所の目標を果たしました','「'+esc(x.t||'')+'」を果たしました。後援会長と料亭の女将から、ご祝儀が届きました。'];
 return st0(x,r);};
function own0(){const me0=ME();return Object.values(G.R||{}).filter(r=>r&&r.h===me0&&!r.ret);}
function mokL(){const h=G.heya&&G.heya[ME()];const L=h&&h.mokH;return L&&L.length?L[L.length-1]:null;}
const ss0=scScan;scScan=function(){ss0.apply(this,arguments);try{if(!G||!G.R||UI.title)return;
 if(!G.scV2){G.scV2=1;own0().forEach(r=>{r.scO=(r.t==='O'||r.t==='Y')?1:0;r.scK=r.kin||0;});const l=mokL();G.scGo=l?l.b:0;}
 own0().forEach(r=>{if(r.scK==null)r.scK=r.kin||0;
  if(r.t==='Y'){r.scO=1;}else if(r.t==='O'&&!r.scO){r.scO=1;scPush({k:'dentatsu',id:r.id});}
  if((r.kin||0)>r.scK){r.scK=r.kin||0;scPush({k:'zabuton',id:r.id});}});
 const l=mokL();if(l&&l.b!==G.scGo){G.scGo=l.b;if(l.ok)scPush({k:'goshugi',t:l.t});}}catch(e){console.error(e);}};
/* 出来事の札の上に場面の絵 */
const EVSC={party:'uchiage',donate:'goshugi',dentatsu:'dentatsu',ope:'kega'};
const eh=evHead;evHead=function(e){let h=eh.apply(this,arguments);try{const k=e&&EVSC[e.k];
 if(k&&SCENE[k])h=h.replace('<div class="ev">','<div class="ev"><img class="evsc" src="'+SCENE[k]+'" alt="">');
 else if(e&&(e.k==='media'||e.k==='intv')&&STF.ki&&h.indexOf('evpi')<0)h=h.replace('<div class="ev">','<div class="ev"><img class="evpi" src="'+STF.ki+'" alt="">');}catch(z){}return h;};
/* 窓に場面の絵:スカウト・入門・けがの知らせ・週の予定 */
function addTop(mb,k,cls){if(mb.querySelector('.sctop'))return;mb.insertAdjacentHTML('afterbegin','<img class="sctop '+cls+'" src="'+SCENE[k]+'" alt="">');}
try{const mb=document.getElementById('mbox');if(mb&&window.MutationObserver)new MutationObserver(()=>{try{const h=mb.querySelector('h2');if(!h)return;const t=h.textContent||'';
 if(t==='スカウト'&&/会|話|見立て|素質/.test(mb.textContent))addTop(mb,'scout','scmid');
 else if(t==='入門が決まりました')addTop(mb,'nyumon','scmid');
 else if(h.classList.contains('kgh'))addTop(mb,'kega','scban');
 else if(/場所前 第 \d+ 週/.test(t)&&mb.querySelector('.wpsum'))addTop(mb,'asageiko','scban');}catch(e){}}).observe(mb,{childList:true});}catch(e){}
})();
</script><style>.evsc{display:block;width:100%;max-height:220px;object-fit:cover;border-radius:6px;margin:0 0 8px}
#mbox .sctop{display:block;width:100%;border-radius:6px;margin:0 auto 10px;object-fit:cover;box-shadow:0 2px 8px rgba(0,0,0,.18)}
#mbox .sctop.scmid{max-width:520px;max-height:300px}#mbox .sctop.scban{max-height:130px;object-position:center 40%}
.kicm .kip{float:left;width:44px;border-radius:5px;border:2px solid #c9a24a;margin:0 8px 4px 0}.kicm{display:flow-root}</style>
