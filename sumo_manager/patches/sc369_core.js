/* v366 新弟子集め 第2弾(ダルマさん「親方 おかみさん 部屋付き親方 弟子 マネージャーなど全ての人が関わる？」→ 案 →「実施」→ 見本 scr3・scr4 →「お任せします」→ scr4〈子ごとに担当〉に、話し合いの同席・体験入門・手がかり・学校とのつながりを足す)
 ・担当 m.tan={t:'mg'|'co'|'ok'|'dz',id}(1 人 2 人まで)。毎場所ひとりでに縁を深める(mmTanBasho):
   マネージャー=縁 +1+人脈/10、見立てが正確に(目利き)/部屋付き親方=縁 +1.5、教え方が子の取り口と合えば +3.5/おかみさん=縁 +1.5、人あたり 12 以上なら 25% で母親の反対がやわらぐ/弟子=縁 +1、同郷・同じ学校なら +2.5。不満 50 以上の弟子は 30% で口が悪く 縁 −4。
 ・行動:相撲教室(10 万円)・体験入門(夏〈名古屋場所の前後〉に年 1 回・5 万円・3 日の出来事:同郷の先輩・不満の大きい弟子・部屋の雰囲気・おかみさん)・親方が会いに行く。夏合宿と年賀状はやめ(担当に任せる)。
 ・手がかり G.kake(4 枚まで、3 場所で消える):マネージャーの人脈・弟子の地元・おかみさん(後援会)・学校(つながりの深い高校)から。中身の一部は「?」。確かめると、当たりなら「気になる子」に(4 場所残る)、はずれなら消える。当たりやすさ:学校 0.9・マネージャー 0.45+目利き×0.025・弟子 0.6・おかみさん 0.5。
 ・学校とのつながり G.rel(前からある):名簿から入門すると その高校 +12、関取になると +10(既存の仕組みも残す)。つながり 40 以上の高校から手がかりが来やすい。
 ・話し合いに誰を連れて行くか e.comp:おかみさん=父 +8・母親の反対の重さ半分/部屋付き親方=監督 +10/先輩の弟子=本人 +12(不満 50 以上なら 35% で失言して 本人 −8)。
 数字はすべて推定。 */
function mmTanName(t){if(!t)return '';if(t.t==='ok')return 'おかみさん';if(t.t==='dz'){const r=G.R[t.id];return r?'弟子 '+r.n:'';}const s=G.staff.find(x=>x.sid===t.id);return s?(t.t==='co'?'部屋付き親方 '+s.n.replace(/^元・/,''):'マネージャー '+s.n):'';}
function mmTanOK(t){if(!t)return false;if(t.t==='ok')return !!G.okami;if(t.t==='dz'){const r=G.R[t.id];return !!(r&&!r.ret&&r.h===ME());}return G.staff.some(x=>x.sid===t.id&&x.role===(t.t==='co'?'co':'sc'));}
function mmTanCnt(t){return (G.mimi||[]).filter(m=>m.tan&&m.tan.t===t.t&&m.tan.id===t.id).length;}
const MM_STY={押:'osh',右:'yot',左:'yot',技:'waz'};
/* 担当の候補(UI と自動で使う) */
function mmTanList(m){const L=[];
 G.staff.filter(s=>s.role==='sc').forEach(s=>L.push({t:'mg',id:s.sid,n:mmTanName({t:'mg',id:s.sid}),d:'人脈 '+s.sk.net+'・目利き '+s.sk.meki,g:'毎場所 縁 +'+(1+s.sk.net/10).toFixed(1)+'・見立てが正確に',b:''}));
 G.staff.filter(s=>s.role==='co').forEach(s=>{const k=MM_STY[m.p.r.sty]||'yot';const ok=s.sk[k]>=Math.max(s.sk.osh,s.sk.yot,s.sk.waz)-1;
  L.push({t:'co',id:s.sid,n:mmTanName({t:'co',id:s.sid}),d:'教え方:'+({osh:'押し',yot:'四つ',waz:'技'})[['osh','yot','waz'].sort((a,b)=>s.sk[b]-s.sk[a])[0]]+(ok?'(この子に合う)':''),g:'毎場所 縁 +'+(ok?3.5:1.5),b:'',fit:ok});});
 if(G.okami)L.push({t:'ok',id:0,n:'おかみさん',d:'人あたり '+G.okami.sk.hito,g:'毎場所 縁 +1.5'+(G.okami.sk.hito>=12?'・母親の不安をやわらげる':''),b:''});
 own().filter(r=>!r.fr||m.p.r.fr).map(r=>({r:r,s:(r.home===m.p.r.home?3:0)+(m.p.r.hs&&r.hs===m.p.r.hs?3:0)+(r.d<=1?1:0)})).sort((a,b)=>b.s-a.s).slice(0,2).forEach(x=>{const r=x.r;const kin=x.s>=3;
  L.push({t:'dz',id:r.id,n:'弟子 '+r.n,d:(r.home===m.p.r.home?'同じ'+r.home+'の先輩':m.p.r.hs&&r.hs===m.p.r.hs?'同じ学校の先輩':'先輩')+'('+(r.rk||'')+')',g:'毎場所 縁 +'+(kin?2.5:1),b:(r.fu||0)>=50?'不満をためていて、口が悪いことがある':'',bad:(r.fu||0)>=50});});
 return L.map(x=>Object.assign(x,{full:mmTanCnt(x)>=2&&!(m.tan&&m.tan.t===x.t&&m.tan.id===x.id)}));}
function mmSetTan(mid,t,id){mmInit();const m=G.mimi.find(x=>x.id===mid);if(!m)return '';if(t===''){m.tan=null;return '担当を外しました。';}
 const o={t:t,id:t==='ok'?0:+id};if(!mmTanOK(o))return 'その人は担当になれません。';if(mmTanCnt(o)>=2&&!(m.tan&&m.tan.t===o.t&&m.tan.id===o.id))return '1 人が受け持てるのは 2 人までです。';
 m.tan=o;m.hist.unshift({b:G.bnum,t:mmTanName(o)+'が担当になった'});if(m.hist.length>12)m.hist.length=12;return mmTanName(o)+'を担当にしました。';}
function mmTanBasho(){(G.mimi||[]).forEach(m=>{const t=m.tan;if(!t)return;if(!mmTanOK(t)){m.tan=null;return;}let v=0,note='';
  if(t.t==='mg'){const s=G.staff.find(x=>x.sid===t.id);v=1+s.sk.net/10;viewPros(m.p,s.sk.meki);if(m.p.v>6)m.p.v=6;}
  else if(t.t==='co'){const s=G.staff.find(x=>x.sid===t.id);const k=MM_STY[m.p.r.sty]||'yot';v=s.sk[k]>=Math.max(s.sk.osh,s.sk.yot,s.sk.waz)-1?3.5:1.5;}
  else if(t.t==='ok'){v=1.5;if(m.mom&&G.okami.sk.hito>=12&&Math.random()<.25){m.mom=0;note='おかみさんが母親と話し、入門への不安がやわらいだ';}}
  else if(t.t==='dz'){const r=G.R[t.id];v=(r.home===m.p.r.home||(m.p.r.hs&&r.hs===m.p.r.hs))?2.5:1;if((r.fu||0)>=50&&Math.random()<.3){v=-4;note='担当の'+r.n+'が「うちの部屋はきついぞ」とこぼしていたらしい';}}
  m.en=cl(m.en+v,0,100);if(note){m.hist.unshift({b:G.bnum,t:note});if(m.hist.length>12)m.hist.length=12;}});}
/* 行動の入れかえ:夏合宿・年賀状は担当に任せる */
delete MM_ACT.gas;delete MM_ACT.nen;
function mmSummer(){const b=(G.bnum-1)%6;return b===3||b===4;}
function mmTaiken(id){mmInit();const m=G.mimi.find(x=>x.id===id);if(!m)return null;const yr=Math.floor((G.bnum-1)/6);
 if(!mmSummer())return {err:'体験入門は夏休み(名古屋場所のころ)だけです。'};if(m.act.tkY===yr)return {err:'体験入門は年に 1 回までです。'};if(G.money<5)return {err:'資金が足りません。'};
 G.money-=5;m.act.tkY=yr;const o=own();const D=[];let v=0;
 const kin=o.filter(r=>r.home===m.p.r.home||(m.p.r.hs&&r.hs===m.p.r.hs));const bad=o.filter(r=>(r.fu||0)>=50);const at=typeof atmo==='function'?atmo():60;
 if(kin.length){const r=pick(kin);D.push({t:'兄弟子の'+r.n+'が、'+(r.home===m.p.r.home?'同じ'+r.home+'の言葉で':'同じ学校の話で')+'話しかけてくれた。緊張がほぐれた様子(本人 ↑)',g:1});v+=6;}
 else D.push({t:'朝稽古の迫力に、目を丸くしていた',g:1}),v+=3;
 if(bad.length&&Math.random()<.4+bad.length*.1){const r=pick(bad);D.push({t:'稽古のあと、不満をためている'+r.n+'が「こんな部屋、やめとけ」とこぼすのを聞いてしまった(本人 ↓)',g:0});v-=7;}
 else if(at>=65){D.push({t:'弟子たちが冗談を言い合いながら、ちゃんこの支度をしていた。部屋の雰囲気が気に入った様子(本人 ↑)',g:1});v+=5;}
 else D.push({t:'部屋は少し静かで、ぴりぴりしていた',g:0}),v+=0;
 if(G.okami){D.push({t:'おかみさんのちゃんこを 3 杯おかわり。帰りぎわ「また来たいです」(本人 ↑・母 ↑)',g:1});v+=5;if(m.mom&&G.okami.sk.hito>=10&&Math.random()<.5)m.mom=0;}
 else{D.push({t:'帰りぎわ「ありがとうございました」と頭を下げた',g:1});v+=3;}
 v+=4;m.en=cl(m.en+v,0,100);m.sp=Math.max(0,m.sp-8);m.hist.unshift({b:G.bnum,t:'体験入門(3 日)'});if(m.hist.length>12)m.hist.length=12;
 return {n:m.p.n,gr:mmGrName(m.gr,m),days:D,v:v,at:Math.round(at),bad:bad.length,kin:kin.length};}
/* 手がかり */
const MM_KK_REL={mg:null,dz:.6,ok:.5,sch:.9};
function mmKake(){G.kake=(G.kake||[]).filter(k=>G.bnum-k.b<3);if(G.kake.length>=4)return;
 const srcs=[];const mg=G.staff.filter(s=>s.role==='sc');
 if(mg.length)srcs.push(['mg',.25+mg.reduce((t,s)=>t+s.sk.net,0)*.01]);
 const o=own().filter(r=>!r.fr);if(o.length)srcs.push(['dz',.15]);
 if(G.okami)srcs.push(['ok',.1+G.okami.sk.koen*.006]);
 const sch=Object.keys(G.rel||{}).filter(n=>G.rel[n]>=40&&schOf(n)&&schOf(n)[1]==='高');if(sch.length)srcs.push(['sch',.08+sch.length*.04]);
 srcs.forEach(([s,p])=>{if(G.kake.length>=4||Math.random()>p)return;const m=mmNew();let src='',rel=MM_KK_REL[s];
  if(s==='mg'){const x=pick(mg);src='マネージャー '+x.n+'の人脈';rel=.45+x.sk.meki*.025;}
  if(s==='dz'){const r=pick(o);m.p.r.home=r.home;src='弟子 '+r.n+'('+r.home+'出身)';}
  if(s==='ok')src='おかみさん(後援会の奥さま会)';
  if(s==='sch'){const n=pick(sch);m.gr=RI(4,5);m.p.kind='高校';m.p.age=12+m.gr;m.p.r.age=m.p.age;m.p.r.hs=n;src=schLabel(n)+'(つながり '+Math.round(G.rel[n])+')';}
  const hit=Math.random()<rel;if(!hit){m.dud=1;m.p.r.room=Math.max(0,(m.p.r.room||0)-R(2,4));}
  const r=m.p.r;const chu=m.gr<=3;const big=r.w>=(chu?95:115),tall=r.ht>=(chu?175:182);const gk=(chu?'中学':'高校')+' '+(chu?m.gr:m.gr-3)+' 年';
  const gen={mg:'「'+r.home+'の'+gk+'に、大会で目立っている子がいるらしい」',dz:'「地元の後輩に、すごく足腰の強い子がいます」',ok:'「知り合いの息子さん('+gk+')が、相撲を習いたがっているそうよ」'}[s];
  const tx=s==='sch'?'「うちの '+(m.gr-3)+' 年に、プロを考えている子がいます」':big?'「'+r.home+'の'+gk+'に、'+(Math.floor(r.w/10)*10)+'kg を超える子がいるらしい」':tall?'「'+r.home+'の'+gk+'に、背の高い子がいるらしい。もう '+(Math.floor(r.ht/5)*5)+'cm はあるとか」':gen;
  const q=s==='sch'?'監督のおすすめ。体:'+r.ht+'cm・'+r.w+'kg':(big?'体は大きい':tall?'背は高い':'体は ?')+'・動きは ?・性格は ?';
  G.kake.push({id:m.id,b:G.bnum,s:s,src:src,tx:tx,q:q,m:m});});}
function mmKakeGo(id){mmInit();const k=(G.kake||[]).find(x=>x.id===id);if(!k)return null;G.kake=G.kake.filter(x=>x!==k);const m=k.m;
 if(m.dud&&k.s!=='sch'&&Math.random()<.7){addNews('手がかり:'+k.src+'の話を確かめに行きましたが、うわさほどの子ではありませんでした。');return {ok:0,t:'確かめに行きましたが、うわさほどの子ではありませんでした。'};}
 m.born=G.bnum+2;m.kk=k.s;m.en+=k.s==='sch'?8:k.s==='dz'?5:3;m.hist=[{b:G.bnum,t:k.src+'から聞いた子'}];
 if(k.s==='sch'||k.s==='dz')m.sp=Math.max(0,m.sp-5);G.mimiOf.unshift(m);if(G.mimiOf.length>4)G.mimiOf.length=4;
 return {ok:1,t:m.p.n+'('+mmGrName(m.gr,m)+'・'+m.p.r.home+')。「気になる子」に入れました。'};}
/* 話し合いの同席 */
const MM_COMP={'':{n:'親方だけ',h:'いつもどおり'},ok:{n:'おかみさん',h:'父 ↑・母親の反対に強い'},co:{n:'部屋付き親方',h:'監督 ↑・稽古の話に説得力'},dz:{n:'先輩の弟子',h:'本人 ↑↑・失言することも'}};
function mmCompOK(k){if(k==='ok')return !!G.okami;if(k==='co')return G.staff.some(s=>s.role==='co');if(k==='dz')return own().length>0;return true;}
const _mmFeel=mmFeel;
mmFeel=function(m,pr){const f=_mmFeel(m,pr);const c=m.comp||'';
 if(c==='ok'){f.dad=Math.round(cl(f.dad+8+(m.mom?9:0),0,100));}
 if(c==='co'){f.coach=Math.round(cl(f.coach+10,0,100));}
 if(c==='dz'){f.self=Math.round(cl(f.self+(m.slip?-8:12),0,100));}
 return f;};
function mmComp(mid,k){mmInit();const m=G.mimi.find(x=>x.id===mid);if(!m||!mmCompOK(k))return;m.comp=k;m.slip=0;m.slipW='';
 if(k==='dz'){const L=own().map(r=>({r:r,s:(r.home===m.p.r.home?3:0)+(m.p.r.hs&&r.hs===m.p.r.hs?3:0)+(r.d<=1?2:0)-((r.fu||0)>=50?1:0)})).sort((a,b)=>b.s-a.s);const r=L[0]&&L[0].r;m.compN=r?r.n:'';
  if(r&&(r.fu||0)>=50&&Math.random()<.35){m.slip=1;m.slipW='「正直、稽古はきついし、付け人の仕事も大変ですよ」';}}
 else m.compN=k==='co'?mmTanName({t:'co',id:(G.staff.find(s=>s.role==='co')||{}).sid}):'';}
/* 入門したら学校とのつながり */
const _mmJoin=mmJoin;
mmJoin=function(m,L){const r=_mmJoin(m,L);try{const n=m.p.r.hs;if(n&&G.rel){G.rel[n]=Math.min(100,(G.rel[n]||20)+12);}if(m.kk)r.kk=m.kk;}catch(e){}return r;};
/* 場所ごと */
const _mmB2=mmBasho;
mmBasho=function(){_mmB2.apply(this,arguments);try{mmTanBasho();mmKake();}catch(e){}};
