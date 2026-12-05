/* v402 おまかせを親方の指導力で・立ち合いを 8 種類に(ダルマさん「親方の指導力などが高い方がお任せした時に強くする」「押し・四つ・技は弟子の特徴との兼ね合い」「立ち合いの種類が少ない?基本的にまっこう勝負になりがち」→ 案 →「実施」12-05)。数字はすべて推定 */
(function(){
/* ===== 立ち合い ===== */
const NEWTA={諸:'もろ手突き',喉:'のど輪',上:'かち上げ',組:'組みに行く',受:'受けて立つ'};
TAN['真']='ぶちかまし';Object.assign(TAN,NEWTA);const v=TAN['変'];delete TAN['変'];TAN['変']=v;
})();
/* 型と体に合う立ち合い(親方が選ぶとき) */
function taFit(r){const p=typeof dsP==='function'?dsP(r):'O';if(p==='O'){if((r.w||140)>=150)return '真';if((r.ht||180)>=186)return '諸';return '喉';}if(p==='W')return (r.per==='冷静'?'受':'張');return (r.a&&r.a.tac>=12)?'張':'組';}
/* 指導力(弟子ごと):師匠=その子の型の指導+体作り+心の指導 の平均、部屋付き親方=その子の型の指導+教え方 の平均(いちばん合う人)。0.05〜0.85 */
function coachQ(r,det){try{const p=typeof dsP==='function'?dsP(r):'O';const k=p==='O'?'osh':p==='W'?'waz':'yot';const h=G.heya[r.h];const oy=h&&h.oy?h.oy:(me().oy||{});
 const op=((oy[k]||8)+(oy.tai||8)+(oy.sei||8))/3;let best=null;
 if(isPH(r.h))inP(r.h,()=>{(G.staff||[]).filter(s=>s.role==='co').forEach(s=>{const v=(((s.sk||{})[k]||8)+(s.tch||s.sk&&s.sk.sei||8))/2;if(!best||v>best.v)best={v,s};});});
 const pt=best?(op+best.v)/2:op;const q=Math.max(.05,Math.min(.85,(pt-8)/8));
 return det?{q,op:Math.round(op*10)/10,co:best?{n:best.s.n.replace(/^元・/,'')+'親方',v:Math.round(best.v*10)/10}:null,k}:q;}catch(e){return det?{q:.3,op:8,co:null}:.3;}}
window.coachQ=coachQ;window.taFit=taFit;
/* 新しい法則(立ち合い) */
try{LAWS.push({id:'buchi',n:'重い押しの子は、ぶちかましで生きる',h:'「この目方で頭から当たれば、誰も止められん…」',c:r=>dsP(r)==='O'&&(r.w||140)>=150,m:r=>dsTa(r)==='真',v:0.16,bad:r=>dsTa(r)==='組',bv:-0.096},
 {id:'morote',n:'長身の突き押しは、もろ手突きで相手を起こす',h:'「この腕の長さなら、突き放したほうが…」',c:r=>dsP(r)==='O'&&(r.ht||180)>=186,m:r=>dsTa(r)==='諸',v:0.16},
 {id:'yotsuta',n:'四つの子は、立ち合いからまわしを取りに行く',h:'「当たり合うより、早く組んだほうが…」',c:r=>dsP(r)==='R'||dsP(r)==='L',m:r=>dsTa(r)==='組'||dsTa(r)==='張',v:0.128,bad:r=>dsTa(r)==='諸'||dsTa(r)==='喉',bv:-0.096});
 const mk=LAWS.find(w=>w.id==='makkou');if(mk){mk.n='押し相撲の子は、正面から当たらせる';mk.m=r=>['真','諸','喉','上'].includes(dsTa(r));}}catch(e){}
/* おまかせの項目は、指導力の割合だけ法則に合う選び方の効き目が入る。3 割未満は合わない選び方もしてしまう */
const DIM={hikui:'p',nagai:'p',karui:'p',judo:'p',wres:'p',makezu:'m',sensai:'m',reisei:'m',majime:'m',akarui:'m',chusotsu:'m',gakusei:'m',makkou:'t',buchi:'t',morote:'t',yotsuta:'t'};
function omk(r,d){if(d==='p')return !(r.tk&&r.tk.p);if(d==='m')return dsM(r)==='std';if(d==='t')return dsTa(r)==='任';return false;}
function dsOm(r){if(!isPH(r.h))return 0;const q=coachQ(r);let f=0;for(const w of LAWS){const d=DIM[w.id];if(!d||!omk(r,d))continue;let c=false;try{c=w.c(r);}catch(e){}if(!c)continue;let st=0;try{if(w.m(r))st=1;else if(w.bad&&w.bad(r))st=-1;}catch(e){}if(st)continue;
 f+=q*w.v*lawK(w.id);if(q<.3&&w.bv)f+=(.3-q)/.3*.5*w.bv*lawK(w.id);}return f;}
window.dsOm=dsOm;
/* おまかせで届くのは 1.35 まで(自分で設計すれば 1.5 まで) */
{const f0=dsF0;dsF0=function(r){let f=f0.apply(this,arguments);try{const o=dsOm(r);f=o>0?Math.min(f+o,Math.max(f,1.35)):cl(f+o,.75,1.5);}catch(e){}return f;};}
/* おまかせの立ち合い:指導力の割合で合う立ち合い、ほかの部屋もときどき型に合う立ち合い */
{const t0=tacOf;tacOf=function(r,o){const t=o||r.tac||{ta:'任',kumi:'任'};const x=t0.apply(this,arguments);if(t.ta==='任'&&x.ta!=='変'){const q=isPH(r.h)?coachQ(r):.45;if(Math.random()<q){x.ta=taFit(r);}else if(isPH(r.h)&&q<.3&&Math.random()<.25){x.ta=pick(['組','受','喉']);}}
 if(x.kumi==='任'){if(x.ta==='組')x.kumi='Y';else if(x.ta==='諸'||x.ta==='喉')x.kumi='O';}return x;};}
/* 立ち合いの強さ(推定):当たりの点に足す。相手との相性つき */
function taMod(r,t,o){const a=t.ta,b=o.ta;let m=0;
 if(a==='真')m+=(b==='受'?.1:.55);else if(a==='諸')m+=.3-(b==='組'?.5:0);else if(a==='喉')m+=(Math.random()<.12?-.9:.35);else if(a==='上')m+=(Math.random()<.15?-.8:.45+((r.w||140)>=160?.2:0))*(b==='受'?.5:1);
 else if(a==='張')m-=.6;else if(a==='組')m-=.35;else if(a==='受')m-=.45;return m;}
window.taMod=taMod;
/* ぶちかましは、はたきに弱い(相手の引き 10 以上・当たりで大きく勝っていないとき) */
function taRisk(S,tac,p){for(let i=0;i<2;i++){if(tac[i].ta!=='真')continue;const o=S[1-i];const hk=(o.a&&o.a.hik)||8;if(hk<10)continue;const side=i===0?p:-p;if(side>40)continue;const pr=Math.min(.1,.04+(hk-10)*.01)*(tac[1-i].ta==='受'?1.6:1);if(Math.random()<pr)return {w:1-i,k:Math.random()<.65?'はたき込み':'引き落とし'};}return null;}
window.taRisk=taRisk;
