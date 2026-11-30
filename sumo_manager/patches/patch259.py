# v255 -> v256:お金持ちの部屋を厳しく(ダルマさん「資金力が豊富な部屋は厳しくする?」→ 案 1〜3 →「実施」)。
#   案 1 税金:年に 1 回(その年の最後の場所の収支で)、1 年のもうけに所得税(速算表・復興特別所得税 2.1% 込み)と住民税 10% をかける。
#         控除は 150 万円とみなす(推定)。部屋のもうけを丸ごと親方の所得とみなすのも推定。赤字の年はかからない。
#         出典:国税庁 No.2260 所得税の税率(195万 5%・330万 10%・695万 20%・900万 23%・1800万 33%・4000万 40%・それ超 45%、復興特別所得税 2.1%)。
#   案 2 大部屋の出費:関取に上がったときの持ち出し(新十両 300 万・新入幕 300 万・大関 1000 万・横綱 2000 万円、推定)、
#         弟子 20 人をこえる分 1 人 4 万円/場所の裏方の手当(推定)。
#   案 3 つき合いの頼みごと(出来事 kifu):評判 45 以上で場所ごとに 10%+(評判−45)×0.5% の見込み。地元の祭り・被災地への寄付・一門の会の世話役・母校の土俵。
#         費用 100+評判×5+関取×40 万円(推定)。引き受ける 評判 +1・後援会 +(10+関取×2)/少しだけ 費用 35%・評判 +0.3/断る 評判 −0.8。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=255;\nconst SAVE='sumoManager255',SAVE254", "const APPV=256;\nconst SAVE='sumoManager256',SAVE255='sumoManager255',SAVE254")
rep('[SAVE254,SAVE253', '[SAVE255,SAVE254,SAVE253')
rep('<title>Grand Sumo Manager v255', '<title>Grand Sumo Manager v256')
rep(" const tin=F.in.reduce((s,x)=>s+x[1],0),tout=F.out.reduce((s,x)=>s+x[1],0);",
    " try{fin256(F,o,n);}catch(e){console.error(e);}\n const tin=F.in.reduce((s,x)=>s+x[1],0),tout=F.out.reduce((s,x)=>s+x[1],0);")
js = r'''/* v256 お金持ちの部屋を厳しく:税金・大部屋の出費・つき合いの頼みごと */
/* 所得税(速算表、万円)×1.021+住民税 10%。控除 150 万円とみなす(推定) */
function taxY(p){const x=Math.max(0,p-150);if(!x)return 0;const B=[[195,.05,0],[330,.1,9.75],[695,.2,42.75],[900,.23,63.6],[1800,.33,153.6],[4000,.4,279.6],[1e12,.45,479.6]];const b=B.find(b=>x<=b[0]);return Math.round((x*b[1]-b[2])*1.021+x*.1);}
function plv(r){if(/横綱/.test(r.rk||''))return 4;if(/大関/.test(r.rk||''))return 3;return r.d===0?2:r.d===1?1:0;}
const PROMC={1:['新十両の支度と祝賀会',300],2:['新入幕の祝賀会',300],3:['大関昇進の伝達式と祝賀会',1000],4:['横綱昇進の伝達式・綱打ち・祝賀会',2000]};
function fin256(F,o,n){
 /* 案 2:昇進の持ち出し */
 for(const r of o){const L=plv(r);if(r._pl==null){r._pl=L;continue;}if(L>r._pl){for(let k=r._pl+1;k<=L;k++){const c=PROMC[k];if(c)F.out.push([c[0]+'('+r.n+')',c[1]]);}r._pl=L;}}
 /* 案 2:大部屋の裏方 */
 if(n>20)F.out.push(['大部屋の裏方の手当・事務の雑費(弟子 '+n+' 人)',(n-20)*4]);
 /* 案 1:税金(その年の最後の場所) */
 if(G.bnum%6===0){const y=G.yacc||{i:0,o:0};const ti=y.i+F.in.reduce((s,x)=>s+x[1],0),to=y.o+F.out.reduce((s,x)=>s+x[1],0);const p=Math.round(ti-to);const t=taxY(p);
  if(t>0){F.out.push(['所得税・住民税(この 1 年のもうけ '+man(p)+' にかかる)',t]);G.taxH=G.taxH||[];G.taxH.push({b:G.bnum,p:p,t:t});if(G.taxH.length>40)G.taxH.shift();
   addNews('この 1 年の部屋のもうけは '+man(p)+'。所得税と住民税 '+man(t)+' を納めました。');}}}
/* 案 3:つき合いの頼みごと */
const KIFU=[['matsuri','地元の祭りへの協賛','地元の町内会から、秋祭りへの協賛と、弟子たちの手伝いを頼まれました。'],
 ['saigai','被災地への寄付と慰問','大きな災害がありました。被災地への寄付と、弟子たちの慰問(ちゃんこのふるまい)を考えています。'],
 ['ichimon','一門の会の世話役','一門の会の世話役が回ってきました。会場や料理の費用は世話役の部屋が多めに持つのが通例です。'],
 ['bokou','母校の土俵の改修','弟子の母校から、古くなった土俵と稽古場の改修への寄付を頼まれました。']];
Object.assign(EVT,{kifu:{t:'つき合いの頼みごと',d:e=>(KIFU.find(x=>x[0]===e.ty)||KIFU[0])[2]+'費用はおよそ '+man(e.cost)+'。評判の高い部屋には、こうした頼みごとがよく来ます。',
 c:e=>['引き受ける('+man(e.cost)+')','少しだけ協力する('+man(Math.round(e.cost*.35))+')','断る'],
 ap:(e,i)=>{const sk=own().filter(r=>r.d<=1).length;const nm=(KIFU.find(x=>x[0]===e.ty)||KIFU[0])[1];
  if(i===0){G.money-=e.cost;G.rep=cl(G.rep+1,0,100);const nn=10+sk*2;G.sup+=nn;return nm+'を引き受けました。費用 '+man(e.cost)+'。評判 +1、後援会員が '+nn+' 人増えました。';}
  if(i===1){const c=Math.round(e.cost*.35);G.money-=c;G.rep=cl(G.rep+.3,0,100);return nm+'に少しだけ協力しました。費用 '+man(c)+'。評判 +0.3。';}
  G.rep=cl(G.rep-.8,0,100);return nm+'を断りました。「あの部屋は付き合いが悪い」と言われ、評判 −0.8。';}}});
{const ge0=genEvents;genEvents=function(){ge0.apply(this,arguments);try{if(G.rep>=45&&!G.ev.some(e=>e.k==='kifu')&&Math.random()<.1+(G.rep-45)*.005){const L=KIFU.filter(x=>x[0]!=='ichimon'||me().ic>=0);const ty=pick(L)[0];const sk=own().filter(r=>r.d<=1).length;G.ev.push({k:'kifu',ty:ty,cost:Math.round(100+G.rep*5+sk*40)});}}catch(z){console.error(z);}};}
'''
rep('/* ========== 画面', js + '/* ========== 画面')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
