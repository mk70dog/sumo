# v457 二人相撲:同期の競争と千秋楽の打ち上げ(見本 s3・s6。ダルマさん「他に2人相撲を面白くする案はある?」→「3 4 6」→ 見本 →「実施」)
# 4(新弟子の取り合い)は v398 で入っていた(取り合いの札・相手の動き・両方が勧誘したら週の終わりに本人が選ぶ)ので、今回は作らない。
# 3 同期の競争:同じ場所(r.join が同じ)に入門した、ふたりの部屋の力士を組にする(G.dkp。1 人に 1 組。番付の近い順)。
#   新十両・新入幕・新三役に先に着いたほうに気力 +5、遅れたほうも奮起して +2(推定)。ニュース。組になったときにもう着いていた段は数えない。
#   力士タブのいちばん上に「同期の競争」の欄。部屋対決の札・結果の箱に「同期」と出す。
# 6 千秋楽の打ち上げ:勝ち越しの多い部屋が相手を招く(プレイヤーごとのデータ uch。子の返事は差分で親に届く)。
#   行く:招かれた側の弟子の気力 +3・人望 +2・お祝い 20 万円/招いた側:人望 +2・後援会 +1%(推定)。次の場所へ進むときに親の iPad で当てる。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=456;", "const APPV=457;")
rep("const SAVE='sumoManager456',SAVE455", "const SAVE='sumoManager457',SAVE456='sumoManager456',SAVE455")
rep('[SAVE455,SAVE454,SAVE453', '[SAVE456,SAVE455,SAVE454,SAVE453')
rep("<title>It's a Sumo World v456", "<title>It's a Sumo World v457")
rep("""<div class="tpband" onclick="event.stopPropagation()"><span class="lb">部屋対決</span>""", """<div class="tpband" onclick="event.stopPropagation()"><span class="lb">部屋対決'+(typeof dkIs==='function'&&dkIs(m,o)?'・同期':'')+'</span>""")
rep("""'<div class="tpt"><span class="lb">部屋対決</span>'+dN(b.day)""", """'<div class="tpt"><span class="lb">部屋対決'+(typeof dkIs==='function'&&dkIs(b.w,b.l)?'・同期':'')+'</span>'+dN(b.day)""",2)
js=r"""<script>/* v457 二人相撲:同期の競争・千秋楽の打ち上げ(見本 s3・s6) */
(function(){
if(PKEYS.indexOf('uch')<0)PKEYS.push('uch');
const H2=()=>(G&&G.P&&G.P.length>=2)?[G.P[0].h,G.P[1].h]:null;
const hn=h=>G.heya[h]?G.heya[h].n:'?';
const LVN=['','新十両','新入幕','新三役'];
const lvOf=(d,t)=>t?3:d===0?2:d===1?1:0;
function lvl(r){let m=lvOf(r.d,r.t);(r.hist||[]).forEach(x=>{m=Math.max(m,lvOf(x.d,x.t));});return m;}
const live=r=>r&&!r.ret;
/* ---- 3. 同期の組を作る(親の iPad で進めるときだけ) ---- */
function dkForm(){const H=H2();if(!H)return;G.dkp=G.dkp||[];const used=new Set();G.dkp.forEach(x=>{used.add(x.a);used.add(x.b);});
 const L=h=>Object.values(G.R).filter(r=>r.h===h&&live(r)&&r.join!=null&&!used.has(r.id));const A=L(H[0]),B=L(H[1]);
 const js=new Set(A.map(r=>r.join));js.forEach(j=>{const a=A.filter(r=>r.join===j).sort((x,y)=>(x.pos||9999)-(y.pos||9999)),b=B.filter(r=>r.join===j).sort((x,y)=>(x.pos||9999)-(y.pos||9999));
  for(let i=0;i<Math.min(a.length,b.length);i++){const ra=a[i],rb=b[i];const la=lvl(ra),lb=lvl(rb);const m={};for(let k=1;k<=3;k++)if(la>=k||lb>=k)m[k]='-';G.dkp.push({a:ra.id,b:rb.id,j:j,m:m});}});}
function dkCheck(){const H=H2();if(!H||!G.dkp)return;
 G.dkp.forEach(x=>{const A=G.R[x.a],B=G.R[x.b];if(!live(A)||!live(B))return;const la=lvl(A),lb=lvl(B);
  for(let k=1;k<=3;k++){if(x.m[k])continue;if(la<k&&lb<k)break;
   if(la>=k&&lb>=k){x.m[k]='=';const t='〔同期〕'+A.n+'('+hn(A.h)+')と'+B.n+'('+hn(B.h)+')が、そろって'+LVN[k]+'。';H.forEach(h=>inP(h,()=>addNews(t)));continue;}
   const W=la>=k?A:B,Lr=W===A?B:A;x.m[k]=W===A?'a':'b';W.mor=cl(W.mor+5,0,100);Lr.mor=cl(Lr.mor+2,0,100);
   const t='〔同期〕'+W.n+'('+hn(W.h)+')が、同期の'+Lr.n+'('+hn(Lr.h)+')より先に'+LVN[k]+'。'+Lr.n+'も「負けていられない」と奮起しています。';H.forEach(h=>inP(h,()=>addNews(t)));}});}
window.dkIs=function(a,b){return !!(G&&G.dkp&&G.dkp.some(x=>(x.a===a&&x.b===b)||(x.a===b&&x.b===a)));};
/* ---- 6. 打ち上げ ---- */
const eb1=endBasho;endBasho=function(){const H=H2();const on=!!(H&&G.phase==='basho'&&G.B);const r=eb1.apply(this,arguments);
 try{if(on&&G.last){const k=H.map(h=>(G.last.own||[]).filter(x=>x.h===h&&x.kk).length);if(k[0]!==k[1]){const hi=k[0]>k[1]?0:1,ho=H[hi],gu=H[1-hi];
   inP(gu,()=>{G.uch={b:G.bnum,from:ho,k:[k[hi],k[1-hi]]};});inP(ho,()=>{G.uch={b:G.bnum,to:gu,k:[k[hi],k[1-hi]]};addNews('千秋楽の打ち上げに、'+hn(gu)+'部屋の親方を招きました(勝ち越し '+k[hi]+' 人・'+hn(gu)+'は '+k[1-hi]+' 人)。');});}}}catch(e){console.error(e);}
 return r;};
function uchApply(){const H=H2();if(!H)return;H.forEach(h=>{const u=pv(h,'uch');if(!u||u.b!==G.bnum||u.from==null||u.done)return;u.done=1;const ho=u.from,gu=h;
 if(u.ans===1){inP(gu,()=>{Object.values(G.R).forEach(r=>{if(r.h===gu&&live(r))r.mor=cl(r.mor+3,0,100);});G.jin=cl((G.jin==null?50:G.jin)+2,0,100);G.money-=20;addNews('〔打ち上げ〕'+hn(ho)+'部屋の千秋楽の打ち上げに行きました。弟子たちも楽しそうでした(気力 +3・人望 +2・お祝い 20 万円)。');});
  inP(ho,()=>{G.jin=cl((G.jin==null?50:G.jin)+2,0,100);G.sup=Math.round((G.sup||0)*1.01);addNews('〔打ち上げ〕'+hn(gu)+'部屋の親方が打ち上げに来てくれました。後援会の人たちも大喜び(人望 +2・後援会 +1%)。');});}
 else inP(ho,()=>addNews('〔打ち上げ〕'+hn(gu)+'部屋の親方は、今回の打ち上げには来られないそうです。「次はぜひ呼んでください」。'));});}
window.uchAns=function(v){if(!G.uch||G.uch.from==null)return;G.uch.ans=v?1:0;save();try{closeM();}catch(e){}toast(v?'打ち上げに行くと返事をしました(次の場所へ進むときに行きます)':'今回は行かないと返事をしました');render();};
function uchOpen(){const u=G.uch;if(!u)return;openM((SCENE&&SCENE.uchiage?'<img src="'+SCENE.uchiage+'" style="width:100%;max-height:200px;object-fit:cover;border-radius:6px">':'')+
 '<h2>千秋楽の打ち上げに招かれました</h2><p class="kaku">'+esc(hn(u.from))+'部屋から、千秋楽の打ち上げの招待状が届きました。今場所は'+esc(hn(u.from))+'部屋が勝ち越し '+u.k[0]+' 人('+esc(hn(ME()))+'部屋は '+u.k[1]+' 人)。</p>'+
 '<div class="uchb"><b>行く</b>:弟子の気力 +3、部屋の人望 +2(相手の部屋も)。お祝いに 20 万円。<br><b>行かない</b>:何も起きません(「次は呼んでください」と返事)。</div>'+
 '<div class="row" style="margin-top:8px"><button class="btn main" onclick="uchAns(1)">行く</button><button class="btn" onclick="uchAns(0)">今回は行かない</button></div><p class="mute" style="font-size:12px">招いた側は、後援会の人が喜んで後援会 +1%。数字は推定です。</p>');}
window.uchOpen=uchOpen;
const nc0=nextCycle;nextCycle=function(){if(typeof anyEv==='function'&&anyEv())return nc0.apply(this,arguments);try{uchApply();}catch(e){console.error(e);}
 const ok=nc0.apply(this,arguments);if(ok){try{dkForm();dkCheck();}catch(e){console.error(e);}}return ok;};
/* ---- 画面 ---- */
function jName(n){const y=Math.floor((n-1)/6),b=((n-1)%6+6)%6;return (G.y0?(G.y0+y)+'年 ':(y+1)+'年目 ')+BASHO[b]+'場所';}
function rkS(r){return r.rkS||r.rk||'';}
function dkPanel(){const H=H2();if(!H)return '';const me=ME();try{dkForm0();}catch(e){}
 const L=(G.dkp||[]).filter(x=>live(G.R[x.a])&&live(G.R[x.b]));
 const rows=L.map(x=>{let M=G.R[x.a],O=G.R[x.b],mk=x.m,sw=0;if(M.h!==me){[M,O]=[O,M];sw=1;}
  const hh=(M.h2h&&M.h2h[O.id])||[0,0];const lm=lvl(M),lo=lvl(O);let st;
  let last=0;for(let k=3;k>=1;k--)if(mk[k]&&mk[k]!=='-'){last=k;break;}
  if(last){const w=mk[last];if(w==='=')st='<span class="sqw">そろって'+LVN[last]+'</span>';else{const mine=(w==='a')!==!!sw;st=mine?'<span class="sqw">▲ '+esc(M.n)+'が先に'+LVN[last]+'</span>':'<span class="sql">▼ '+esc(O.n)+'が先に'+LVN[last]+'</span>';}}
  else{const up=(M.pos||9999)<(O.pos||9999);st=up?'<span class="sqw">▲ いまは'+esc(M.n)+'が上</span>':'<span class="sql">▼ いまは'+esc(O.n)+'が上</span>';}
  let nx=0;for(let k=1;k<=3;k++)if(!mk[k]){nx=k;break;}
  return '<div class="sqk"><div class="sqf"><div class="sq1"><span class="lb2">同期</span><b>'+esc(M.n)+'</b><div class="sqr">'+esc(rkS(M))+'</div></div><div class="sq2">'+esc(jName(x.j))+' 入門<br>対戦 '+hh[0]+'勝'+hh[1]+'敗</div><div class="sq3"><b>'+esc(O.n)+'</b>('+esc(hn(O.h))+')<div class="sqr">'+esc(rkS(O))+'</div></div></div>'+
   '<div class="sqr sqc">'+st+(nx?' ・ 次の目標:'+LVN[nx]+'(先に着いたほうに 気力 +5、遅れたほうも奮起して +2)':' ・ ふたりとも三役まで来ました')+'</div></div>';}).join('');
 return '<div class="pn dkP"><h2>同期の競争<span class="sub">二人相撲・同じ場所に入門した、ふたりの部屋の力士</span></h2>'+(rows||'<p class="kaku mute">同じ場所に入門した組は、まだありません。新弟子が相手の部屋と同じ場所に入門すると組になります。</p>')+'</div>';}
/* 画面を見るだけのときは組を作らない(作るのは親の iPad で進めるとき)。前の版の保存データで組がまだないときだけ、親の iPad で 1 回作る */
function dkForm0(){if(G.dkp||UI.mpGuest)return;dkForm();}
function uchPanel(){const u=G.uch;if(!u||u.b!==G.bnum||G.phase!=='post')return '';
 if(u.from!=null){const a=u.ans;return '<div class="pn uchP"><h2>千秋楽の打ち上げ<span class="sub">二人相撲</span></h2><p class="kaku">'+esc(hn(u.from))+'部屋から招待状が届いています。'+(a==null?'':a?'<b>行く</b>と返事をしました(次の場所へ進むときに行きます)。':'今回は行かないと返事をしました。')+'</p><div class="row"><button class="btn'+(a===1?' on':'')+'" onclick="uchAns(1)">行く</button><button class="btn'+(a===0?' on':'')+'" onclick="uchAns(0)">今回は行かない</button><button class="btn" onclick="uchOpen()">招待状を見る</button></div></div>';}
 if(u.to!=null){const g=pv(u.to,'uch');const a=g&&g.b===G.bnum?g.ans:null;return '<div class="pn uchP"><h2>千秋楽の打ち上げ<span class="sub">二人相撲</span></h2><p class="kaku">'+esc(hn(u.to))+'部屋の親方を招きました。返事:'+(a==null?'まだ':a?'<b>来てくれる</b>':'今回は来られない')+'</p></div>';}
 return '';}
function deco(){const H=H2();if(!H)return;const app=document.getElementById('app');if(!app)return;
 if(UI.view==='rikishi'&&!app.querySelector('.dkP')){const P=[...app.querySelectorAll(':scope > .pn')].find(p=>{const h=p.querySelector('h2');return h&&/^弟子たち/.test(h.textContent);});const h=dkPanel();if(h){if(P)P.insertAdjacentHTML('beforebegin',h);else app.insertAdjacentHTML('beforeend',h);}}
 if(UI.view==='home'&&!app.querySelector('.uchP')){const h=uchPanel();if(h){const P=app.querySelector('#nav');if(P)P.insertAdjacentHTML('afterend',h);else app.insertAdjacentHTML('beforeend',h);}}
 const u=G.uch;if(u&&u.from!=null&&u.b===G.bnum&&G.phase==='post'&&u.ans==null&&UI.uchSeen!==G.bnum&&UI.view==='home'){const m=document.getElementById('mdl');if(m&&!m.classList.contains('on')){UI.uchSeen=G.bnum;setTimeout(()=>{const m2=document.getElementById('mdl');if(m2&&!m2.classList.contains('on'))uchOpen();else UI.uchSeen=0;},400);}}}
const rn=render;render=function(){const x=rn.apply(this,arguments);try{deco();}catch(e){console.error(e);try{sysLog('エラー','同期・打ち上げの欄:'+(e&&e.stack||e));}catch(z){}}return x;};
window.dkTest={lvl:lvl,dkForm:dkForm,dkCheck:dkCheck,uchApply:uchApply};
})();
</script><style>.sqk{border:2px solid #3f6fb8;border-radius:8px;padding:8px 10px;margin:6px 0;background:linear-gradient(90deg,rgba(31,58,107,.45),rgba(18,32,58,.35))}
.sqf{display:flex;align-items:center;gap:12px}.sq1{flex:1;text-align:right}.sq3{flex:1}.sq1 b,.sq3 b{font-size:17px}.sq2{width:9.5em;text-align:center;font-size:12px;color:#9c8f78}
.sqr{font-size:12px;color:#c9b28a}.sqc{text-align:center;margin-top:4px}.sqw{color:#f2c94c}.sql{color:#9cc4ee}
.lb2{display:inline-block;background:#1f3a6b;color:#f6d77a;border:1px solid #3f6fb8;font-size:11.5px;padding:1px 7px;border-radius:3px;margin-right:6px}
.uchb{border:2px solid #3f6fb8;border-radius:8px;padding:6px 10px;font-size:13px;line-height:1.7}.uchP .btn.on{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#3f6fb8!important}
@media(max-width:600px){.sqf{gap:6px}.sq2{width:6.5em;font-size:11px}.sq1 b,.sq3 b{font-size:15px}}</style>"""
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,js+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
