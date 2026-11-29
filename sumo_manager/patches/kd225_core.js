/* ========== v222 部屋の中の人間関係(ダルマさん「1 2 3 5」の 5)。数字はすべて推定 ==========
 ・兄弟子と弟弟子 h.kyo=[{a:兄,b:弟,k:'kz'(絆)|'kk'(張り合い),b0}](部屋ごとに 3 組まで):番付発表のとき、番付の近い 2 人(同じ段か、となりの段)から 25% で 1 組。
   先に入門した(同じなら年上の)方が兄弟子。負けず嫌いがいれば張り合い、真面目・明るいがいれば絆、ほかは半々。
   絆:兄弟子が番付で上にいる間、弟弟子の稽古の伸び ×1.03(胸を出す)。張り合い:稽古の週ごとに 2 人とも気力 +0.5。
   弟弟子が兄弟子を番付で抜いた日は 2 人の物語の行。
 ・関取と付け人:同じ関取の付け人を続けた週数 r.tkN(r.tkS=関取)。24 週(4 場所)を超えると絆。
   付け人が関取に上がった日は「付け人から関取へ」の物語(関取の方にも)。絆のある付け人がいる関取が引退するときは、名場面に付け人の行。 */
function kyoOf(h){return h.kyo||(h.kyo=[]);}
function kyoMap(){const M={};forP(()=>{kyoOf(me()).forEach(p=>{M[p.b]=p;M['a'+p.a]=p;});});return M;}
function kyoF(r){const M=G._kyoM;if(!M)return 1;const p=M[r.id];if(!p||p.k!=='kz')return 1;const a=G.R[p.a];return a&&!a.ret&&a.pos<r.pos?1.03:1;}
function kyoNew(){const h=me();const L=kyoOf(h).filter(p=>G.R[p.a]&&!G.R[p.a].ret&&G.R[p.b]&&!G.R[p.b].ret);h.kyo=L;if(L.length>=3||Math.random()>=.25)return;
 const used=new Set();L.forEach(p=>{used.add(p.a);used.add(p.b);});const o=own().filter(r=>!used.has(r.id));let best=null,bs=1e9;
 for(let i=0;i<o.length;i++)for(let j=i+1;j<o.length;j++){const x=o[i],y=o[j];if(Math.abs(x.d-y.d)>1)continue;const d=Math.abs(x.pos-y.pos)+Math.random()*20;if(d<bs){bs=d;best=[x,y];}}
 if(!best)return;let [x,y]=best;const jx=x.join==null?-99:x.join,jy=y.join==null?-99:y.join;if(jy<jx||(jy===jx&&y.age>x.age))[x,y]=[y,x];
 const ps=[x.per,y.per];const k=ps.includes('負けず嫌い')?'kk':(ps.includes('真面目')||ps.includes('明るい'))?'kz':(Math.random()<.5?'kz':'kk');
 L.push({a:x.id,b:y.id,k:k,b0:G.bnum,ap:x.pos<y.pos?1:0});
 omSx(x,'弟弟子の'+y.n+'と'+(k==='kz'?'稽古で胸を出し合う仲に':'互いに意識し合う間柄に'),25);omSx(y,'兄弟子の'+x.n+'と'+(k==='kz'?'稽古で胸を借りる仲に':'張り合う間柄に'),25);
 addNews(x.n+'と'+y.n+'は'+(k==='kz'?'兄弟子・弟弟子の絆が深まっています。':'兄弟子・弟弟子で張り合っています。'));}
function kyoPass(){kyoOf(me()).forEach(p=>{const a=G.R[p.a],b=G.R[p.b];if(!a||!b||a.ret||b.ret)return;const ab=a.pos<b.pos?1:0;
 if(p.ap===1&&ab===0&&!p.pass){p.pass=G.bnum;omSx(b,'兄弟子の'+a.n+'を番付で抜く',45);omSx(a,'弟弟子の'+b.n+'に番付で抜かれる'+(p.k==='kz'?'。「うれしいけど、悔しい」':''),30);
  addNews(b.n+'が兄弟子の'+a.n+'を番付で抜きました。'+(p.k==='kk'?'2 人の張り合いは続きます。':''));}p.ap=ab;});}
{const nc1=nextCycle;nextCycle=function(){const old={};try{forP(()=>{own().forEach(r=>{old[r.id]=r.d;});});}catch(e){}const res=nc1.apply(this,arguments);
 try{if(res!==false)forP(()=>{kyoPass();kyoNew();
  /* 付け人から関取へ */
  own().forEach(r=>{if(old[r.id]>1&&r.d<=1&&r.tkS!=null&&(r.tkN||0)>=6&&!r.tkUp){r.tkUp=1;const s=G.R[r.tkS];if(s){omSx(r,'付け人を務めた'+s.n+'のもとから、関取に',55);if(!s.ret)omSx(s,'付け人だった'+r.n+'が関取に',40);addNews(r.n+'は'+s.n+'の付け人を務めてきました。「関取の背中を見てきました」。');}}});});}catch(e){console.error(e);}return res;};}
/* 稽古の週:付け人の週数と、張り合いの気力 */
{const dw1=doWeek;doWeek=function(){try{G._kyoM=kyoMap();}catch(e){}const ph=G.phase;const res=dw1.apply(this,arguments);
 try{if(ph==='train')forP(()=>{const T=G._tk;if(T&&T.of)for(const id in T.of){const r=G.R[id];if(!r)continue;const s=T.of[id];if(r.tkS===s)r.tkN=(r.tkN||0)+1;else{r.tkS=s;r.tkN=1;}}
  kyoOf(me()).forEach(p=>{if(p.k!=='kk')return;[p.a,p.b].forEach(id=>{const r=G.R[id];if(r&&!r.ret)r.mor=cl(r.mor+.5,0,100);});});});}catch(e){console.error(e);}return res;};}
/* 関取の引退:絆のある付け人 */
{const dr1=doRetire0;doRetire0=function(r,why){try{if(r&&isPH(r.h)&&(r.d<=1||(r.best!=null&&r.best<divStart(2))))inP(r.h,()=>{const t=own().filter(x=>x.tkS===r.id&&(x.tkN||0)>=24).sort((a,b)=>b.tkN-a.tkN)[0];if(t)omSx(r,'長く付け人を務めた'+t.n+'に、最後の締め込みを締めてもらう',58);});}catch(e){}return dr1.apply(this,arguments);};}
