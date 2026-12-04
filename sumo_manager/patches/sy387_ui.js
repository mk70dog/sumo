/* v383 スタッフの予定はスタッフタブの「予定」へ(ダルマさん「scr14b スタッフの予定はスタッフタブに?」→ 案 →「実施」12-05)
   ・研修の予定は G.splan[場所][週][人の id]={L,k}(1 週に何人でも)。前の G.plan の ken はここへ移す。
   ・稽古タブの帯(scr14b)には、スタッフの不在を見るだけの札で出す(押すとスタッフタブの予定へ)。予定の窓から研修の欄を外す。 */
(function(){
function SP(){G.splan=G.splan||{};const P=G.plan||{};
 for(const b in P)for(const w in P[b]){const p=P[b][w];if(p&&p.ken){const e=(G.splan[b]=G.splan[b]||{});(e[w]=e[w]||{})[p.ken.id]={L:p.ken.L||'s',k:p.ken.k};delete p.ken;if(!Object.keys(p).some(k=>p[k]!=null&&p[k]!==''))delete P[b][w];}}
 for(const b in G.splan)if(+b<G.bnum)delete G.splan[b];return G.splan;}
window.syPlan=SP;
const tb=()=>G.phase==='train'?G.bnum:G.bnum+1;
const nm=P=>P.n.replace(/[((]師匠[))]/,'').replace(/[((]マネージャー[))]/,'').replace(/[((]おかみさん[))]/,'');
const role=P=>({oy:'師匠',co:'部屋付き親方',sc:'マネージャー',ok:'おかみさん'})[P.t]||'';
const awKey=id=>id==='oy'?'oy':id[0]==='s'?id.slice(1):null;
/* その人のその週のようす:[種類, 字] */
function cell(P,b,w){const id=P.id;const cur=b===G.bnum&&G.phase==='train';
 if(cur&&w<G.wk)return ['past',''];
 if(cur&&G.ken&&G.ken[id]&&G.ken[id].w>0&&w>=G.wk&&w<G.wk+G.ken[id].w)return ['ken','研修中'];
 const S=SP()[b]||{};for(let k=0;k<3;k++){const e=(S[w-k]||{})[id];if(e){const L=KENL[e.L]||KENL.s;if(k===0)return ['plan',L.n+'へ'];if(L.w>k)return ['plan2','研修中'];}}
 if(cur&&w===G.wk){const a=awKey(id);const tw=(G.tmp&&G.tmp.awW)||{};if(a&&(tw[a]||[]).length)return ['vis','新弟子に会いに'];if(id==='oy'&&G.tmp&&G.tmp.away>0)return ['out','不在'];}
 if(cur&&w===G.wk+1&&id==='oy'&&G.awayN>0)return ['out','不在(遠方)'];
 return ['',''];}
window.syCell=cell;
function table(){const b=tb();const W=kenWho();let h='<div class="sytw"><table class="syt"><tr><th></th>';
 for(let w=1;w<=WEEKS;w++)h+='<th class="'+(b===G.bnum&&G.phase==='train'&&w===G.wk?'now':'')+'">第 '+w+' 週'+(b===G.bnum&&G.phase==='train'&&w===G.wk?'<em>いま</em>':'')+'</th>';
 h+='<th>本場所</th></tr>';
 W.forEach(P=>{h+='<tr><th><b>'+esc(nm(P))+'</b><small>'+role(P)+'</small></th>';
  for(let w=1;w<=WEEKS;w++){const [k,t]=cell(P,b,w);const can=k===''||k==='plan';const now=b===G.bnum&&G.phase==='train'&&w===G.wk;
   h+='<td class="'+(now?'now ':'')+(k==='past'?'past':'')+'">'+(k&&k!=='past'?'<span class="syk '+k+'">'+esc(t)+'</span>':'')+(can&&!(now&&k==='')?'':'')+(can?'<button class="sya'+(k?' ed':'')+'" onclick="syOpen(\''+P.id+'\','+w+')">'+(k?'変える':'+ 研修')+'</button>':'')+'</td>';}
  h+='<td class="bs"><span class="mute">本場所</span></td></tr>';});
 return h+'</table></div>';}
window.syPanel=function(){const b=tb();return '<div class="pn" id="sypn"><h2>スタッフの予定<span class="sub">'+esc(bname(b))+' 前の 6 週</span></h2>'+
 '<div class="syleg"><span class="syk ken">研修中</span><span class="syk plan">研修の予定</span><span class="syk vis">新弟子に会いに</span><span class="syk out">不在</span></div>'+table()+
 '<div class="hl" style="margin-top:8px">・「+ 研修」を押すと、その週から研修に出す予定を入れられます。その週になると自動で出発し、費用を払います(資金が足りないと取りやめ)。<br>・研修中はその人の仕事の効き目が下がります(師匠:'+esc(KENOFF.oy)+'/部屋付き親方:'+esc(KENOFF.co)+'/マネージャー:'+esc(KENOFF.sc)+'/おかみさん:'+esc(KENOFF.ok)+')。1 年以内に続けて出すと効きにくくなります。<br>・新弟子に会いに行く人は、新弟子タブで決めます(今週の分がここに出ます)。</div></div>';};
window.syOpen=function(id,w){const b=tb();const P=kenWho().find(x=>x.id===id);if(!P)return;const e=((SP()[b]||{})[w]||{})[id];UI.syE={id,b,w,L:e?e.L:'s',k:e?e.k:(KENK[P.t]||[])[0],on:!!e};syM();};
function syM(){const E=UI.syE;const P=kenWho().find(x=>x.id===E.id);if(!P)return closeM();
 const opt=(name,cur,arr)=>'<div class="btns" style="flex-wrap:wrap">'+arr.map(([v,t])=>'<button class="btn sm'+(cur===v?' main':'')+'" onclick="sySet(\''+name+'\',\''+v+'\')">'+t+'</button>').join('')+'</div>';
 openM('<h2>'+esc(nm(P))+' <small class="mute">'+role(P)+'</small></h2><p class="kaku">'+esc(bname(E.b))+' 前・第 '+E.w+' 週から。'+esc(KENW[P.t]||'研修')+'</p>'+
  '<h3>研修</h3>'+opt('on',E.on?'1':'0',[['0','出さない'],['1','研修に出す']])+
  (E.on?'<h3>長さ</h3>'+opt('L',E.L,Object.keys(KENL).map(k=>[k,KENL[k].n+'('+KENL[k].w+' 週・'+man(Math.round(KENC[P.t]*KENL[k].c))+')']))+
   '<h3>伸ばしたい力</h3>'+opt('k',E.k,(KENK[P.t]||[]).map(k=>[k,KENN[k]||k]))+'<p class="mute" style="font-size:12px">留守のあいだ:'+esc(KENOFF[P.t]||'')+'</p>':'')+
  '<div class="btns" style="margin-top:12px"><button class="btn main" onclick="sySave()">決める</button><button class="btn" onclick="closeM()">やめる</button></div>');}
window.sySet=function(k,v){const E=UI.syE;if(k==='on')E.on=v==='1';else E[k]=v;syM();};
window.sySave=function(){const E=UI.syE;const S=SP();const s=(S[E.b]=S[E.b]||{});const c=(s[E.w]=s[E.w]||{});
 /* 同じ人の重なる予定は消す */
 for(const w in s){if(s[w][E.id]&&+w!==E.w){const L=(KENL[s[w][E.id].L]||KENL.s).w,L2=(KENL[E.L]||KENL.s).w;if(E.on&&+w<E.w+L2&&E.w<+w+L)delete s[w][E.id];}}
 if(E.on)c[E.id]={L:E.L,k:E.k};else delete c[E.id];if(!Object.keys(c).length)delete s[E.w];closeM();save();render();};
/* その週になったら出発 */
const dw=doWeek;doWeek=function(){try{if(G.phase==='train'){const s=(SP()[G.bnum]||{});const e=s[G.wk];if(e){for(const id in e){const P=kenWho().find(x=>x.id===id);const x=e[id];G.ken=G.ken||{};if(!P||G.ken[id])continue;const L=KENL[x.L]?x.L:'s';const c=Math.round(KENC[P.t]*KENL[L].c);
    if(G.money<c){addNews(P.n+'の研修は、資金が足りず取りやめました。');continue;}G.money-=c;G.ken[id]={k:x.k,b:G.bnum,L:L,w:KENL[L].w};addNews(P.n+'を'+KENW[P.t]+'('+KENL[L].n+'・'+KENL[L].w+' 週)に出しました('+(KENN[x.k]||'')+'。費用 '+man(c)+'。予定どおり)。');}
   delete s[G.wk];}}}catch(er){console.error(er)}return dw.apply(this,arguments);};
/* 予定の窓(部屋全体)から研修の欄を外す */
const oM=openM;openM=function(h){if(typeof h==='string'&&h.indexOf('>研修に出す</h3>')>=0)h=h.replace(/<h3[^>]*>研修に出す<\/h3>[\s\S]*?(?=<h3[^>]*>メモ<\/h3>)/,'<p class="mute" style="font-size:12px;margin:8px 0">研修の予定は、スタッフタブの「予定」で入れます。</p>');return oM.apply(this,[h].concat([].slice.call(arguments,1)));};
/* 稽古タブの帯にスタッフの不在を見るだけの札で */
function stripStaff(){const box=document.querySelector('.kcst');if(!box||box.dataset.sy)return;box.dataset.sy=1;const b=G.bnum;const W=kenWho();
 const cells=[...box.querySelectorAll('.cwk')];cells.forEach((c,i)=>{const w=i+1;if(w>WEEKS)return;
  /* 前からの研修の札(予定の分)は消して、ここで作り直す */
  c.querySelectorAll('.cit').forEach(x=>{if(/研修/.test(x.textContent))x.remove();});
  const L=[];W.forEach(P=>{const [k,t]=cell(P,b,w);if(k&&k!=='past')L.push('<span class="syk '+k+'">'+esc(nm(P))+':'+esc(t.replace(/へ$/,''))+'</span>');});
  if(L.length){const cb=c.querySelector('.cwb');const m=cb&&cb.querySelector('.mute');if(m&&/ふだん/.test(m.textContent)&&!cb.querySelector('.cit'))m.remove();
   (cb||c).insertAdjacentHTML('beforeend','<div class="sycs" onclick="UI.stT=\'yo\';go(\'staff\')" title="スタッフタブの予定へ">'+L.join('')+'</div>');}});}
/* スタッフタブに小さいタブ「予定」 */
function staffTab(){if(UI.view!=='staff')return;const app=document.getElementById('app');const bar=app&&app.querySelector('.krt');if(!bar)return;
 if(!bar.querySelector('[data-yo]')){const n=Object.values(SP()[tb()]||{}).reduce((t,e)=>t+Object.keys(e).length,0);const cn=bar.querySelector('[data-con]');const h='<button data-yo="1" onclick="stTab(\'yo\')">予定'+(n?'('+n+')':'')+'</button>';cn?cn.insertAdjacentHTML('beforebegin',h):bar.insertAdjacentHTML('beforeend',h);}
 if(UI.stT!=='yo'||document.getElementById('sypn'))return;
 bar.querySelectorAll('button').forEach(b=>b.classList.toggle('on',!!b.dataset.yo));let e=bar.nextElementSibling;while(e){const nx=e.nextElementSibling;if(!e.classList.contains('stsum'))e.style.display='none';e=nx;}
 const w=document.createElement('div');w.innerHTML=syPanel();app.appendChild(w.firstChild);}
document.head.insertAdjacentHTML('beforeend','<style id="sycss">.sytw{overflow-x:auto}.syt{border-collapse:collapse;width:100%;min-width:640px;font-size:13px}.syt th,.syt td{border:1px solid #3a2f20;padding:6px 4px;text-align:center;vertical-align:top}'+
'.syt tr>th:first-child{text-align:left;white-space:nowrap;background:#16110c}.syt th small{display:block;font-size:11px;color:#8a7a5a;font-weight:400}.syt th em{display:block;font-style:normal;color:#f3c64a;font-size:11px}'+
'.syt .now{background:rgba(201,162,74,.12)}.syt .past{background:#0d0a08;opacity:.5}.syt td.bs{background:#120e0a}'+
'.syk{display:inline-block;border-radius:6px;padding:2px 6px;font-size:12px;font-weight:700;margin:1px}.syk.ken{background:#2f5d8a;color:#fff}.syk.plan,.syk.plan2{border:1px dashed #c9a24a;color:#f3c64a}.syk.vis{background:#8a3a1c;color:#fff}.syk.out{background:#2a2622;color:#f3ead8;border:1px solid #000}'+
'.sya{display:block;margin:4px auto 0;background:none;border:1px dashed #4a3c26;color:#8a7a5a;border-radius:6px;font-size:11px;padding:2px 6px;cursor:pointer}.sya.ed{border-style:solid}'+
'.syleg{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 8px}.sycs{margin-top:3px;cursor:pointer}.sycs .syk{font-size:10px;padding:1px 4px}</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='keiko')stripStaff();staffTab();}catch(e){console.error(e)}return x;};
})();
