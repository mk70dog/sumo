/* v340 親方の能力の決め方を変える(ダルマさん「最高位や親方の年数も入れる形に変える 多少メリハリをつける」→「親方年数は技術より見る目、相談役など人柄、対応力のスキルを上げる 現役の年数 最高位 三賞 優勝 などを 技術面、体作りなどのスキルを上げる」→「実施」)。数字はすべて推定。
 現役の記録 OYREC(data/oyrec2026.txt。sumodb.sumogames.de の力士の画面、2026-12-02):初土俵・引退・幕内優勝・殊勲・敢闘・技能(三賞の行がないものは 0)。
 ① 技術(押し・四つ・技)=最高位の土台(横綱 12.5・大関 11.5・関脇 9.5・小結 8.5・前頭上位 7.5・前頭中 6.5・前頭下 6・十両 5.5) + 型の得意/苦手(得意は 1.5 倍) + 現役の年数(15 年で +1.5) + 殊勲賞・幕内優勝(型の得意な指導に 1 回 +0.3、それぞれ最大 +1.5) + 技能賞(技指導に 1 回 +0.4、最大 +2)
    体作り=土台 −1 + 型の分 + 現役の年数(15 年で +1) + 敢闘賞(1 回 +0.3、最大 +1.5)
    (全体の平均が前の決め方とほぼ同じ 10〜11 になるようにした。育つ環境の釣り合いを変えないため)
 ② 親方の年数(引退から)→ 心の指導・相談(7 から最大 +6、理事長・理事は +1)・目利き(6 から最大 +7)。部屋付き親方の人柄(9 から最大 +6)・教え方(8 から最大 +6)。
 ③ 名前から決まるゆらぎ ±1.5。能力は 1〜20。今の保存データの親方は変えない(新しく始めた部屋・独立・部屋付き親方から)。 */
(function(){
function rq2(b){b=String(b||'');if(/横綱/.test(b))return 14;if(/大関/.test(b))return 13;if(/関脇/.test(b))return 11;if(/小結/.test(b))return 10;
 if(/前頭/.test(b)){const n=/筆頭/.test(b)?1:+((b.match(/\d+/)||[8])[0]);return n<=3?9:n<=9?8:7.5;}if(/十両/.test(b))return 7;return 6;}
const yr=s=>{if(!s)return null;const p=String(s).split('.');return +p[0]+((+p[1]||1)-1)/12;};
function hz(n){let h=0;for(const c of String(n))h=(h*31+c.charCodeAt(0))>>>0;return ()=>{h=(h*1103515245+12345)>>>0;return (h>>>8)/16777216;};}
function typeOf(mo,nm){const R=(typeof REALH!=='undefined')?REALH.find(x=>x[2]===mo||x[0]===nm):null;if(R&&OYAB[R[5]])return R[5];const r=hz('type|'+mo)();return r<.34?'押':r<.72?'四':'技';}
window.oySk2=function(mo,best,oyT,post,since){const rec=OYREC[mo];const q=rq2(best)-1.5;const o=OYAB[oyT]||OYAB['四'];const f=d=>d>0?d*1.5:d;
 const hat=rec?yr(rec[0]):null,itai=rec?yr(rec[1]):(since?yr(String(since).replace('-','.')):null);
 const car=hat&&itai?Math.max(0,itai-hat):12,oyaY=itai?Math.max(0,2026.9-itai):10;const yu=rec?+rec[2]:0,S=rec?+rec[3]:0,K=rec?+rec[4]:0,Gn=rec?+rec[5]:0;
 const rn=hz('oy|'+mo),nz=()=>(rn()+rn()-1)*1.5;const carB=Math.min(1.5,car/10);const tk={押:'osh',四:'yot',技:'waz'}[oyT]||'yot';
 const sk={osh:q+f(o.osh-11)+carB,yot:q+f(o.yot-11)+carB,waz:q+f(o.waz-11)+carB,tai:q-1+f(o.tai-10)+Math.min(1,car/15)+Math.min(1.5,K*.3),
  sei:7+Math.min(6,oyaY/3.5)+(o.sei-10)+(/理事/.test(post||'')?1:0),meki:6+Math.min(7,oyaY/3)+(o.meki-10)};
 sk[tk]+=Math.min(1.5,S*.3)+Math.min(1.5,yu*.3);sk.waz+=Math.min(2,Gn*.4);
 for(const k in sk)sk[k]=Math.round(Math.max(1,Math.min(20,sk[k]+nz())));return sk;};
window.oyHT=function(mo,since){const rec=OYREC[mo];const itai=rec?yr(rec[1]):(since?yr(String(since).replace('-','.')):null);const oyaY=itai?Math.max(0,2026.9-itai):10;const rn=hz('ht|'+mo),nz=()=>(rn()+rn()-1)*1.5;
 return {hito:Math.round(Math.max(3,Math.min(19,9+Math.min(6,oyaY/3)+nz()))),tch:Math.round(Math.max(3,Math.min(19,8+Math.min(6,oyaY/3.5)+nz())))};};
const tOf=n=>TOSHI.find(t=>t[0]===n);
window.oySkByMyo=function(n,oyT){const t=tOf(n);if(!t)return null;return oySk2(t[4],t[5],oyT||typeOf(t[4],t[2]),t[1],t[7]);};
/* 独立・部屋付き親方(v319 の dokSk を置き換え) */
dokSk=function(n){return oySkByMyo(n);};window.dokSk=dokSk;
const sft=staffFromToshi;staffFromToshi=function(t,k){const s=sft(t,k);try{const sk=oySkByMyo(t.n);if(sk)s.sk=Object.assign({},sk);const ht=oyHT(t.mo,t.since);s.hito=ht.hito;s.tch=ht.tch;}catch(e){}return s;};
/* 独立して始めたとき:親方の型は選んだ型で計算し直す */
const ngd=newGameDok;newGameDok=function(en,wsN,oyT){ngd(en,wsN,oyT);try{const sk=oySkByMyo(en,G&&G.heya&&G.heya[0]&&G.heya[0].oyT||oyT);if(sk&&G&&G.heya&&G.heya[0])G.heya[0].oy=Object.assign({},sk);}catch(e){}};
})();
