// v222 兄弟子・弟弟子と付け人の数え上げ(物語の行の数)
const fs=require('fs'),vm=require('vm');
const [,,file,yS,sS,heya]=process.argv;const yrs=+yS||10;let seed=+sS||1;const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
const html=fs.readFileSync(file,'utf8');let code=html.slice(html.indexOf("'use strict';"),html.indexOf('/* ========== 画面'));
const store={};const ctx={console,Math:Object.create(Math),localStorage:{getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v;},removeItem:k=>{delete store[k];}},document:{documentElement:{style:{setProperty(){}}},querySelector:()=>null,getElementById:()=>null},window:{},setTimeout,JSON,Date};
ctx.Math.random=rnd;ctx.window=ctx;vm.createContext(ctx);code+='\n;globalThis.__get=()=>G;globalThis.__X={own,me};';vm.runInContext(code,ctx);
ctx.newGameReal(heya||'伊勢ヶ濱');const G=()=>ctx.__get();const err=[];
for(let b=0;b<yrs*6;b++){try{while(G().phase==='train')ctx.doWeek();while(G().phase==='basho')ctx.advanceDay();let k=0;while(G().ev.length&&k++<60)ctx.resolveEv(G().ev[0].id,0);if(!ctx.nextCycle()){G().ev=[];ctx.nextCycle();}}catch(e){err.push(String(e.stack).slice(0,300));break;}}
const cnt={};const all=Object.values(G().R).filter(r=>r.h===0);all.forEach(r=>(r.stoX||[]).forEach(x=>{const m=x.t.match(/(弟弟子|兄弟子|付け人|最後の締め込み)/);if(m)cnt[x.t.replace(/[^぀-ヿ一-鿿]/g,'').slice(0,0)+m[1]]=(cnt[m[1]]||0)+1;}));
console.log(JSON.stringify({heya:heya||'伊勢ヶ濱',yrs,今の組:ctx.__X.me().kyo,物語:cnt,err}));
