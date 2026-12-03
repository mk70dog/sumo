/* v343 ① 新弟子の絵(ダルマさん「新弟子にも力士画像を表示」→ 見本 samples/scpic346a_*「a」)
   開いた候補の左の縦札を、入門したての頃(ざんばら)の絵に替える。出身地は絵の下。一覧の行には出さない。
   絵の人は、部屋の弟子とほかの候補が使っていない人から選ぶ(r.vp に入れておく。入門したらその人のまま育つ)。
   空いている人がいなければ、今までの絵(genPic)。モンゴル出身はモンゴルの 2 人から。ほかの外国出身は今までの絵。 */
(function(){
const JP=[0,1,2,3,4,5,6,7,8,9],MN=[10,11];
function kindP(p){const r=p.r;if(r.fr)return (typeof frReg==='function'&&frReg(r)==='mn')?'mn':null;return 'jp';}
window.scPic=function(p){if(!p||!p.r)return null;let src=null;
 try{if(typeof VARI!=='undefined'){const k=kindP(p);if(k){const P=k==='mn'?MN:JP;const used=new Set();
  own().forEach(r=>{if(!r.ret&&r.vp!=null&&r.vp>=0)used.add(r.vp);});
  (G.pros||[]).forEach(q=>{if(q!==p&&q.r&&q.r.vp!=null&&q.r.vp>=0)used.add(q.r.vp);});
  if(p.r.vp==null||p.r.vp<0||used.has(p.r.vp)||!P.includes(p.r.vp)){const free=P.filter(x=>!used.has(x));
   if(free.length){const h=String(p.cid||p.n).split('').reduce((a,c)=>(a*31+c.charCodeAt(0))>>>0,7);p.r.vp=free[h%free.length];}else p.r.vp=null;}
  if(p.r.vp!=null&&p.r.vp>=0&&VARI[p.r.vp])src=VARI[p.r.vp][0];}}}catch(e){}
 if(!src)try{src=genPic(p.r);}catch(e){}
 return src;};
window.scFuda=function(p){const home=p.r.home||'';let src=null;try{blInit(p);src=scPic(p);}catch(e){}
 if(!src)return '<div class="fuda" style="font-size:17px">'+esc(home)+'</div>';
 return '<div class="fuda fpic"><img src="'+src+'" alt=""><span>'+esc(home)+'</span></div>';};
})();
/* v343 ② 遅咲き(ダルマさん「やはり新弟子の素質がb以下を取ることがない」→ A と B の組み合わせ)
   素質 B 以下の候補の中に、まれに入門から 2〜5 年たって大きく伸びる子がいる(r.bloom。本人にも見立てにも出ない)。
   割合と伸び幅はゲームの推定:D 7%・C 8%・B 5%。素質の上限(体・技)が 2.5〜4.5 上がる。
   目利きのある人が何度も会いに行くと「遅咲きの気配」に気づくことがある(本当に遅咲きの子だけ)。 */
function blInit(p){if(!p||!p.r||p.blI)return;p.blI=1;const pt=potOf(p.r);const q=pt<8.5?.07:pt<11?.08:pt<13.5?.05:0;
 if(q&&Math.random()<q)p.r.bloom={at:RI(12,30),amt:Math.round(R(2.5,4.5)*10)/10};}
{const vp0=viewPros;viewPros=function(p,meki){const x=vp0.apply(this,arguments);try{blInit(p);if(p.r.bloom&&!p.bh&&p.v>=2&&Math.random()<cl(.15+(p.mk-10)*.05,.05,.6))p.bh=1;}catch(e){}return x;};}
function blHTML(p){return p&&p.bh?'<div class="kin" style="font-size:13px">見立て:体ができてから伸びそうな気配がある(遅咲きかもしれない)</div>':'';}
{const nc=nextCycle;nextCycle=function(){const res=nc.apply(this,arguments);try{if(res!==false){Object.values(G.R).forEach(r=>{const b=r.bloom;if(!b||b.done||r.ret||r.h==null||r.h<0)return;
  const j=r.join==null?G.bnum:r.join;if(G.bnum-j<b.at)return;b.done=G.bnum;
  for(const k in r.cap){if(typeof MIND!=='undefined'&&MIND.includes(k))continue;r.cap[k]=Math.min(20,r.cap[k]+b.amt*R(.7,1.1));}
  if(typeof isPH==='function'&&isPH(r.h))inP(r.h,()=>{addNews(r.n+'が化けました。入門から '+Math.round((G.bnum-j)/6*10)/10+' 年、体ができてきて、稽古の手応えが急に変わってきています(遅咲き)。');try{omSx(r,'遅咲き。入門 '+Math.round((G.bnum-j)/6)+' 年目で化ける',60);}catch(e){}});});}}catch(e){console.error(e);}return res;};}
/* v343 ③ 二人相撲の合言葉を、いちばん上の帯にいつも出す(ダルマさん「部屋タブに合言葉がない」) */
/* 相手を待つ欄(合言葉の説明)は帯のすぐ下へ移す(前は部屋の絵より下にあって見つけにくかった) */
{const r0=render0;render0=function(){const x=r0.apply(this,arguments);try{const app=document.getElementById('app');const c=app&&app.querySelector('.mpc');const t=app&&(app.querySelector(':scope > .sbb')||app.querySelector(':scope > .mpb'));if(c&&t&&c.previousElementSibling!==t)t.after(c);}catch(e){}return x;};}
function mpCopyC(c){try{navigator.clipboard.writeText(c);toast('合言葉をコピーしました');}catch(e){}}
(function(){const st=document.createElement('style');st.textContent=
'.nopen .card .fuda.fpic{width:132px;min-width:132px;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;writing-mode:horizontal-tb;background:none;border:none;box-shadow:none}'+
'.fpic img{width:132px;height:236px;object-fit:cover;object-position:50% 0;border-radius:8px;border:1px solid #b8963e;background:#e9dfc8}'+
'.nopen .card .fuda.fpic span{all:unset;display:block;margin-top:6px;font-family:ZMG,sans-serif;font-weight:700;font-size:15px;color:#e8dcc0;letter-spacing:.1em}'+
'@media(max-width:600px){.nopen .card .fuda.fpic{width:92px;min-width:92px}.fpic img{width:92px;height:165px}}'+
'.mpb .mpcode{display:inline-flex;align-items:center;gap:4px;margin-left:6px;font-size:12px}.mpb .mpcode b{font-family:monospace;letter-spacing:.05em}.mpb .mpcode button{padding:1px 8px;font-size:11px}';
document.head.appendChild(st);})();
