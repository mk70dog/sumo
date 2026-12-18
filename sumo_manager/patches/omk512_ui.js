<script>/* v509 おまかせ二人相撲・第 1 歩(見本 omk1〜omk4。ダルマさん 12-18「二人相撲のモードを追加 おまかせ2人相撲」→ 設計案 →「実施」)
 ・二人相撲の最初の画面に「おまかせ二人相撲」(親)。ふたりとも実在の部屋を 1 つずつ選び、その部屋の部屋付き親方が独立して新しい部屋を興す。
   部屋付き親方(64 歳未満)がいない部屋は、空いている名跡を使う架空の親方(峰崎・出来山)。連れて行くのは幕下以下から 3 人(若い順・段が上の人を少し前に)。
   実際の独立も内弟子 3 人ほど(2022 年 武隈部屋・押尾川部屋。マネーポストWEB)。
 ・勝負:目標レース・スカウトした力士だけ・期限なし。最初の目標は「関取を出す(新十両)」。届いたら勝ちを 1 つ付け、次の目標へ(勝った人が選ぶ。選ばなければ「新入幕」)。勝負は終わらない。
 ・部屋タブの上に「スカウト比べ」。スカウトした弟子は「おすすめ作戦」を最初からオン。稽古は親方におまかせ(前から)。
 ・週の出来事・進め方・お金などの自動は次の版(v510)。 */
(function(){
const E=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const NX=[['nm1','先に幕内へ','スカウトした弟子が新入幕'],['nj1','もう 1 人を十両へ','次の関取を先に'],['san','先に三役へ','小結・関脇'],['yu1','先に幕内優勝','いちばん難しい'],['ozk','先に大関へ',''],['yok','先に横綱へ','']];
const GN={nj1:'先に十両へ',nm1:'先に幕内へ',san:'先に三役へ',yu1:'先に幕内優勝',ozk:'先に大関へ',yok:'先に横綱へ'};
window.omkGN=GN;
function omkOn(){try{const sb=sbOf();return !!(sb&&sb.omk);}catch(e){return false;}}
window.omkOn=omkOn;
const SYN=['峰崎','出来山'];
function hsh(t){let h=0;for(const c of String(t))h=(h*31+c.charCodeAt(0))>>>0;return h;}
/* 独立する親方:その部屋の部屋付き親方(64 歳未満)で、まだ部屋を持っていない人のうちいちばん若い人。いなければ架空 */
function pickOya(P,used){const L=TOSHI.filter(t=>t[2]===P&&t[3]!==1&&realAge(t[6])<64&&!REALH.some(h=>h[0]===t[0])&&!(used||[]).includes(t[0])).sort((a,b)=>realAge(a[6])-realAge(b[6]));
 if(L.length){const t=L[0];return {en:t[0],sh:t[4],top:t[5],age:Math.floor(realAge(t[6])),syn:null};}
 const n=SYN.find(x=>!(used||[]).includes(x)&&!TOSHI.some(t=>t[0]===x));if(!n)return null;
 const sh=P.slice(0,1)+['翔','嶺','鳳','颯','煌','凰'][hsh(P)%6]+['山','海','龍','錦'][hsh(P+n)%4];
 return {en:n,sh:sh,top:'前頭',age:44,syn:{sh:sh,b:'1982-04-01',from:'(架空)'}};}
function synAdd(en,P,syn){if(!syn||TOSHI.some(t=>t[0]===en))return;TOSHI.push([en,'年寄',P,0,syn.sh,'前頭','1982-04-01','2018-01',syn.from||'']);
 if(G&&G.toshi&&!G.toshi.some(t=>t.n===en))G.toshi.push({n:en,post:'年寄',heya:P,shi:0,mo:syn.sh,best:'前頭',b:'1982-04-01',since:'2018-01',from:syn.from||''});}
/* 連れて行く 3 人(幕下以下・若い順、段が上なら少し前) */
function pick3(L){return L.filter(r=>r&&!r.ret&&r.d>=2).sort((a,b)=>(a.age-(4-Math.min(a.d,4))*1.2)-(b.age-(4-Math.min(b.d,4))*1.2)).slice(0,3);}
/* 親:部屋を選んだときの見込み(いったんその部屋で世界を作って調べる) */
function planHost(P){const G0=G,U0=Object.assign({},UI);let out=null;try{UI.mpNew=0;newGameReal(P);const L=pick3(Object.values(G.R).filter(r=>r.h===0));const o=pickOya(P,[]);
 out=o?Object.assign(o,{P:P,ws:L.map(r=>({n:r.n,rk:r.rkS||'',age:Math.floor(r.age)}))}):null;}catch(e){console.error(e);}finally{G=G0;Object.keys(UI).forEach(k=>{if(!(k in U0))delete UI[k];});Object.assign(UI,U0);}return out;}
/* 子:親の世界から */
function planGuest(P){const i0=G.heya.findIndex(h=>h.n===P&&!h.closed);if(i0<0)return null;const used=(G.toshi||[]).filter(t=>t.shi).map(t=>t.n).concat(G.heya.map(h=>h.n));
 const L=pick3(G.order.map(id=>G.R[id]).filter(r=>r&&r.h===i0));let fr=0;const ws=L.filter(r=>!r.fr||++fr<=1);
 const o=pickOya(P,used);if(o&&!o.syn){const tt=G.toshi&&G.toshi.find(t=>t.n===o.en);if(!tt||tt.shi||tt.left||tt.heya!==P)return null;}
 return o?Object.assign(o,{P:P,ws:ws.map(r=>({n:r.n,rk:r.rkS||'',age:Math.floor(r.age)}))}):null;}
function heyaOpts(sel,ex){return '<option value="">部屋を選んでください</option>'+REALH.filter(h=>!(ex||[]).includes(h[0])).map(h=>'<option value="'+E(h[0])+'"'+(sel===h[0]?' selected':'')+'>'+E(h[0])+'部屋</option>').join('');}
function planHTML(x){if(!x)return '<div class="mute">この部屋からは独立できません(連れて行ける幕下以下の力士がいない など)。ほかの部屋を選んでください。</div>';
 return '<div class="pick"><div><b>'+E(x.P)+'部屋</b> から独立 → <b>'+E(x.en)+'部屋</b><br><small>'+E(x.en)+'親方(元・'+E(x.sh)+'、最高位 '+E(x.top)+')'+(x.syn?'。この部屋の部屋付き親方がいないので、空いている名跡の架空の親方です':'')+'</small></div></div>'+
 '<h3><span class="no">2</span> 連れて行く弟子(幕下以下から '+x.ws.length+' 人・自動)</h3><div class="kids">'+x.ws.map(w=>'<div class="kid"><b>'+E(w.n)+'</b><small>'+E(w.rk)+'・'+w.age+' 歳</small></div>').join('')+'</div><div class="mute" style="margin-top:4px">若い順(段が上の人を少し前)に選びます。実際の独立も、連れて行くのは内弟子 3 人ほど。</div>';}
const AUTO='<h3><span class="no">4</span> 親方におまかせ</h3><div class="au"><span>稽古(親方・部屋付き親方)</span><span>本場所の作戦(おすすめ作戦)</span><span class="nx">週の予定・外出(次の版)</span><span class="nx">お金・後援会・スタッフ(次の版)</span><span class="nx">週の出来事(大事なものだけ聞く・次の版)</span><span class="nx">場所ごとに進める(次の版)</span><span class="me">新弟子のスカウト=あなた</span><span class="me">スカウトした弟子の取組=あなた</span></div>';
const GOAL1='<h3><span class="no">3</span> 最初の目標</h3><div class="goal"><b>自分でスカウトした弟子を、先に十両へ</b><div class="mute">年数の制限なし。届いたら勝ちを 1 つ付け、勝った人が次の目標を選んで続けます。</div></div>';
function tSel(){return '<span class="mute" style="margin-left:8px">親方の得意:</span><select id="omk_t" onchange="UI.omk&&(UI.omk.T=this.value)">'+['押','四','技'].map(t=>'<option'+(((UI.omk||{}).T||'四')===t?' selected':'')+'>'+t+'</option>').join('')+'</select>';}
/* --- 親の窓 --- */
function hostWin(){const o=UI.omk||{};const x=o.P?(o.plan||(o.plan=planHost(o.P))):null;
 openM('<div class="omk"><h2>おまかせ二人相撲を始める</h2><h3><span class="no">1</span> 独立する部屋を選ぶ</h3><div class="row"><select id="omk_h" onchange="omkSel(this.value)">'+heyaOpts(o.P)+'</select>'+tSel()+'</div>'+
  (o.P?planHTML(x):'<div class="mute">ふたりとも実在の部屋を 1 つずつ選びます(同じ部屋は選べません)。</div>')+GOAL1+AUTO+
  '<div class="btns" style="margin-top:12px"><button class="btn main"'+(x?'':' disabled')+' onclick="omkGo()">この形で始める</button><button class="btn" onclick="closeM()">やめる</button></div></div>');}
window.omkOpen=function(){if(!mpTok()&&!MPT.mock&&!(typeof fbOn==='function'&&fbOn())){alertM('鍵がありません','⚙ 設定の「二人相撲の同期」でルーム鍵を入れるか、GitHub の鍵を読み込んでください。');return;}UI.omk={P:'',T:'四'};hostWin();};
window.omkSel=function(P){UI.omk=Object.assign(UI.omk||{},{P:P,plan:null});hostWin();};
window.omkGo=function(){const o=UI.omk||{};const x=o.plan;if(!x)return;closeM();
 try{UI.mpSb={k:2,y:10,g:'nj1',c:'sc',lim:0,mk:0,v424:1,v425:1,go:'omk'};if(x.syn)synAdd(x.en,x.P,x.syn);
  UI.mpNew=1;UI.start=null;UI.title=false;UI._omk=1;newGameDok(x.en,x.ws.map(w=>w.n),o.T||'四');
  addNews('〔おまかせ二人相撲〕最初の目標は「自分でスカウトした弟子を、先に十両へ」。'+(x.syn?x.en+'親方(元・'+x.sh+')は架空の親方です。':''));
  save();UI.view='home';render();}catch(e){alertM('始められませんでした',String(e.message||e));}finally{UI._omk=0;}};
/* newGameDok のあと:おまかせのしるし */
const ND=newGameDok;newGameDok=function(){const x=ND.apply(this,arguments);try{if(UI._omk&&G&&G.mp&&G.mp.sb){const sb=G.mp.sb;sb.omk=1;sb.dok=1;sb.k=2;sb.g='nj1';sb.c='sc';sb.lim=0;sb.omW={a:0,g:0};sb.omH=[];if(G.dok&&G.dok.from)G.heya[0].omFrom=G.dok.from;}}catch(e){console.error(e);}return x;};
/* --- 子:部屋を選んで申し込む --- */
window.omkGSel=function(P){UI.omkG=Object.assign(UI.omkG||{},{P:P,plan:P?planGuest(P):null});render();};
window.omkGGo=function(){const o=UI.omkG||{};const x=o.plan;if(!x)return;MPG.dk={en:x.en,ws:x.ws.map(w=>w.n),stay:[],oyT:(document.getElementById('omk_t')||{}).value||o.T||'四',par:x.P,syn:x.syn||null};MPG.gh=-1;UI.mpDk=0;mpSaveGuest();
 mpGuestSend().catch(e=>{MP.err=String(e.message||e);});render();};
const GH=mpGuestHTML;mpGuestHTML=function(){try{if(omkOn()&&MPG.gh<0&&!MPG.dk){const o=UI.omkG||{};const ex=[(G.dok||{}).from].concat(G.heya.filter((h,i)=>isPH(i)).map(h=>h.n));
   return mpBar()+'<div class="pn omk"><h2>おまかせ二人相撲に参加<span class="sub">'+E(mpHeyaN(0))+'(親)</span></h2>'+
    '<h3><span class="no">1</span> 独立する部屋を選ぶ</h3><div class="row"><select onchange="omkGSel(this.value)">'+heyaOpts(o.P,ex)+'</select>'+tSel()+'</div>'+
    (o.P?planHTML(o.plan):'<div class="mute">親が選んだ部屋('+E(ex[0]||'')+')は選べません。</div>')+GOAL1+AUTO+
    '<div class="btns" style="margin-top:12px"><button class="btn main"'+(o.plan?'':' disabled')+' onclick="omkGGo()">この部屋から独立して参加する</button></div></div>';}}catch(e){console.error(e);}
 return GH.apply(this,arguments);};
/* 親:子の独立を受け付けるとき、架空の親方なら名跡の記録を足す */
const DA=mpDokAdd;mpDokAdd=function(dk){try{if(dk&&dk.syn)synAdd(dk.en,dk.par,dk.syn);}catch(e){}return DA.apply(this,arguments);};
/* --- 目標に届いたら:勝ちを付けて次の目標へ(勝負は終わらない) --- */
const SD=sbDone;sbDone=function(w,why){const sb=sbOf();if(!sb||!sb.omk)return SD.apply(this,arguments);
 sb.omW=sb.omW||{a:0,g:0};if(w==='a'||w==='g')sb.omW[w]++;else{sb.omW.a++;sb.omW.g++;}
 const g0=sb.g;sb.omH=(sb.omH||[]).concat([{g:g0,w:w,b:G.bnum}]);
 sb.g='nm1';sb.cn={a:{},g:{}};sb.mx={a:0,g:0};try{if(typeof sbSnap==='function'){sb.lv0=sbSnap();}}catch(e){}
 sb.omP={w:w,b:G.bnum,g0:g0};
 const a=sbNm(0)+'部屋',g=sbNm(G.mp.gh)+'部屋';const t=w==='t'?'同時に届いたので、ふたりとも勝ち。':(w==='a'?a:g)+'の勝ち。';
 forP(()=>{addNews('〔おまかせ二人相撲〕目標「'+(GN[g0]||SB_GOAL[g0]||g0)+'」— '+why+t+'勝ち '+sbNm(0)+' '+sb.omW.a+'・'+sbNm(G.mp.gh)+' '+sb.omW.g+'。次の目標は「先に幕内へ」('+(w==='t'?'親':'勝った人')+'が次の場所が終わるまでに変えられます)。');});};
/* 次の目標を選ぶ(勝った人)。親はその場で、子は自分の部屋の印(omNx)を親が場所の終わりに読む */
window.omkNext=function(k){const sb=sbOf();if(!sb||!sb.omP||!GN[k])return;const me=ME();
 if(G.mp.role==='host'&&!UI.mpGuest){sb.g=k;sb.omP.ch=1;addNews('〔おまかせ二人相撲〕次の目標を「'+GN[k]+'」にしました。');}
 else{G.heya[me].omNx=k;toast('次の目標を「'+GN[k]+'」で送りました');}
 closeM();save();render();};
function canPick(){const sb=sbOf();if(!sb||!sb.omP||sb.omP.ch)return false;const w=sb.omP.w;const me=ME();const meK=me===0?'a':'g';return w==='t'?me===0:w===meK;}
window.omkPickWin=function(){const sb=sbOf();if(!canPick())return;const P=sb.omP;
 openM('<div class="omk gw"><h2>目標達成</h2><div class="won">目標「'+E(GN[P.g0]||P.g0)+'」は '+(P.w==='t'?'ふたりとも':E(sbNm(P.w==='a'?0:G.mp.gh))+'部屋')+'の勝ち<br><small class="mute">勝ち '+E(sbNm(0))+' '+sb.omW.a+' − '+E(sbNm(G.mp.gh))+' '+sb.omW.g+'</small></div>'+
  '<h3>次の目標を選んでください</h3><div class="gl">'+NX.map(x=>'<button class="'+(sb.g===x[0]?'on':'')+'" onclick="omkNext(\''+x[0]+'\')"><b>'+x[1]+'</b><small>'+x[2]+'</small></button>').join('')+'</div>'+
  '<div class="mute" style="margin-top:8px">次の場所が終わるまでに選ばないときは「先に幕内へ」のままです。</div><div class="btns" style="margin-top:8px"><button class="btn" onclick="closeM()">あとで</button></div></div>');};
{const SA=sbAfter;sbAfter=function(){try{const sb=sbOf();if(sb&&sb.omk&&sb.omP&&!sb.omP.ch&&G.mp&&G.mp.gh>0){const gh=G.mp.gh;const nx=G.heya[gh]&&G.heya[gh].omNx;
   if(nx&&GN[nx]&&sb.omP.w==='g'){sb.g=nx;sb.omP.ch=1;delete G.heya[gh].omNx;forP(()=>addNews('〔おまかせ二人相撲〕次の目標は「'+GN[nx]+'」('+sbNm(gh)+'部屋が選びました)。'));}
   else if(G.bnum>sb.omP.b){sb.omP.ch=1;}}}catch(e){}return SA.apply(this,arguments);};}
/* --- スカウト比べ(部屋タブの上) --- */
function side(h){const sb=sbOf();const L=Object.values(G.R).filter(r=>r&&r.h===h&&!r.ret&&sbIk(sb,r.id));let top=null;L.forEach(r=>{if(!top||rankLv(r)>rankLv(top)||(rankLv(r)===rankLv(top)&&(r.rk||0)<(top.rk||0)))top=r;});
 let pr={v:0,t:''};try{pr=sbProg(h);}catch(e){}return {n:L.length,top:top,pr:pr};}
function fromOf(h){const H=G.heya[h]||{};if(H.omFrom)return H.omFrom;if(H.from!=null&&G.heya[H.from])return G.heya[H.from].n;return '';}
window.omkBand=function(){if(!omkOn()||!G.mp||!(G.mp.gh>0))return '';const sb=sbOf();const gh=G.mp.gh,me=ME();const W=sb.omW||{a:0,g:0};
 const st0=!!sb.st0;const card=(h,k)=>{const x=side(h);if(!st0){x.n=0;x.top=null;}const isMe=h===me;return '<div class="pl'+(isMe?' me':'')+'"><div class="t"><b>'+E(sbNm(h))+'部屋'+(isMe?'(あなた)':'')+'</b><span class="w">勝ち '+W[k]+'</span></div>'+
   '<div class="sub2">'+(fromOf(h)?E(fromOf(h))+'部屋から独立':'')+'</div>'+
   '<div class="row"><span>入門させた</span><span class="bar'+(isMe?' b':'')+'"><i style="width:'+Math.min(100,x.n*10)+'%"></i></span><span>'+x.n+' 人</span></div>'+
   '<div class="row"><span>いちばん上</span><span class="nm">'+(x.top?E(x.top.n):'—')+'</span><span>'+(x.top?E(x.top.rkS||''):'')+'</span></div>'+
   '<div class="row"><span>目標まで</span><span class="bar'+(isMe?' b':'')+'"><i style="width:'+(x.pr.v||0)+'%"></i></span><span>'+E(x.pr.t||'')+'</span></div></div>';};
 const hist=(sb.omH||[]).slice(-3).map((x,i)=>'「'+E(GN[x.g]||x.g)+'」='+(x.w==='t'?'ふたりとも':E(sbNm(x.w==='a'?0:gh))+'部屋')+'('+E(bname(x.b))+')').join('・');
 return '<div class="skb"><div class="hd"><b>スカウト比べ</b><span class="g">目標 '+((sb.omH||[]).length+1)+':スカウトした弟子を'+E((GN[sb.g]||SB_GOAL[sb.g]||'').replace(/^先に/,'先に'))+'</span>'+(canPick()?'<button class="btn sm main" onclick="omkPickWin()">次の目標を選ぶ</button>':'')+'</div>'+
  '<div class="two">'+card(0,'a')+card(gh,'g')+'</div><div class="ft">'+(hist?'これまで:'+hist+'。':'まだ目標に届いた人はいません。')+' スカウトした弟子だけを数えます(連れてきた力士・始めからいる力士は数えません)。</div></div>';};
/* 部屋タブ:いちばん上に差し込む */
const R1=render;render=function(){const x=R1.apply(this,arguments);try{if(G&&!UI.title&&UI.view==='home'&&omkOn()){const app=document.getElementById('app');const t=app&&(app.querySelector(':scope > .hbs')||app.querySelector(':scope > .hm6g'));
   if(t&&!app.querySelector(':scope > .skb')){const d=document.createElement('div');d.innerHTML=omkBand();if(d.firstChild)t.parentNode.insertBefore(d.firstChild,t);}}
  /* スカウトした弟子は「おすすめ作戦」を最初からオン */
  if(G&&omkOn()&&typeof own==='function'){const sb=sbOf();own().forEach(r=>{if(r.recT==null&&sbIk(sb,r.id))r.recT=1;});}}catch(e){console.error(e);}return x;};
/* 二人相撲の最初の画面にボタン */
const R2=render;render=function(){const x=R2.apply(this,arguments);try{if((UI.title||!G)&&UI.mode==='two'&&!UI.mp2s){const l=document.querySelector('.c3side .c3l');if(l&&!l.querySelector('.omkb')){const bt=[...l.querySelectorAll(':scope > button')].find(b=>(b.textContent||'').indexOf('親になる')===0);
   if(bt){const n=document.createElement('button');n.className='omkb';n.setAttribute('onclick','omkOpen()');n.innerHTML='<b>おまかせ二人相撲</b><small>スカウトと本場所だけ。ほかは親方におまかせ</small>';bt.after(n);}}}}catch(e){console.error(e);}return x;};
const st=document.createElement('style');st.id='omk512';st.textContent=
'.omk{font-family:var(--kaku,sans-serif)}.omk h3{font-size:15px;color:#f6d77a;margin:12px 0 6px}.omk .no{width:22px;height:22px;border-radius:50%;background:#c9a24a;color:#1b1206;display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;margin-right:4px}'+
'.omk .row{display:flex;align-items:center;flex-wrap:wrap;gap:6px}.omk select{font-size:15px;padding:4px 8px}.omk .pick{display:flex;gap:10px;align-items:center;border:1px solid #c9a24a;border-radius:8px;padding:8px 12px;background:#1b1408;margin-top:8px}.omk .pick b{font-size:16px;color:#f6d77a}.omk .pick small{color:#a99d84}'+
'.omk .kids{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.omk .kid{border:1px solid #5a4c36;border-radius:8px;padding:6px 8px;background:#211a10;font-size:13px}.omk .kid b{display:block;font-size:15px;color:#f3e7c9;font-family:var(--shiko,inherit)}.omk .kid small{color:#a99d84}'+
'.omk .goal{border:1px solid #e0b44a;border-radius:8px;padding:8px 12px;background:linear-gradient(90deg,#3a2c0c,#1b1408)}.omk .goal b{color:#f6d77a;font-size:15px}'+
'.omk .au span{border:0!important;background:none!important;padding:0!important;box-shadow:none!important;min-height:0!important}'+'.omk .au{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;font-size:13px}.omk .au span:before{content:"✓ ";color:#5cb85c}.omk .au span.nx{opacity:.55}.omk .au span.nx:before{content:"… ";color:#a99d84}.omk .au span.me:before{content:"★ ";color:#e0b44a}.omk .mute{color:#a99d84;font-size:12px}'+
'@media(max-width:600px){.omk .kids,.omk .au{grid-template-columns:1fr}}'+
'.skb{margin:0 0 12px;border:1px solid #c9a24a;border-radius:10px;background:#16120b;padding:10px 14px;color:#eadfc6}.skb .hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.skb .hd b{font-size:17px;color:#f6d77a}.skb .hd .g{border:1px solid #e0b44a;border-radius:12px;padding:1px 10px;font-size:13px;color:#f6d77a}'+
'.skb .two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px}@media(max-width:600px){.skb .two{grid-template-columns:1fr}}.skb .pl{border:1px solid #5a4c36;border-radius:8px;padding:8px 10px;background:#211a10}.skb .pl.me{border-color:#5d8ed0}'+
'.skb .pl .t{display:flex;justify-content:space-between;font-size:14px;gap:6px}.skb .pl .w{color:#f6d77a;font-weight:700;white-space:nowrap}.skb .sub2{font-size:11.5px;color:#a99d84}'+
'.skb .row{display:grid;grid-template-columns:5.5em 1fr auto;gap:6px;align-items:center;font-size:12.5px;margin-top:5px}.skb .bar{height:8px;border-radius:4px;background:#ffffff1a;position:relative;overflow:hidden}.skb .bar i{position:absolute;left:0;top:0;bottom:0;background:#c9a24a}.skb .bar.b i{background:#5d8ed0}'+
'.skb .nm{font-family:var(--shiko,serif);font-weight:700}.skb .ft{margin-top:6px;font-size:12px;color:#a99d84}'+
'.gw .gl{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}.gw .gl button{text-align:left;border:1px solid #5a4c36;border-radius:8px;background:#211a10;color:#eadfc6;padding:8px 10px;font-family:inherit;cursor:pointer}.gw .gl button b{display:block;color:#f3e7c9;font-size:15px}.gw .gl button small{color:#a99d84;font-size:12px}.gw .gl button.on{border-color:#e0b44a;background:#3a2c0c}.gw .won{font-size:17px;color:#f6d77a;text-align:center;margin:6px 0}';
document.head.appendChild(st);
})();
</script>
