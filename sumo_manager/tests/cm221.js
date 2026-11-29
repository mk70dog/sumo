// v221 土俵の場面の数え上げ:物言いの割合(関取どうし)、懸賞の本数(1 場所の合計・いちばん多い力士)
const fs=require('fs'),vm=require('vm');
const [,,file,yS,sS]=process.argv;const yrs=+yS||2;let seed=+sS||1;const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
const html=fs.readFileSync(file,'utf8');let code=html.slice(html.indexOf("'use strict';"),html.indexOf('/* ========== 画面'));
const store={};const ctx={console,Math:Object.create(Math),localStorage:{getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v;},removeItem:k=>{delete store[k];}},document:{documentElement:{style:{setProperty(){}}},querySelector:()=>null,getElementById:()=>null},window:{},setTimeout,JSON,Date};
ctx.Math.random=rnd;ctx.window=ctx;vm.createContext(ctx);code+='\n;globalThis.__get=()=>G;';vm.runInContext(code,ctx);
ctx.newGameReal('伊勢ヶ濱');const G=()=>ctx.__get();
let sb=0,mono={g:0,s:0,t:0},zab=0,kin=0;const per=[];
for(let b=0;b<yrs*6;b++){while(G().phase==='train')ctx.doWeek();let tot=0;const by={};
 while(G().phase==='basho'){const bs=ctx.advanceDay();bs.forEach(x=>{const W=G().R[x.w],L=G().R[x.l];if(!x.fus&&W.d<=1&&L.d<=1)sb++;if(x.mono)mono[x.mono]++;if(x.zab)zab++;if(x.ksn){tot+=x.ksn;by[W.n]=(by[W.n]||0)+x.ksn;}});}
 const top=Object.entries(by).sort((a,b)=>b[1]-a[1])[0];per.push([tot,top]);
 let k=0;while(G().ev.length&&k++<60)ctx.resolveEv(G().ev[0].id,0);if(!ctx.nextCycle()){G().ev=[];ctx.nextCycle();}}
const m=mono.g+mono.s+mono.t;console.log(JSON.stringify({関取の取組:sb,物言い:mono,割合:+(m/sb*100).toFixed(2),座布団:zab,懸賞:per}));
