// v223 育て方の設計:おまかせと、設計を法則に合わせたとき(best)の伸び・発見した法則・突き抜けた力士の数
// usage: node ik223.js file.html years seed mode(auto|best) [heya]
const fs=require('fs'),vm=require('vm');
const [,,file,yS,sS,mode,heya]=process.argv;const yrs=+yS||5;let seed=+sS||1;const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
const html=fs.readFileSync(file,'utf8');let code=html.slice(html.indexOf("'use strict';"),html.indexOf('/* ========== 画面'));
const store={};const ctx={console,Math:Object.create(Math),localStorage:{getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v;},removeItem:k=>{delete store[k];}},document:{documentElement:{style:{setProperty(){}}},querySelector:()=>null,getElementById:()=>null},window:{},setTimeout,JSON,Date};
ctx.Math.random=rnd;ctx.window=ctx;vm.createContext(ctx);code+='\n;globalThis.__get=()=>G;globalThis.__X={own,me,ovr,dsF0,LAWS};globalThis.potOf=potOf;';vm.runInContext(code,ctx);
const C=new Proxy(ctx,{get:(t,k)=>(t.__X&&k in t.__X)?t.__X[k]:t[k]});
C.newGameReal(heya||'伊勢ヶ濱');const G=()=>C.__get();
function best(r){let bf=-99,bc=null;for(const m of ['std','jitsu','kiso','butsu','ken'])for(const w of (process.env.NOW?[1]:[0,1,2]))for(const t of ['任','真'])for(const tp of [(r.tk&&r.tk.p)||'O']){r.tk=Object.assign({p:tp,v:0},r.tk||{});r.tk.p=tp;r.ds={m};r.wplan=w;r.tac=Object.assign({},r.tac||{},{ta:t});const f=C.dsF0(r);const sc=process.env.WORST?-f:f;if(sc>bf){bf=sc;bc=[m,w,t,tp];}}r.tk.p=bc[3];r.ds={m:bc[0]};r.wplan=bc[1];r.tac.ta=bc[2];return bf;}
let dG=0,dN=0,fs0=[],injW=0,wkN=0,scd=0,trS=[];const err=[];
for(let b=0;b<yrs*6;b++){try{const g=G();if(mode==='best'){C.own().forEach(r=>{if(!r.tac)r.tac={ta:'任',kumi:'任'};fs0.push(best(r));});if(b===0||b%6===0)g.oshi=C.own().filter(r=>r.age<=24).sort((a,c)=>C.dsF0(c)-C.dsF0(a)).slice(0,3).map(r=>r.id);}
 else C.own().forEach(r=>fs0.push(C.dsF0(r)));
 const asum=r=>Object.values(r.a).reduce((s,x)=>s+x,0)/Object.keys(r.a).length;const pre={};C.own().forEach(r=>pre[r.id]=asum(r));
 while(G().phase==='train'){C.doWeek();C.own().forEach(r=>{wkN++;if(r.inj)injW++;trS.push(r.tr==null?50:r.tr);});}C.own().forEach(r=>{if(pre[r.id]!=null&&r.age<30){dG+=asum(r)-pre[r.id];dN++;}});
 while(G().phase==='basho')C.advanceDay();let k=0;while(G().ev.length&&k++<60){if(G().ev[0].k==='scand')scd++;C.resolveEv(G().ev[0].id,0);}if(!C.nextCycle()){G().ev=[];C.nextCycle();}}catch(e){err.push(String(e.stack).slice(0,300));break;}}
const h=C.me();const law=h.law||{};const st=[0,0,0];C.LAWS.forEach(w=>st[law[w.id]||0]++);
const kak=Object.values(G().R).filter(r=>r.kakD&&r.h===0).map(r=>r.n);
const mean=a=>a.reduce((s,x)=>s+x,0)/Math.max(1,a.length);
const P=C.own().filter(r=>r.age<=26);const potA=P.reduce((a,r)=>a+ctx.potOf(r),0)/Math.max(1,P.length);const os=(G().oshi||[]).map(id=>{const r=G().R[id];return r?[r.n,+C.dsF0(r).toFixed(2)]:null});console.log(JSON.stringify({素質26歳以下:+potA.toFixed(2),mode,seed:sS,伸び:+(dG/dN*100).toFixed(2),合い具合の平均:+mean(fs0).toFixed(3),法則:{知らない:st[0],ヒント:st[1],発見:st[2]},突き抜けた:kak,けが:+(injW/wkN*100).toFixed(1),信頼:+mean(trS).toFixed(1),不祥事:scd,err}));
