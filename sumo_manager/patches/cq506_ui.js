/* v503 ①「こんな親方に来てほしい」を見本 coq1 の形に(流れ 4 段・6 つの札・選んでから声をかける・探している間の帯)
   ② アマチュア大会を見本 ama2 の形に(大会ごとの札・候補にいる人の行を金色・付出の資格・押すと札へ) */
(function(){
const cqFit=()=>{const L=own();const tp=r=>r.tk&&r.tk.p;const n=f=>L.filter(f).length;
 return {osh:n(r=>tp(r)==='O'||tp(r)==='X'),yot:n(r=>tp(r)==='R'||tp(r)==='L'||tp(r)==='X'),waz:n(r=>tp(r)==='W'),tai:n(r=>r.d>=3),hito:n(r=>(r.tr==null?50:r.tr)<45),waka:n(r=>r.d>=2)};};
const CQD={osh:['押','押し指導 14〜17','押し相撲を目指す弟子'],yot:['四','四つ指導 14〜17','四つ相撲を目指す弟子'],waz:['技','技指導 14〜17','業師を目指す弟子'],
 tai:['体','体作り 14〜17','三段目より下の若い弟子'],hito:['心','人柄 14〜18・心の指導 12〜16','親方への信頼が低い弟子'],waka:['若','人柄・教え方 12〜16・体作り 11〜15','幕下より下の弟子']};
window.cqPick=function(k){UI.coqSel=k;render();};
window.cqGo=function(){const k=UI.coqSel;if(!k||!COREQ[k])return;coReqUI(k);};
window.cqSee=function(){const h=[...document.querySelectorAll('.pn>h2,summary b')].find(e=>/^雇える人/.test(e.textContent.trim()));if(h){const d=h.closest('details');if(d)d.open=true;h.scrollIntoView({behavior:'smooth',block:'start'});}};
coReqHTML=function(){const q=G.coReq;const fit=cqFit();const ks=Object.keys(COREQ);
 const best=ks.filter(k=>k!=='waka'&&fit[k]>0).sort((a,b)=>fit[b]-fit[a])[0]||null;
 if(!UI.coqSel||!COREQ[UI.coqSel])UI.coqSel=q?q.k:(best||'osh');const sel=UI.coqSel;
 let st='';if(q&&COREQ[q.k]){const done=Math.min(3,Math.max(0,G.bnum-q.b));const left=Math.max(0,2-(G.bnum-q.b));/* 候補が来るのは声をかけた次の場所と、その次の場所の 2 回(coReqMake) */
  const nc=G.market.filter(s=>s.role==='co'&&s.req===q.k).length;
  st='<div class="cqst"><b>いま探している:'+COREQ[q.k][0]+'</b>'+(done===0?'<span>次の場所が終わると、「雇える人」に候補が 1〜2 人来ます(2 回)</span>':'<span>「雇える人」に条件に合う候補 <b>'+nc+' 人</b> ・ '+(left?'次の場所が終わるともう 1 回来ます':'今回が最後の候補です')+'</span>'+(nc?'<button class="btn sm" onclick="cqSee()">見る ▶</button>':''))+'</div>';}
 const cards=ks.map(k=>{const d=CQD[k]||['?','',''];return '<div class="cqc'+(k===sel?' on':'')+'" role="button" onclick="cqPick(\''+k+'\')">'+(k===best?'<span class="cqtag">おすすめ</span>':'')+
  '<h4><span class="cqmk">'+d[0]+'</span>'+COREQ[k][0]+'</h4><p class="k">来る親方の強み</p><p><b>'+d[1]+'</b></p><p class="k">合う弟子(いまの部屋)</p><p>'+d[2]+' <b>'+fit[k]+' 人</b></p></div>';}).join('');
 const again=q&&COREQ[q.k];
 return '<div class="pn cop cq"><h2>こんな親方に来てほしい<span class="sub">条件を出して一門に声をかける</span></h2>'+st+
  '<div class="cqflow"><div><b>① 条件を選ぶ</b>どんな親方がほしいか</div><i>▶</i><div><b>② 一門に声をかける</b>交際費 20 万円</div><i>▶</i><div><b>③ 候補が来る</b>次の 2 場所、「雇える人」に 1〜2 人</div><i>▶</i><div><b>④ 話を持ちかける</b>来てくれるかは評判・関取の数・一門で決まる</div></div>'+
  '<div class="cqg">'+cards+'</div>'+
  '<div class="cqgo"><span>選んだ条件:<b>'+COREQ[sel][0]+'</b>(来る親方の強み '+CQD[sel][1]+')</span><span class="sp"></span><button class="btn main" onclick="cqGo()">'+(again?(q.k===sel?'もう一度声をかける':'条件を変えて声をかけ直す'):'一門に声をかける')+'(20 万円)</button></div>'+
  '<p class="cqnote">数字は推定。実際も部屋の移籍は協会の理事会の承認が要り、同じ一門の部屋に移る例が多いです。</p></div>';};

/* アマチュア大会 */
const parse=s=>{const m=String(s).match(/^(\S+) (.+)\((.+)\)$/);return m?{pl:m[1],n:m[2],s:m[3]}:{pl:'',n:String(s),s:''};};
const FD={M10:'幕下10枚目格付出',MS:'幕下付出',SD:'三段目付出'};
window.amaGo=function(n){const c=[...document.querySelectorAll('.nl.ncg>.nr.nc')].find(e=>{const b=e.querySelector('.bd .t');return b&&b.textContent.includes(n);});
 if(!c){toast('いまの並べ方・しぼり込みでは、この人の札が出ていません。「すべて」にしてください。');return;}
 c.scrollIntoView({behavior:'smooth',block:'center'});c.classList.remove('amfl');void c.offsetWidth;c.classList.add('amfl');};
amaPanel=function(){const L=(G.amaRes||[]).slice(0,4);
 if(!L.length)return '<h3>アマチュア大会</h3><p class="mute kaku" style="font-size:13px">インターハイ(名古屋場所のあと)、国スポ(秋場所のあと)、全国学生選手権と全日本選手権(九州場所のあと)の結果がここに出ます。新弟子の候補にいる人は金色で出ます。全日本・学生・国スポ成年の 8 強は幕下最下位格付出、16 強とインターハイ・国スポ少年の 4 強は三段目最下位格付出の資格になります(1 年間・25 歳未満)。</p>';
 const P={};(G.pros||[]).forEach(p=>{P[p.n]=p;});
 return '<h3>アマチュア大会</h3><div class="amg">'+L.map(x=>{const T=x.top.slice(0,4).map(parse);const nc=T.filter(a=>P[a.n]).length;
  return '<div class="amc"><h4>'+esc(x.t)+'<small>'+bname(x.b)+'のあと・候補 '+nc+' 人</small></h4>'+T.map(a=>{const p=P[a.n];const fd=p&&p.ama?FD[p.ama]||'':'';
   return '<div class="amr'+(p?' c':'')+'"><span class="pl">'+esc(a.pl)+'</span><span class="amn">'+esc(a.n)+'</span><span class="sc">'+esc(a.s)+'</span><span class="sp"></span>'+(fd?'<span class="fd">'+fd+'</span>':'')+(p?'<button class="amgo" onclick="amaGo(\''+esc(a.n).replace(/'/g,"\\'")+'\')">候補にいる ▶ 札へ</button>':'')+'</div>';}).join('')+'</div>';}).join('')+'</div>';};
const st=document.createElement('style');st.textContent=`
.cq .cqst{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:4px 0 10px;border:1px solid #3d6b8a;border-radius:8px;padding:8px 10px;background:rgba(61,107,138,.14);font:13px/1.5 var(--kaku)}
.cq .cqst>b{color:#9cc9e8}
.cq .cqflow{display:flex;gap:6px;align-items:stretch;margin:4px 0 10px;font:13px/1.5 var(--kaku)}
.cq .cqflow div{flex:1;border:1px solid #6b5a33;border-radius:6px;padding:6px 8px;background:rgba(201,162,74,.06)}
.cq .cqflow b{display:block;color:#e0b44a;font:bold 14px var(--min)}.cq .cqflow i{align-self:center;font-style:normal;color:#c9a24a}
.cq .cqg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.cq .cqc{border:1px solid #6b5a33;border-radius:8px;padding:8px 10px;background:rgba(20,16,12,.6);cursor:pointer;position:relative;font:13px/1.5 var(--kaku)}
.cq .cqc.on{border-color:#e0b44a;box-shadow:0 0 0 2px #e0b44a inset;background:rgba(201,162,74,.14)}
.cq .cqc h4{margin:0 0 4px;font:bold 15px var(--min);color:#f3e7c9;padding-right:58px}
.cq .cqmk{display:inline-block;width:22px;height:22px;border-radius:50%;background:#7a1d10;color:#fff;text-align:center;font:bold 13px/22px sans-serif;margin-right:6px}
.cq .cqc p{margin:2px 0}.cq .cqc .k{color:#bfae86;font-size:12px}
.cq .cqtag{position:absolute;right:8px;top:8px;background:#e0b44a;color:#1a140c;border-radius:9px;padding:0 7px;font:bold 11px/18px var(--kaku)}
.cq .cqgo{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:10px;padding:8px 10px;border:1px dashed #c9a24a;border-radius:8px;font:13px/1.5 var(--kaku)}
.cq .cqgo .sp{flex:1}.cq .cqnote{font:12px/1.5 var(--kaku);opacity:.7;margin:6px 0 0}
.amg{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:4px 0 8px}
.amc{border:1px solid #6b5a33;border-radius:8px;background:rgba(20,16,12,.6);padding:6px 8px;font:13px/1.5 var(--kaku)}
.amc h4{margin:0 0 4px;font:bold 14px var(--min);color:#f3e7c9}.amc h4 small{font:12px var(--kaku);opacity:.7;margin-left:6px}
.amr{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:3px 4px;border-radius:5px}
.amr .pl{width:44px;flex:none;font-size:12px;color:#bfae86}.amr .amn,.amr .sc{opacity:.6}.amr .sc{font-size:12px}.amr .sp{flex:1}
.amr.c{background:rgba(224,180,74,.18);box-shadow:inset 3px 0 0 #e0b44a}.amr.c .amn{opacity:1;font-weight:bold;color:#f3e7c9}.amr.c .sc{opacity:1}
.amr .fd{font-size:11px;background:#7a1d10;color:#fff;border-radius:8px;padding:0 6px}
.amr .amgo{border:1px solid #e0b44a;border-radius:12px;padding:1px 8px;font:12px var(--kaku);color:#e0b44a;background:transparent;cursor:pointer;white-space:nowrap}
.nr.nc.amfl{animation:amfl 1.6s ease-out}@keyframes amfl{0%,40%{box-shadow:0 0 0 4px #e0b44a}100%{box-shadow:0 0 0 0 transparent}}
@media(max-width:760px){.cq .cqg,.amg{grid-template-columns:1fr}.cq .cqflow{flex-wrap:wrap}.cq .cqflow div{flex:1 1 40%}.cq .cqflow i{display:none}}
`;document.head.appendChild(st);
})();
