// v219 遊びの手応えの数え上げ:目標の達成率(難しさごと)、ライバルの勝敗、決断の出来事の数、見せ場の取組の数
// usage: node om219.js file.html years seed [heya]
const fs=require('fs'),vm=require('vm');
const [,,file,yS,sS,heya]=process.argv;const yrs=+yS||10;let seed=+sS||1;const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
const html=fs.readFileSync(file,'utf8');let code=html.slice(html.indexOf("'use strict';"),html.indexOf('/* ========== 画面'));
const store={};const ctx={console,Math:Object.create(Math),localStorage:{getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v;},removeItem:k=>{delete store[k];}},document:{documentElement:{style:{setProperty(){}}},querySelector:()=>null,getElementById:()=>null},window:{},setTimeout,JSON,Date};
ctx.Math.random=rnd;ctx.window=ctx;vm.createContext(ctx);
code+='\n;globalThis.__get=()=>G;globalThis.__X={own,ownAll,EVT,me,ME};';vm.runInContext(code,ctx);
const C=new Proxy(ctx,{get:(t,k)=>(t.__X&&k in t.__X)?t.__X[k]:t[k]});
C.newGameReal(heya||'桐山');const G=()=>C.__get();
const ev={},mb={},err=[];let yrQ=0;
for(let b=0;b<yrs*6;b++){try{
 while(G().phase==='train'){C.doWeek();}
 while(G().phase==='basho'){const bs=C.advanceDay();bs.forEach(x=>{if(x.mb)mb[x.mb]=(mb[x.mb]||0)+1;});}
 if(C.me().yrQ){yrQ++;delete C.me().yrQ;}
 let k=0;while(G().ev.length&&k++<60){const e=G().ev[0];ev[e.k]=(ev[e.k]||0)+1;const E=C.EVT[e.k];let n=2;try{const c=typeof E.c==='function'?E.c(e):E.c;n=c.length;}catch(x){}C.resolveEv(e.id,Math.floor(rnd()*n));}
 if(!C.nextCycle()){G().ev=[];C.nextCycle();}}catch(e){err.push(String(e.stack).slice(0,300));if(err.length>3)break;}}
const h=C.me();const H=h.mokH||[];const by={};H.forEach(x=>{by[x.lv]=by[x.lv]||[0,0];by[x.lv][0]+=x.ok;by[x.lv][1]++;});
console.log(JSON.stringify({heya:heya||'桐山',yrs,目標:by,ライバル:h.rvh!=null?G().heya[h.rvh].n:null,rvT:h.rvT,年の章:yrQ,出来事:{mok:ev.mok,kegaD:ev.kegaD,muri:ev.muri,deg:ev.deg},見せ場:mb,弟子:C.own().length,err}));
