# v455 二人相撲の本場所を面白く(見本 tp_A・tp_A2。ダルマさん「2人相撲時の本場所を面白くする方法は?」→「全て実施」→
#   「対戦になった場合は同時に土俵で見る仕組みは作れる?」→「実施」)
# 1. 部屋対抗戦:ふたりの部屋の力士の勝ち数(全部の番付)を毎日足して競う。場所の欄の下に得点板。千秋楽で多いほうに 評判 +3・後援会のご祝儀 200 万円(推定)。
# 2. 部屋対決:ふたりの部屋の力士どうしの取組。明日の取組に帯、今日の結果のいちばん上に結果の箱(両方の師匠の話・新聞の見出し)。ニュースにも出す。
# 3. 立ち合いの読み合い:部屋対決のときだけ、立ち合いの作戦(真っ向・張り差し・変化)が「じゃんけん」になる。相手には見えない。
#    真っ向は張り差しに強い(当たりが少し強くなる)・張り差しは変化に強い(変化が決まりにくい)・変化は真っ向に強い(変化が決まりやすい)。大きさは推定。
# 4. 予想合戦:毎日、相手の注目の力士が明日勝つか負けるかを予想。千秋楽で多く当てたほうに 評判 +1(推定)。
# 5. 優勝争い:ふたりの部屋の力士が同じ番付の優勝争い(トップと 1 勝差まで・8 日目から)にいると札を出す。決定戦で当たったらニュース。
# 6. 判官びいき:勝ち数の差が 10 以上ひらいたら、負けている部屋の力士の気力 +2(毎日。推定)。
# 7. 同時に土俵で見る:部屋対決の「土俵で見る」を押すと、相手の iPad に「一緒に見ますか?」。一緒に見るなら 10 秒数えて同時に始める。
#    30 秒たって返事がなければ、押した側だけで見る。再生は取組の番号から作る(dhSeed)ので、2 台で同じ動きになる。合図は host.json・guest.json の tw に入れる。
# 予想は プレイヤーごとのデータ(PKEYS に tpy)に入れる。子の予想は差分の ['P',子の番号,'tpy',…] で親に届く(親の予想とぶつからない)。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=454;", "const APPV=455;")
rep("const SAVE='sumoManager454',SAVE453", "const SAVE='sumoManager455',SAVE454='sumoManager454',SAVE453")
rep('[SAVE453,SAVE452,SAVE451', '[SAVE454,SAVE453,SAVE452,SAVE451')
rep("<title>It's a Sumo World v454", "<title>It's a Sumo World v455")
# 立ち合いの読み合い(変化):部屋対決のときだけ変化の決まりやすさを動かす
rep("-(tac[y].ta==='受'?.9:0));", "-(tac[y].ta==='受'?.9:0)-(typeof tpHv==='function'?tpHv(X,Y):0));")
js=r"""<script>/* v455 二人相撲の本場所:部屋対抗戦・部屋対決・立ち合いの読み合い・予想合戦・優勝争い・判官びいき・同時に土俵で見る(見本 tp_A・tp_A2) */
(function(){
if(PKEYS.indexOf('tpy')<0)PKEYS.push('tpy');
const BEAT={真:'張',張:'変',変:'真'};/* 左が右に強い */
const TN={任:'おまかせ',真:'真っ向',張:'張り差し',変:'変化'};
let TPX=null;
function tpHs(){if(!G||!G.P||G.P.length<2)return null;return [G.P[0].h,G.P[1].h];}
function tpOn(){return !!(tpHs()&&G.phase==='basho'&&G.B&&G.B.rec);}
function oppH(){const H=tpHs();if(!H)return -1;return H[0]===ME()?H[1]:H[0];}
function isVsP(a,b){const A=G.R[a],Q=G.R[b];return !!(tpHs()&&A&&Q&&A.h!==Q.h&&isPH(A.h)&&isPH(Q.h));}
function decl(id){const B=G.B,r=G.R[id];const t=(B&&B.tac&&B.tac[id])||(r&&r.tac)||{};return BEAT[t.ta]?t.ta:null;}
function rdAdv(a,b){const x=decl(a),y=decl(b);if(!x||!y||x===y)return null;if(BEAT[x]===y)return a;if(BEAT[y]===x)return b;return null;}
const WIN=x=>x&&(x.r==='○'||x.r==='□'),LOS=x=>x&&(x.r==='●'||x.r==='■');
function wOn(h,d){const B=G.B;let n=0;if(!B||d<1)return 0;for(const id in B.rec){const r=G.R[id];if(r&&r.h===h&&WIN(B.rec[id].res[d-1]))n++;}return n;}
function wTo(h,dd){const B=G.B;let n=0;if(!B)return 0;for(const id in B.rec){const r=G.R[id];if(!r||r.h!==h)continue;const R=B.rec[id].res;for(let i=0;i<dd;i++)if(WIN(R[i]))n++;}return n;}
function recTo(id,dd){const c=G.B.rec[id];let w=0,l=0;if(!c)return [0,0];for(let i=0;i<dd;i++){const x=c.res[i];if(WIN(x))w++;else if(x&&(LOS(x)||x.r==='や'))l++;}return [w,l];}
function hsh(s){let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h;}
const hn=h=>G.heya[h]?G.heya[h].n:'?';
const dN=d=>d===15?'千秋楽':d===1?'初日':d+'日目';
/* ---- 3. 立ち合いの読み合い ---- */
window.tpHv=function(X,Y){if(!TPX||TPX.t[X.id]!=='変')return 0;const y=TPX.t[Y.id];return y==='真'?-.5:y==='張'?.8:0;};
const tm0=taMod;taMod=function(r,t,o){let v=tm0.apply(this,arguments);if(TPX&&TPX.adv===r.id&&TPX.t[r.id]==='真'&&t.ta==='真'&&o.ta==='張')v+=1.2;return v;};window.taMod=taMod;
const db0=doBout;doBout=function(a,b,day){if(!isVsP(a,b))return db0.apply(this,arguments);
 const ta=decl(a),tb=decl(b),adv=rdAdv(a,b);TPX={adv:adv,t:{[a]:ta,[b]:tb}};let res;try{res=db0.apply(this,arguments);}finally{TPX=null;}
 try{res.tp=1;res.b=b;res.rdA=ta||'任';res.rdB=tb||'任';res.adv=adv;}catch(e){}return res;};
/* ---- 6. 判官びいき と 2. 部屋対決のニュース ---- */
const ad1=advanceDay;advanceDay=function(){const on=tpOn();const H=tpHs();let day=0;
 try{if(on){const B=G.B;day=B.day+1;B.tpHb=null;if(B.day>=1){const w0=wTo(H[0],B.day),w1=wTo(H[1],B.day);if(Math.abs(w0-w1)>=10){const hb=w0<w1?H[0]:H[1];B.tpHb=hb;
   for(const id in B.rec){const r=G.R[id];if(r&&r.h===hb&&!B.rec[id].ky)r.mor=cl(r.mor+2,0,100);}}}}}catch(e){console.error(e);}
 const out=ad1.apply(this,arguments);
 try{if(on&&Array.isArray(out))out.filter(b=>b&&b.tp).forEach(b=>{const W=G.R[b.w],L=G.R[b.l];if(!W||!L)return;
   const t='〔部屋対決〕'+dN(day)+' '+W.n+'('+hn(W.h)+')が'+b.k+'で'+L.n+'('+hn(L.h)+')を破りました。'+(b.adv?'立ち合いは'+G.R[b.adv].n+'の読み勝ち。':'');
   H.forEach(h=>inP(h,()=>addNews(t)));});}catch(e){console.error(e);}
 return out;};
/* ---- 4. 予想合戦 ---- */
function tpTarget(){const B=G.B;if(!B||B.day>=15)return null;const oh=oppH();if(oh<0)return null;
 const inCur=id=>(B.cur||[]).some(p=>(p[0]===id||p[1]===id)&&B.rec[p[0]]&&B.rec[p[1]]&&!B.rec[p[0]].ky&&!B.rec[p[1]].ky);
 let L=[];try{L=(inP(oh,()=>oshiL())||[]).filter(Boolean);}catch(e){}
 let t=L.find(r=>inCur(r.id));
 if(!t)t=G.order.map(id=>G.R[id]).filter(r=>r&&r.h===oh&&!r.ret&&inCur(r.id)).sort((x,y)=>x.pos-y.pos)[0];
 return t||null;}
function predRec(h,dd){const y=pv(h,'tpy');let w=0,l=0;if(!y||y.bn!==G.bnum||!G.B)return [0,0];
 for(const d in (y.p||{})){if(+d>dd)continue;const q=y.p[d];const c=G.B.rec[q.id];const x=c&&c.res[+d-1];const a=WIN(x)?'○':LOS(x)?'●':null;if(!a)continue;if(a===q.g)w++;else l++;}return [w,l];}
window.tpPick=function(g){if(!tpOn())return;const t=tpTarget();if(!t)return;const d=G.B.day+1;if(!G.tpy||G.tpy.bn!==G.bnum)G.tpy={bn:G.bnum,p:{}};G.tpy.p[d]={id:t.id,g:g};save();const y=window.scrollY;render();window.scrollTo(0,y);};
window.tpTac=function(id,k){if(!G.B||!G.R[id])return;setBT(id,'ta',k);const y=window.scrollY;render();window.scrollTo(0,y);};
/* ---- 1. 千秋楽:部屋対抗戦・予想合戦・決定戦 ---- */
const eb0=endBasho;endBasho=function(){let T=null;try{if(tpOn()){const H=tpHs();T={H:H,w:H.map(h=>wTo(h,15)),p:H.map(h=>predRec(h,15))};}}catch(e){console.error(e);}
 const r=eb0.apply(this,arguments);
 try{if(T){const H=T.H,w=T.w,p=T.p;const win=w[0]>w[1]?0:w[1]>w[0]?1:-1;const pw=p[0][0]>p[1][0]?0:p[1][0]>p[0][0]?1:-1;
  if(win>=0)inP(H[win],()=>{G.rep=cl(G.rep+3,0,100);G.money+=200;});
  if(pw>=0)inP(H[pw],()=>{G.rep=cl(G.rep+1,0,100);});
  const m1='〔部屋対抗戦〕'+hn(H[0])+' '+w[0]+' 勝 − '+w[1]+' 勝 '+hn(H[1])+'。'+(win<0?'引き分けでした。':hn(H[win])+'部屋の勝ち。');
  const m2='〔予想合戦〕'+hn(H[0])+' '+p[0][0]+' 勝 '+p[0][1]+' 敗・'+hn(H[1])+' '+p[1][0]+' 勝 '+p[1][1]+' 敗。'+(pw<0?'引き分け。':hn(H[pw])+'部屋の勝ち。');
  const po=((G.last&&G.last.po)||[]).filter(x=>{const hs=new Set(x.ids.map(id=>G.R[id]&&G.R[id].h));return hs.has(H[0])&&hs.has(H[1]);});
  const m3=po.map(x=>{const W=G.R[x.w];return '〔部屋対決〕'+DN[x.d]+'の優勝決定戦に、ふたりの部屋の力士がそろって出ました。'+(H.includes(W.h)?W.n+'('+hn(W.h)+')が制しました!':'制したのは'+W.n+'('+hn(W.h)+')でした。');});
  H.forEach((h,i)=>inP(h,()=>{m3.forEach(t=>addNews('🔥 '+t));addNews(m2+(pw===i?'評判 +1。':''));addNews(m1+(win===i?'評判 +3・後援会からご祝儀 200 万円。':''));}));
  if(G.last)G.last.tp={H:H,w:w,p:p,win:win,pw:pw,po:m3};}}catch(e){console.error(e);}
 return r;};
const bem0=bashoEndModal;bashoEndModal=function(){const r=bem0.apply(this,arguments);
 try{const T=G&&G.last&&G.last.tp;const bx=document.getElementById('mbox');if(T&&bx&&document.getElementById('mdl').classList.contains('on')&&!bx.querySelector('.tpe')){const H=T.H;
  const h='<div class="tpe"><b>部屋対抗戦</b> '+esc(hn(H[0]))+' '+T.w[0]+' − '+T.w[1]+' '+esc(hn(H[1]))+' → '+(T.win<0?'引き分け':esc(hn(H[T.win]))+'部屋の勝ち(評判 +3・ご祝儀 200 万円)')+
   '<br><b>予想合戦</b> '+T.p[0][0]+' 勝 '+T.p[0][1]+' 敗 − '+T.p[1][0]+' 勝 '+T.p[1][1]+' 敗 → '+(T.pw<0?'引き分け':esc(hn(H[T.pw]))+'部屋の勝ち(評判 +1)')+(T.po&&T.po.length?'<br>🔥 '+T.po.map(esc).join('<br>🔥 '):'')+'</div>';
  const h2=bx.querySelector('h2');if(h2)h2.insertAdjacentHTML('afterend',h);else bx.insertAdjacentHTML('afterbegin',h);}}catch(e){console.error(e);}
 return r;};
/* ---- 画面 ---- */
function tpHid(){return !!document.querySelector('#app .r1.fuse');}
function vsPairs(){const B=G.B;return (B.cur||[]).filter(p=>isVsP(p[0],p[1]));}
function yuChip(dd){if(dd<8)return '';const H=tpHs();let out='';
 for(const d of [0,1]){let ids=[];try{ids=divIds(d);}catch(e){continue;}const R=ids.map(id=>[id,recTo(id,dd)]);let mx=-1;R.forEach(x=>{mx=Math.max(mx,x[1][0]);});
  const top=R.filter(x=>x[1][0]>=mx-1&&!G.B.rec[x[0]].ky).sort((a,b)=>b[1][0]-a[1][0]);
  const b=H.map(h=>top.find(x=>G.R[x[0]].h===h));if(!b[0]||!b[1])continue;
  out+='<span class="tpc g">優勝争い('+(d===0?'幕内':'十両')+'):'+b.map(x=>esc(G.R[x[0]].n)+'('+esc(hn(G.R[x[0]].h))+')'+x[1][0]+'勝'+x[1][1]+'敗').join(' ・ ')+'</span>';}
 return out;}
function topPanel(){const B=G.B,me=ME(),op=oppH(),H=[me,op];const hid=tpHid();const dd=Math.max(0,Math.min(15,B.day-(hid?1:0)));
 const w=H.map(h=>wTo(h,dd)),tw=H.map(h=>wOn(h,dd));const tot=w[0]+w[1];const pa=tot?Math.round(w[0]/tot*100):50;
 const nx=vsPairs().length;const pm=predRec(me,dd),po=predRec(op,dd);
 let h='<div class="pn tpP" data-hid="'+(hid?1:0)+'"><h2>部屋対抗戦<span class="sub">二人相撲・15 日間の勝ち数で競う</span></h2>'+
  '<div class="tpk"><div class="tph">'+esc(hn(me))+'部屋<b>'+w[0]+'</b></div><div class="tvs">'+(dd?dN(dd)+'まで':'初日の前')+'<br>勝ち数</div><div class="tph">'+esc(hn(op))+'部屋<b class="o">'+w[1]+'</b></div></div>'+
  '<div class="tpbar"><i style="width:'+pa+'%;background:#c9a24a"></i><i style="flex:1;background:#3f6fb8"></i></div>'+
  '<div class="tpd">'+(hid&&B.day>=1?'今日の勝ち数は、取組を見終わると足されます ・ ':dd?dN(dd)+'は '+tw[0]+' 勝 − '+tw[1]+' 勝 ・ ':'')+'千秋楽で勝ち数の多い部屋に 評判 +3・後援会のご祝儀 200 万円</div><div class="tpcs">'+
  (nx?'<span class="tpc r tpgo" onclick="tpGoNx()">部屋対決 '+dN(B.day+1)+' '+nx+' 番 ・ 作戦を選ぶ ›</span>':'')+yuChip(dd)+
  (B.tpHb!=null&&isPH(B.tpHb)?'<span class="tpc b">判官びいき:'+esc(hn(B.tpHb))+'部屋に声援(気力 +2)</span>':'')+
  '<span class="tpc">予想合戦 '+pm[0]+' 勝 '+pm[1]+' 敗(相手 '+po[0]+' 勝 '+po[1]+' 敗)</span></div>';
 const t=tpTarget();
 if(t){const d=B.day+1;const y=G.tpy&&G.tpy.bn===G.bnum&&G.tpy.p?G.tpy.p[d]:null;const cur=y&&y.id===t.id?y.g:null;
  const p=(B.cur||[]).find(x=>x[0]===t.id||x[1]===t.id);const o=p?G.R[p[0]===t.id?p[1]:p[0]]:null;
  h+='<div class="tpq">予想合戦:相手の注目 <b>'+esc(t.n)+'</b>('+esc(t.rkS||'')+(o?'・対 '+esc(o.n):'')+')は'+dN(d)+'に勝つ? <span class="tpy"><button class="btn sm'+(cur==='○'?' on':'')+'" onclick="tpPick(\'○\')">勝つ ○</button><button class="btn sm'+(cur==='●'?' on':'')+'" onclick="tpPick(\'●\')">負ける ●</button></span><span class="mute">千秋楽に多く当てたほうに 評判 +1</span></div>';}
 return h+'</div>';}
window.tpGoNx=function(){if(typeof bsGo==='function')bsGo('nx');setTimeout(()=>{const e=document.querySelector('#app .tpvs');if(e)e.scrollIntoView({behavior:'smooth',block:'center'});},30);};
const CMW=['稽古どおりの相撲。よく前に出た','相手の部屋には負けられない。よくやった','立ち合いで勝負が決まった。次も頼む','若いのが意地を見せてくれた'];
const CML=['次は負けません','まだ稽古が足りない。出直しです','相手が一枚上だった。勉強になった','立ち合いで後手に回った。そこだけです'];
const HL=['%A vs %B、%Dも火花','%A と %B、意地のぶつかり合い','土俵に部屋の看板 ― %A vs %B'];
function resBox(b,i,L){const W=G.R[b.w],Lr=G.R[b.l];if(!W||!Lr)return '';const fuse=typeof fzC==='function'&&fzC(b);
 const ix=(UI.dhO||[]).findIndex(x=>x&&x.w===b.w&&x.l===b.l);const btn=ix>=0?'<button class="dhbtn" onclick="dhOpen(\'o\','+ix+')">▶ 土俵で見る</button>':'';
 if(fuse)return '<div class="tpt"><span class="lb">部屋対決</span>'+dN(b.day)+' <b>'+esc(W.n)+'</b>('+esc(hn(W.h))+')対 <b>'+esc(Lr.n)+'</b>('+esc(hn(Lr.h))+') ・ 結果は土俵で'+btn+'</div>';
 const s=hsh(b.w+':'+b.l+':'+G.bnum);const ta=id=>id===b.a?b.rdA:b.rdB;
 const rd=(b.rdA&&(b.rdA!=='任'||b.rdB!=='任'))?'<div class="tprd">立ち合い:'+esc(W.n)+' '+TN[ta(W.id)||'任']+' / '+esc(Lr.n)+' '+TN[ta(Lr.id)||'任']+(b.adv?' → <b>'+esc(G.R[b.adv].n)+'の読み勝ち</b>':'')+'</div>':'';
 const H=tpHs();const dd=b.day;const w0=wTo(H[0],dd),w1=wTo(H[1],dd);const lead=w0===w1?'部屋対抗戦は '+w0+' 勝で並ぶ':'部屋対抗戦は'+hn(w0>w1?H[0]:H[1])+'が '+Math.abs(w0-w1)+' 差';
 const hl=HL[s%HL.length].replace('%A',hn(W.h)).replace('%B',hn(Lr.h)).replace('%D',dN(dd));
 return '<div class="tpt"><span class="lb">部屋対決</span>'+dN(b.day)+' <b>'+esc(W.n)+'</b> ○ '+esc(b.k)+' ● <b>'+esc(Lr.n)+'</b>('+esc(hn(Lr.h))+')'+btn+rd+
  '<div class="tpcm">'+esc(hn(W.h))+'親方「'+CMW[s%CMW.length]+'」 ・ '+esc(hn(Lr.h))+'親方「'+CML[Math.floor(s/8)%CML.length]+'」'+(i===L-1?'<br>新聞:「'+esc(hl)+' ― '+esc(lead)+'」':'')+'</div></div>';}
function loBox(lo){const H=[ME(),oppH()];const fu=typeof fzC==='function'&&lo.some(b=>fzC(b));const d=lo[0].day;
 const w=H.map(h=>lo.filter(b=>G.R[b.w].h===h).length);const s=hsh(d+':'+G.bnum);const hl=HL[s%HL.length].replace('%A',hn(H[0])).replace('%B',hn(H[1])).replace('%D',dN(d));
 const w0=wTo(H[0],d),w1=wTo(H[1],d);const lead=w0===w1?'部屋対抗戦は '+w0+' 勝で並ぶ':'部屋対抗戦は'+hn(w0>w1?H[0]:H[1])+'が '+Math.abs(w0-w1)+' 差';
 return '<div class="tpt"><span class="lb">部屋対決</span>'+dN(d)+' 幕下以下の部屋対決 '+lo.length+' 番'+(fu?' ・ 結果は取組を見終わると出ます':':'+esc(hn(H[0]))+' '+w[0]+' 勝 − '+w[1]+' 勝 '+esc(hn(H[1]))+'<div class="tpcm">新聞:「'+esc(hl)+' ― '+esc(lead)+'」</div>')+'</div>';}
function nxBands(){const B=G.B,me=ME();const sec=document.querySelector('#app [data-bs="nx"]');if(!sec)return;let n=0;
 vsPairs().forEach(p=>{const m=G.R[p[0]].h===me?p[0]:G.R[p[1]].h===me?p[1]:null;if(m==null)return;const o=m===p[0]?p[1]:p[0];const O=G.R[o],M=G.R[m];
  const br=[...sec.querySelectorAll('.br')].find(x=>{const c=x.querySelector('.c span');return c&&c.textContent.trim()===O.n;});if(!br||br.classList.contains('tpvs'))return;br.classList.add('tpvs');n++;
  const t=(B.tac&&B.tac[m])||M.tac||{};const cur=t.ta||'任';
  br.insertAdjacentHTML('beforeend','<div class="tpband" onclick="event.stopPropagation()"><span class="lb">部屋対決</span><span class="tpl">立ち合い</span>'+['任','真','張','変'].map(k=>'<button class="btn sm'+(cur===k?' on':'')+'" onclick="event.stopPropagation();tpTac('+m+',\''+k+'\')">'+TN[k]+'</button>').join('')+(TN[cur]?'':'<span class="mute tpl">いまは別の作戦(読み合いには入りません)</span>')+'</div>');});
 if(n&&!sec.querySelector('.tphint')){const h=sec.querySelector('h2');if(h)h.insertAdjacentHTML('afterend','<div class="tphint">赤い枠は<b>部屋対決</b>(ふたりの部屋の力士どうし)。立ち合いは読み合い:真っ向は張り差しに強く、張り差しは変化に強く、変化は真っ向に強い(少し有利・不利)。おまかせは読み合いに入りません。</div>');}}
function deco(){if(!tpOn()||UI.view!=='basho')return;const app=document.getElementById('app');if(!app)return;
 const P=app.querySelector(':scope > .pn');if(P&&!app.querySelector('.tpP'))P.insertAdjacentHTML('afterend',topPanel());
 const rp=[...app.querySelectorAll('.pn')].find(p=>{const h=p.querySelector('h2');return h&&/日目の結果|千秋楽の結果/.test(h.textContent);});
 if(rp&&!rp.querySelector('.tpres')){const L=((G.B&&G.B.last)||[]).filter(b=>b&&b.tp&&!b.fus);if(L.length){const at=rp.querySelector('.fzbar')||rp.querySelector('h2');const sk=L.filter(b=>G.R[b.w]&&G.R[b.l]&&(G.R[b.w].d<=1||G.R[b.l].d<=1)),lo=L.filter(b=>sk.indexOf(b)<0);
   at.insertAdjacentHTML('afterend','<div class="tpres">'+sk.map((b,i)=>resBox(b,i,lo.length?-1:sk.length)).join('')+(lo.length?loBox(lo):'')+'</div>');}}
 nxBands();}
const rn=render;render=function(){const x=rn.apply(this,arguments);try{deco();}catch(e){console.error(e);try{sysLog('エラー','部屋対抗戦の欄:'+(e&&e.stack||e));}catch(z){}}return x;};
/* 取組を見終わったら得点板を書き直す(結果を伏せる がオンのとき) */
setInterval(()=>{try{const p=document.querySelector('#app .tpP');if(p&&p.dataset.hid==='1'&&!tpHid()){p.outerHTML=topPanel();const r=document.querySelector('#app .tpres');if(r){r.remove();deco();}}}catch(e){}},1000);
/* ---- 7. 同時に土俵で見る ---- */
const MPW={out:null,ans:null,seen:{},inc:null,cd:0,tm:0,fast:0,solo:0,lastH:null};
function live(){return !!(G&&((UI.mpGuest&&typeof mpIsP==='function'&&mpIsP())||(!UI.mpGuest&&G.mp&&G.mp.role==='host'&&G.mp.id&&G.mp.gh>0)));}
const bkey=b=>G.bnum+':'+b.day+':'+b.w+':'+b.l;
function pool(){return [].concat((G.B&&G.B.last)||[],UI.bouts||[],UI.dhO||[]);}
function findB(k){return pool().find(b=>b&&b.w!=null&&bkey(b)===k)||null;}
function tw(){return {q:MPW.out?{id:MPW.out.id,k:MPW.out.k,t:MPW.out.t}:null,a:MPW.ans};}
{const W=MPT.write;MPT.write=async function(id,files){try{if(files&&(files['host.json']||files['guest.json'])){files=Object.assign({},files);const k=files['host.json']?'host.json':'guest.json';
  const o=JSON.parse(files[k]);o.tw=tw();files[k]=JSON.stringify(o);if(k==='host.json')MPW.lastH=files[k];}}catch(e){}return W.apply(this,[id,files]);};}
async function send(){try{if(UI.mpGuest){await mpGuestSend();return;}const m=G.mp;let o=null;try{o=JSON.parse(MPW.lastH||'');}catch(e){}
  if(!o||o.n!==m.n)o={n:m.n,ready:m.hReady?1:0,act:m.act||'',gh:m.gh};o.ts=Date.now();await MPT.write(m.id,{'host.json':JSON.stringify(o)});}catch(e){MP.err=String(e.message||e);}}
function peerTW(){const o=UI.mpGuest?MPG.host:MP.peer;return (o&&o.tw)||{};}
function peerN(){return esc(hn(UI.mpGuest?0:(G.mp?G.mp.gh:0)))+'部屋';}
function stopT(){clearInterval(MPW.tm);MPW.tm=0;clearInterval(MPW.fast);MPW.fast=0;}
function play(k){stopT();const b=findB(k);try{closeM();}catch(e){}if(!b){toast('取組が見つかりませんでした');return;}
 UI.dhO=UI.dhO||[];let ix=UI.dhO.findIndex(x=>x&&x.w===b.w&&x.l===b.l&&x.day===b.day);if(ix<0){UI.dhO.push(b);ix=UI.dhO.length-1;}
 MPW.solo=1;try{window.dhOpen('o',ix);}finally{MPW.solo=0;}}
function countdown(at,k,who){stopT();MPW.cd=at;const tick=()=>{const n=Math.ceil((at-Date.now())/1000);const e=document.getElementById('mpwc');if(e)e.textContent=Math.max(0,n);if(Date.now()>=at){MPW.cd=0;if(who==='out'){MPW.out=null;send();}play(k);}};
 openM('<h2>一緒に土俵で見る</h2><div class="mpwb"><b id="mpwc">'+Math.max(0,Math.ceil((at-Date.now())/1000))+'</b><span>秒で、ふたり同時に始まります</span></div><div class="row"><button class="btn" onclick="mpwQuit()">やめる</button></div>');
 MPW.tm=setInterval(tick,200);tick();}
window.mpwAsk=function(b){const k=bkey(b);MPW.out={id:Math.random().toString(36).slice(2,9),k:k,t:Date.now()};MPW.ans=MPW.ans;send();
 const t0=Date.now();openM('<h2>一緒に土俵で見る</h2><p class="kaku">'+peerN()+'に「一緒に見ますか?」と聞いています…(あと <b id="mpwc">30</b> 秒)<br><span class="mute">返事がないときは、こちらだけで始めます。</span></p><div class="row"><button class="btn main" onclick="mpwSolo()">ひとりで見る</button><button class="btn" onclick="mpwQuit()">やめる</button></div>');
 stopT();MPW.tm=setInterval(()=>{const n=30-Math.floor((Date.now()-t0)/1000);const e=document.getElementById('mpwc');if(e)e.textContent=Math.max(0,n);if(n<=0)mpwSolo();},250);
 MPW.fast=setInterval(()=>{try{mpTick();}catch(e){}},MP.iv<1500?MP.iv:1500);};
window.mpwSolo=function(){const o=MPW.out;MPW.out=null;send();if(o)play(o.k);else{stopT();closeM();}};
window.mpwQuit=function(){stopT();MPW.cd=0;if(MPW.out){MPW.out=null;send();}if(MPW.inc&&MPW.inc.ok){MPW.inc=null;}closeM();};
window.mpwYes=function(){const i=MPW.inc;if(!i)return;i.ok=1;const at=Date.now()+10000;MPW.ans={id:i.id,ok:1,at:at};send();countdown(at,i.k,'inc');MPW.inc=null;};
window.mpwNo=function(){const i=MPW.inc;if(!i)return;MPW.ans={id:i.id,ok:0};MPW.inc=null;send();stopT();closeM();};
function check(){if(!live())return;const T=peerTW();
 const q=T.q;if(q&&q.id&&!MPW.seen[q.id]&&Date.now()-(+q.t||0)<40000&&!MPW.out&&!MPW.cd){MPW.seen[q.id]=1;MPW.inc={id:q.id,k:q.k,at0:Date.now(),shown:0};}
 const I=MPW.inc;
 if(I&&!I.shown){const b=findB(I.k);if(b){I.shown=1;const W=G.R[b.w],L=G.R[b.l];
   openM('<h2>一緒に土俵で見ますか?</h2><p class="kaku">'+peerN()+'が、部屋対決 <b>'+esc(W?W.n:'')+'</b> 対 <b>'+esc(L?L.n:'')+'</b>('+dN(b.day)+')を土俵で一緒に見ようと言っています。(あと <b id="mpwc">30</b> 秒)</p><div class="row"><button class="btn main" onclick="mpwYes()">一緒に見る</button><button class="btn" onclick="mpwNo()">今はいい</button></div>');
   stopT();MPW.tm=setInterval(()=>{const n=30-Math.floor((Date.now()-I.at0)/1000);const e=document.getElementById('mpwc');if(e)e.textContent=Math.max(0,n);if(n<=0&&MPW.inc===I){MPW.inc=null;stopT();closeM();}},250);}
  else if(Date.now()-I.at0>30000)MPW.inc=null;}
 if(I&&I.shown&&MPW.inc===I&&(!q||q.id!==I.id)){MPW.inc=null;stopT();closeM();toast('相手はひとりで見はじめました');}
 const a=T.a;if(MPW.out&&a&&a.id===MPW.out.id&&!MPW.out.done){MPW.out.done=1;
  if(a.ok){const at=Math.min(Date.now()+12000,+a.at||Date.now());countdown(at,MPW.out.k,'out');}
  else{toast('相手は今は見られません。ひとりで見ます');mpwSolo();}}}
const mt0=mpTick;mpTick=async function(){const r=await mt0.apply(this,arguments);try{check();}catch(e){console.error(e);}return r;};
const dO=window.dhOpen;dhOpen=function(src,i){try{const L=src==='o'?UI.dhO:UI.dhT;const b=L&&L[i];if(!MPW.solo&&b&&!b.fus&&b.w!=null&&live()&&(b.tp||isVsP(b.w,b.l))){mpwAsk(b);return;}}catch(e){console.error(e);}return dO.apply(this,arguments);};window.dhOpen=dhOpen;
window.tpTest={rdAdv:rdAdv,decl:decl,wTo:wTo,predRec:predRec,tpTarget:tpTarget,withX:(x,fn)=>{TPX=x;try{return fn();}finally{TPX=null;}},MPW:MPW,check:check,bkey:bkey};
})();
</script><style>.tpP .tpk{display:flex;flex-direction:row;align-items:center;gap:28px;justify-content:center;margin:4px 0 8px}
.tpP .tph{text-align:center;min-width:8em;color:#d9cfb8;font-size:15px}.tpP .tph b{display:block;font-size:30px;color:#f2c94c;font-family:serif}.tpP .tph b.o{color:#9cc4ee}
.tpP .tvs{font-size:12px;color:#9c8f78;text-align:center}
.tpbar{display:flex;height:10px;border-radius:5px;overflow:hidden;margin:2px 0 6px}.tpbar i{display:block}.tpd{font-size:12.5px;color:#c9b28a;text-align:center}
.tpcs{margin-top:6px}.tpc{display:inline-block;border:1px solid #6b5a33;border-radius:12px;padding:2px 10px;margin:3px 4px 0 0;font-size:12.5px;color:#d9cfb8}
.tpc.r{border-color:#e8806a;color:#f0a090}.tpc.g{border-color:#d8b45a;color:#f2c94c}.tpc.b{border-color:#7fb0e0;color:#9cc4ee}.tpgo{cursor:pointer}
.tpq{margin-top:8px;font-size:13px;display:flex;flex-wrap:wrap;align-items:center;gap:6px}.tpy{display:inline-flex;gap:4px}.tpy .btn{min-width:4.5em}.tpq .mute{font-size:12px}
.tpq .btn.on,.tpband .btn.on{background:#b3261e!important;color:#fff!important;border-color:#b3261e!important}
.br.tpvs{border:2px solid #b3261e!important;box-shadow:0 0 0 1px rgba(179,38,30,.35)}.tpband{grid-column:1/-1;grid-row:auto;display:flex;flex-wrap:wrap;align-items:center;gap:4px;margin-top:6px;font-size:12px}.tpband .lb{display:inline-block;background:#b3261e;color:#fff;font-size:11.5px;padding:1px 7px;border-radius:3px}.tpband .btn{padding:2px 6px;font-size:11.5px;letter-spacing:0;min-width:0}.tpl{font-size:11.5px;color:#c9b28a}
.tphint{font-size:12px;color:#f0a090;border-left:3px solid #b3261e;padding:2px 8px;margin:4px 0}
.tpt{border:2px solid #b3261e;border-radius:8px;padding:6px 10px;background:linear-gradient(90deg,rgba(179,38,30,.25),rgba(31,61,110,.25));margin:6px 0;font-size:13.5px}
.tpt .lb{display:inline-block;background:#b3261e;color:#fff;font-size:12px;padding:1px 8px;border-radius:3px;margin-right:6px}
.tpcm{font-size:12.5px;margin-top:3px}.tprd{font-size:12.5px;margin-top:3px;color:#c9b28a}.tps{margin-top:4px;font-size:12.5px}.tps .btn{margin:3px 4px 0 0}.tph2{font-size:11.5px;margin-top:2px}
.tpe{border:2px solid #b3261e;border-radius:8px;padding:6px 10px;margin:6px 0;font-size:13px;line-height:1.7}
.mpwb{display:flex;align-items:center;gap:12px;justify-content:center;margin:10px 0}.mpwb b{font:bold 56px serif;color:#b3261e;min-width:1.4em;text-align:center}
@media(max-width:600px){.tpP .tpk{gap:10px}.tpP .tph{min-width:6em;font-size:13px}.tpP .tph b{font-size:24px}}</style>"""
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,js+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
