// usage: node auto.js file.html years seed [heya]
const fs=require('fs'),vm=require('vm');
const [,,file,yrsS,seedS,heya]=process.argv;const yrs=+yrsS||40;
let seed=+seedS||1;const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
const html=fs.readFileSync(file,'utf8');
const a=html.indexOf("'use strict';"),b=html.indexOf('/* ========== 画面');
let code=html.slice(a,b);
const store={};
const ctx={console,Math:Object.create(Math),localStorage:{getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v;},removeItem:k=>{delete store[k];}},document:{documentElement:{style:{setProperty(){}}},querySelector:()=>null,getElementById:()=>null},window:{},setTimeout,JSON,Date};
ctx.Math.random=rnd;ctx.window=ctx;
vm.createContext(ctx);
code+='\n;globalThis.__get=()=>G;globalThis.__set=g=>{G=g;};globalThis.__X={own,ownAll,EVT,me,mmAdd:typeof mmAdd==\'function\'?mmAdd:null,mmAct:typeof mmAct==\'function\'?mmAct:null};';
vm.runInContext(code,ctx);
const C=new Proxy(ctx,{get:(t,k)=>(t.__X&&k in t.__X)?t.__X[k]:t[k]});
C.newGameReal(heya||'高田川');const BAD=process.env.BAD==='1';
const stats={err:0,errs:[],yoko:[],own:[],tr:[],quit:0,quitEarly:0,joined:0,scand:0,atmo:[],jin:[],ev:{}};
const t0=Date.now();
function G(){return C.__get();}
const seenOwn=new Set();
for(let b=0;b<yrs*6;b++){
 try{
  let g=G();
  // recruit
  if(g.phase==='train'){
   for(let w=0;w<6&&G().phase==='train';w++){
    g=G();
    if(process.env.MM==='1'&&g.wk===1&&C.mmAdd){(g.mimiOf||[]).slice(0,2).forEach(o=>{C.mmAdd(o.id);});(g.mimi||[]).forEach(m=>{['kyo','nen','gas','oya'].forEach(k=>{if(rnd()<.5)C.mmAct(m.id,k);});});if(C.mmKakeGo){(g.kake||[]).slice(0,2).forEach(k=>C.mmKakeGo(k.id));(g.mimi||[]).forEach(m=>{if(!m.tan){const L=C.mmTanList(m).filter(x=>!x.full);if(L.length){const x=L[Math.floor(rnd()*L.length)];C.mmSetTan(m.id,x.t,x.id);}}if(rnd()<.6)C.mmTaiken(m.id);});}}
    if(g.wk===2&&g.pros&&g.pros.length){for(const p of g.pros.slice(0,4)){if(C.ownAll().length<C.cap()-1)C.offerPros(p.cid,1);}}
    if(BAD){const o=C.ownAll();o.forEach(r=>{r.sh='厳';});G().meSel={auto:0,ids:o.slice(0,2).map(r=>r.id)};}
    C.doWeek();}
  }
  while(G().phase==='basho')C.advanceDay();
  g=G();
  g.order.forEach(id=>{const r=g.R[id];if(r.h===0&&!seenOwn.has(id)){seenOwn.add(id);}});
  let guard=0;
  while(g.ev.length&&guard++<50){const e=g.ev[0];stats.ev[e.k]=(stats.ev[e.k]||0)+1;if(e.k==='scand')stats.scand++;const E=C.EVT?C.EVT[e.k]:null;let n=2;try{const c=E&&(typeof E.c==='function'?E.c(e):E.c);n=c?c.length:2;}catch(x){}
   if(e.k==='mmTalk'&&C.mmComp&&process.env.MM==='1'){const ks=['','ok','co','dz'];C.mmComp(e.mid,ks[Math.floor(rnd()*4)]);}const i=e.k==='shokei'?0:Math.floor(rnd()*n);C.resolveEv(e.id,i);}
  const own=C.own();
  stats.own.push(own.length);
  stats.atmo.push(C.atmo());
  if(g.jin!=null)stats.jin.push(g.jin);
  own.forEach(r=>stats.tr.push(r.tr));
  {if(!globalThis.__T){globalThis.__T={first:{},init:new Set(g.order.filter(id=>g.R[id].d<=1||['Y','O','S','K'].includes(g.R[id].t)))};}const T=globalThis.__T;
   g.order.forEach(id=>{const r=g.R[id];const ks=[];if(r.t==='Y')ks.push('Y');if(r.t==='O')ks.push('O');if(r.d===0)ks.push('Mk');if(r.d===1)ks.push('J');ks.forEach(k=>{const key=k+id;if(T.first[key]==null&&!T.init.has(id))T.first[key]={k,age:r.age,id,ja:+(r.age-((g.bnum-(r.join||g.bnum))/6)).toFixed(1),pot:+C.potOf(r).toFixed(1),nb:(r.hist||[]).length,h:r.h};});});}
  {const S=globalThis.__O||(globalThis.__O={ob:0,ow:0,oyu:0,ojn:0,o13:0,o12:0,o11:0,ow8:0,yb:0,yw:0,yyu:0,yuBy:{},nY:0,nO:0,nb:0,ys:{},cand:0,yuW:[]});
   S.nb++;S.nY+=g.order.filter(id=>g.R[id].t==='Y').length;S.nO+=g.order.filter(id=>g.R[id].t==='O').length;
   Object.values(g.R).forEach(r=>{const h=r.hist&&r.hist[r.hist.length-1];if(!h||h._c)return;h._c=1;if(h.d!==0)return;
    if(h.yu){const k=h.t||'M';S.yuBy[k]=(S.yuBy[k]||0)+1;S.yuW.push(h.w);}
    if(h.t==='O'){S.ob++;S.ow+=h.w;if(h.yu)S.oyu++;if(h.jn)S.ojn++;if(h.w>=13)S.o13++;if(h.w>=12)S.o12++;if(h.w>=11)S.o11++;if(h.w<8)S.ow8++;}
    if(h.t==='Y'){S.yb++;S.yw+=h.w;if(h.yu)S.yyu++;}});
   (g.ys||[]).forEach(x=>{S.ys[x.b+x.n]=x;});}
  stats.yoko.push(g.order.filter(id=>g.R[id].t==='Y').length);
  if(!C.nextCycle()){g.ev=[];C.nextCycle();}
 }catch(e){stats.err++;if(stats.errs.length<5)stats.errs.push(String(e.stack).slice(0,400));const g=G();if(g.phase==='post'){g.ev=[];try{C.nextCycle();}catch(x){}}}
}
const g=G();
const own=g.retired.filter(x=>x.own);
const mean=a=>a.reduce((s,x)=>s+x,0)/Math.max(1,a.length);
const hist=a=>{const h=[0,0,0,0,0];a.forEach(x=>h[Math.min(4,Math.floor(x/20))]++);return h.map(x=>Math.round(x*100/Math.max(1,a.length)));};
const out={file,yrs,seed:seedS,err:stats.err,errs:stats.errs,sec:Math.round((Date.now()-t0)/1000),
 yokoAvg:+mean(stats.yoko).toFixed(2),yoko0:Math.round(stats.yoko.filter(x=>x===0).length*100/stats.yoko.length),
 ownAvg:+mean(stats.own).toFixed(1),trAvg:+mean(stats.tr).toFixed(1),trHist:hist(stats.tr),atmo:+mean(stats.atmo).toFixed(1),jin:stats.jin.length?+mean(stats.jin).toFixed(1):null,
 ownRetired:own.length,mm:(()=>{const R=Object.values(g.R);return {mimi:(g.mimi||[]).length,joined:R.filter(r=>r.mimi).length,st:g.mmSt,yak:R.filter(r=>r.yaks&&r.yaks.length).length,kk:R.filter(r=>r.kk).length,tan:(g.mimi||[]).filter(m=>m.tan).length,yakBad:R.filter(r=>(r.fuW||'').indexOf('約束')>=0).length};})(),scand:stats.scand,ev:stats.ev,heyaN:g.heya.length,total:g.order.length,money:Math.round(g.money)};
if(g.st16)out.st16=g.st16;if(g.yfin)out.yfin=g.yfin.map(x=>[x.i-x.o,x.m]);out.over=!!g.over;out.supC=g.supC;out.sup=g.sup;out.chi=g.chi;
{const T=globalThis.__T,o={};Object.values(T.first).forEach(x=>{(o[x.k]=o[x.k]||[]).push(x.age);});const m=a=>a.length?+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(2):null;const med=a=>{a=[...a].sort((x,y)=>x-y);return a.length?a[Math.floor(a.length/2)]:null;};const P=Object.values(T.first).filter(x=>x.k==='Y').map(x=>{const g=k=>{const e=T.first[k+x.id];return e?+e.age.toFixed(1):null;};const r=G().R[x.id]||{};return {ja:x.ja,J:g('J'),Mk:g('Mk'),O:g('O'),Y:+x.age.toFixed(1),nb:x.nb,pot:x.pot,own:x.h===0};});console.error('YPATH',JSON.stringify(P));{const Jl=Object.values(T.first).filter(x=>x.k==='J');console.error('JMIX',JSON.stringify({n:Jl.length,col:+(Jl.filter(x=>x.ja>=21.5).length/Jl.length).toFixed(2),jh:+(Jl.filter(x=>x.ja<15.6).length/Jl.length).toFixed(2),ja:+(Jl.reduce((s,x)=>s+x.ja,0)/Jl.length).toFixed(1)}));}console.error('AGES',JSON.stringify(Object.fromEntries(Object.entries(o).map(([k,a])=>[k,{n:a.length,mean:m(a),med:med(a),min:Math.min(...a),max:Math.max(...a)}]))));}
{const S=globalThis.__O;const ys=Object.values(S.ys);console.error('OZ',JSON.stringify({basho:S.nb,Ypb:+(S.nY/S.nb).toFixed(2),Opb:+(S.nO/S.nb).toFixed(2),ozW:+(S.ow/S.ob).toFixed(2),ozYu:+(S.oyu/S.ob).toFixed(3),ozJn:+(S.ojn/S.ob).toFixed(3),oz13:+(S.o13/S.ob).toFixed(3),oz12:+(S.o12/S.ob).toFixed(3),ozMk:+(S.ow8/S.ob).toFixed(3),ykW:+(S.yw/Math.max(1,S.yb)).toFixed(2),ykYu:+(S.yyu/Math.max(1,S.yb)).toFixed(3),yuBy:S.yuBy,yuW:+(S.yuW.reduce((a,b)=>a+b,0)/S.yuW.length).toFixed(2),votes:ys.length,pass:ys.filter(x=>x.ok).length,auto2:ys.filter(x=>x.yes===9&&x.why.indexOf('連続優勝')>=0).length}));}
console.log(JSON.stringify(out));
