<script>/* v279 週の予定の窓を細かく・分かりやすく(見本 wp3。ダルマさん「わかりやすくもう少し細かい設定ができるようにする」「個人設定はできる?」→「3」)。
 この週のねらい(ひと押しで中身・強さ・午後が決まる)+細かく決める(だれに・日数・強さ・午後・中身)+一人ずつ(その週だけ)+研修・メモ+この週の予定のまとめ。
 予定の新しい項目:who(''|sk|ms|low|young|inj)・inj(けが人は治療へ)・menu・it・pm・aim・ind{id:{menu,it,pm}}。前の mn(休/出)は開くときに menu へ移す。 */
(function(){
const AIM={oik:{n:'場所前の追い込み',d:'申し合い・強め・昼寝',s:{menu:'申',it:2,pm:'昼'}},
 tsu:{n:'疲れを抜く',d:'基礎・軽め・昼寝・週 5 日',s:{menu:'基',it:0,pm:'昼',kd:5}},
 wak:{n:'若手を鍛える',d:'幕下以下:ぶつかり・強め・筋トレ',s:{who:'low',menu:'ぶ',it:2,pm:'筋'}},
 keg:{n:'けが人の回復',d:'けが人:休養・治療',s:{who:'inj',menu:'休',it:0,pm:'治'}},
 dek:{n:'出稽古',d:'関取・幕下:出稽古',s:{who:'ms',menu:'出'}},
 kyu:{n:'休養の週',d:'全員休む',s:{menu:'休',it:0,pm:'治'}}};
const WHO={'':'全員',sk:'関取だけ',ms:'関取と幕下',low:'幕下以下だけ',young:'若い衆(入門 3 年まで)',inj:'けが人だけ'};
const ML=['基','申','三','ぶ','研','休','出'];
const MS={基:'四股・すり足',申:'技・調子',三:'格上がいると◎',ぶ:'持久力・とても疲れる',研:'体は休まる',休:'全員休む',出:'よその部屋へ'};
const ITS=['疲れ ×0.55','','伸び ×1.3・けが↑','伸び ×1.6・けが↑↑'];
function inWho(r,w){if(!w)return true;if(w==='sk')return r.d<=1;if(w==='ms')return r.d<=2;if(w==='low')return r.d>=2;if(w==='young')return (G.bnum-(r.join==null?G.bnum:r.join))<18;if(w==='inj')return !!r.inj;return true;}
function fix(p){if(p.mn==='休'&&!p.menu){p.menu='休';p.it=0;p.pm='治';}if(p.mn==='出'&&!p.menu){p.menu='出';p.who='ms';}p.mn=null;if(p.inj==null)p.inj=true;return p;}
function grp(p){return !!(p.menu||p.it!=null||p.pm);}
function sumHTML(p){const L=ownAll();const T=grp(p)?L.filter(r=>inWho(r,p.who)):[];const ni=p.inj&&p.who!=='inj'?T.filter(r=>r.inj).length:0;
 const parts=[];if(p.menu)parts.push((MENU[p.menu]||{}).n||p.menu);if(p.it!=null)parts.push(INT[p.it].n);
 let t='';if(grp(p))t+=WHO[p.who||'']+'('+(T.length-ni)+' 人'+(ni?'・けが人 '+ni+' 人は治療':'')+'):<b>'+(parts.join('・')||'中身と強さはいつも通り')+'</b>'+(p.pm?'、稽古のあとは<b>'+PM[p.pm].n+'</b>':'');
 else t+='全員:<b>いつも通り</b>(一人ずつの設定のまま)';
 t+='、'+(p.kd?'週 '+p.kd+' 日':'稽古の日数はいつも通り');
 const ind=Object.keys(p.ind||{}).filter(id=>G.R[id]&&Object.keys(p.ind[id]).length);
 if(ind.length)t+='<br>一人ずつ:'+ind.map(id=>{const q=p.ind[id];return esc(G.R[id].n)+'('+[q.menu?(MENU[q.menu]||{}).n:null,q.it!=null?INT[q.it].n:null,q.pm?PM[q.pm].n:null].filter(Boolean).join('・')+')';}).join('、');
 if(p.ken){const P=kenWho().find(x=>x.id===p.ken.id);if(P)t+='<br>研修:'+esc(P.n.replace(/[((]師匠[))]/,''))+'('+(KENL[p.ken.L]||KENL.s).n+')';}
 let ex='';if(grp(p)){const m=MENU[p.menu]||{f:12,i:1},I=INT[p.it==null?1:p.it];const f=m.f*I.f;const g=(p.menu==='休'||p.menu==='研')?0:I.g*(p.kd?p.kd/6:1);
  ex='見込み:'+(g===0?'今週はあまり伸びない':g<.8?'伸びは少なめ':g<1.2?'ふつうに伸びる':'よく伸びる')+'/疲れは'+(f<0?'抜ける':f<8?'少ない':f<18?'ふつう':'多い')+(I.i>1.5?'/けがの心配が増える':I.i<.7?'/けがの心配は少ない':'');}
 return '<div class="wpsum"><b>この週の予定</b><br>'+t+(ex?'<br><span class="mute2">'+ex+'</span>':'')+'</div>';}
calM=function(){const E=UI.calE;const {b,w}=E;const p=fix(E.p);const d0=wkD(b,w);
 const L=calEv(b,w).filter(x=>!['kd','rest','dek','memo','kg'].includes(x[0]));
 const B=(fn,arg,t,on,sub)=>'<button class="btn sm'+(on?' main':'')+'" onclick="'+fn+'('+arg+')"><span>'+t+'</span>'+(sub?'<small>'+sub+'</small>':'')+'</button>';
 const row=a=>'<div class="btns wprow">'+a.join('')+'</div>';
 const H=(t,d)=>'<h3 class="wph">'+t+(d?' <small>'+d+'</small>':'')+'</h3>';
 let h='<h2>'+BASHO[(b-1)%6]+'場所前 第 '+w+' 週('+md(d0)+'〜)</h2>'+(L.length?'<div class="kaku" style="margin-bottom:6px">'+L.map(x=>chip(x[0])+esc(x[1])).join(' ')+'</div>':'');
 h+=H('この週のねらい','1 つ選ぶだけで中身・強さ・午後が決まります')+'<div class="btns wpaim">'+
  '<button class="btn'+(!p.aim&&!grp(p)?' main':'')+'" onclick="wpAim(\'\')"><b>いつも通り</b><small>一人ずつの設定のまま</small></button>'+
  Object.keys(AIM).map(k=>'<button class="btn'+(p.aim===k?' main':'')+'" onclick="wpAim(\''+k+'\')"><b>'+AIM[k].n+'</b><small>'+AIM[k].d+'</small></button>').join('')+'</div>';
 h+='<details class="wpd"'+(UI.wpOpen?' open':'')+' ontoggle="UI.wpOpen=this.open"><summary>細かく決める(だれに・日数・中身・強さ・午後)</summary>'+
  H('だれに')+row(Object.keys(WHO).map(k=>B('wpSet',"'who','"+k+"'",WHO[k],(p.who||'')===k)))+
  '<label class="wpck"><input type="checkbox"'+(p.inj?' checked':'')+' onchange="wpSet(\'inj\',this.checked?1:0)"> けが人は対象から外し、治療に回す</label>'+
  H('稽古の日数')+row([['','いつも通り','週 6 日'],['6','週 6 日',''],['5','週 5 日','疲れが抜ける'],['4','週 4 日','伸びは減る']].map(x=>B('wpSet',"'kd','"+x[0]+"'",x[1],String(p.kd||'')===x[0],x[2])))+
  H('稽古の中身','部屋全体でそろえるとき')+row([B('wpSet',"'menu',''",'いつも通り',!p.menu,'一人ずつの設定')].concat(ML.map(k=>B('wpSet',"'menu','"+k+"'",MENU[k].n.replace(/\(.*$/,''),p.menu===k,MS[k]))))+
  H('稽古の強さ')+row([B('wpSet',"'it',''",'いつも通り',p.it==null)].concat(INT.map((x,i)=>B('wpSet',"'it','"+i+"'",x.n,p.it===i,ITS[i]))))+
  H('稽古のあと(午後)')+row([B('wpSet',"'pm',''",'いつも通り',!p.pm)].concat(Object.keys(PM).map(k=>B('wpSet',"'pm','"+k+"'",PM[k].n,p.pm===k,PM[k].d.replace(/(契約で効果大)/,'')))))+'</details>';
 const R=ownAll().slice().sort((a,b)=>a.d-b.d||(a.pos||0)-(b.pos||0));const ind=p.ind||{};
 const sel=(id,k,cur,opts)=>'<select onchange="wpInd(\''+id+'\',\''+k+'\',this.value)"><option value="">部屋の設定どおり</option>'+opts.map(o=>'<option value="'+o[0]+'"'+(String(cur==null?'':cur)===String(o[0])?' selected':'')+'>'+o[1]+'</option>').join('')+'</select>';
 h+='<details class="wpd"'+(UI.wpInd?' open':'')+' ontoggle="UI.wpInd=this.open"><summary>一人ずつ決める(この週だけ。'+Object.keys(ind).filter(id=>Object.keys(ind[id]).length).length+' 人)</summary><div class="wpind">'+
  R.map(r=>{const q=ind[r.id]||{};return '<div class="wpr"><span class="wpn">'+esc(r.n)+'<small>'+esc(DN[r.d]||'')+'</small>'+(r.inj?'<em>けが</em>':'')+'</span>'+
   sel(r.id,'menu',q.menu,ML.map(k=>[k,MENU[k].n.replace(/\(.*$/,'')]))+sel(r.id,'it',q.it,INT.map((x,i)=>[i,x.n]))+sel(r.id,'pm',q.pm,Object.keys(PM).map(k=>[k,PM[k].n]))+'</div>';}).join('')+'</div></details>';
 const W=kenWho().filter(x=>!kenAway(x.id));const kp=p.ken||{};const P=W.find(x=>x.id===kp.id);
 const opt=(name,cur,arr)=>'<div class="btns wprow">'+arr.map(([v,t])=>'<button class="btn sm'+((cur||'')===v?' main':'')+'" onclick="calSet(\''+name+'\',\''+v+'\')">'+t+'</button>').join('')+'</div>';
 h+=H('研修に出す')+opt('kid',kp.id,[['','出さない']].concat(W.map(x=>[x.id,x.n.replace(/[((]師匠[))]/,'')])))+
  (P?opt('kL',kp.L||'s',Object.keys(KENL).map(k=>[k,KENL[k].n+'('+KENL[k].w+' 週・'+man(Math.round(KENC[P.t]*KENL[k].c))+')']))+opt('kk',kp.k,(KENK[P.t]||[]).map(k=>[k,KENN[k]||k])):'')+
  H('メモ')+'<input id="calMemo" value="'+esc(p.memo||'')+'" maxlength="20" placeholder="例:けが明けの○○は軽め" style="width:100%;font-size:15px;padding:6px">'+sumHTML(p)+
  '<div class="btns" style="margin-top:12px"><button class="btn main" onclick="calSave()">決める</button><button class="btn" onclick="UI.calE.p={};calSave()">予定を消す</button><button class="btn" onclick="closeM()">やめる</button></div>';
 openM(h);};
function keep(){const p=UI.calE.p;const m=document.getElementById('calMemo');if(m)p.memo=m.value;return p;}
window.wpAim=function(k){const p=keep();['who','menu','it','pm','kd'].forEach(x=>p[x]=null);p.aim=k||null;if(k)Object.assign(p,AIM[k].s);calM();};
window.wpSet=function(k,v){const p=keep();p.aim=null;if(k==='inj')p.inj=!!+v;else if(k==='kd')p.kd=v?+v:null;else if(k==='it')p.it=v===''?null:+v;else p[k]=v||null;calM();};
window.wpInd=function(id,k,v){const p=keep();p.ind=p.ind||{};const q=p.ind[id]=p.ind[id]||{};if(v==='')delete q[k];else q[k]=k==='it'?+v:v;if(!Object.keys(q).length)delete p.ind[id];if(!Object.keys(p.ind).length)p.ind=null;calM();};
const sv0=window.calSave;window.calSave=function(){const p=UI.calE.p;if(p&&!grp(p)&&!p.ind&&!p.kd&&!p.ken&&!(p.memo||'').trim()){UI.calE.p={};}else if(p&&!grp(p)&&p.inj===true)p.inj=null;return sv0.apply(this,arguments);};
/* カレンダーの印 */
CALC.kg=['稽','#4a6a8a'];CALN.kg='稽古の予定';
const ce0=calEv;calEv=function(b,w){const L=ce0.apply(this,arguments);try{const p=typeof w==='number'?planOf(b,w):null;if(p&&!p.mn){let t=p.aim&&AIM[p.aim]?AIM[p.aim].n:p.menu?(MENU[p.menu]||{}).n.replace(/\(.*$/,''):p.it!=null?'稽古 '+INT[p.it].n:p.pm?'午後 '+PM[p.pm].n:'';
  if(t)L.push([p.menu==='休'?'rest':p.menu==='出'?'dek':'kg',t]);const n=p.ind?Object.keys(p.ind).length:0;if(n)L.push(['kg','一人ずつ '+n+' 人']);}}catch(e){}return L;};window.calEv=calEv;
/* 週の始めに当てはめ、週の終わりに戻す */
const dw1=doWeek;doWeek=function(){const p=(G&&G.phase==='train')?planOf(G.bnum,G.wk):null;if(!p||(!grp(p)&&!p.ind))return dw1.apply(this,arguments);
 const M0={};const put=(r,q)=>{if(!M0[r.id])M0[r.id]=[r.menu,r.it,r.pm,r.kMan];r.kMan=1;if(q.menu)r.menu=q.menu;if(q.it!=null)r.it=q.it;if(q.pm)r.pm=q.pm;if(q.menu==='休'&&q.it==null)r.it=0;};
 let n=0,ni=0;
 if(grp(p))ownAll().forEach(r=>{if(!inWho(r,p.who))return;if(p.menu==='出'&&r.inj)return;if(r.inj&&p.inj&&p.who!=='inj'){put(r,{menu:'休',it:0,pm:'治'});ni++;return;}put(r,p);n++;});
 if(p.ind){const A=ownAll();for(const id in p.ind){const r=G.R[id];if(r&&A.includes(r))put(r,p.ind[id]);}}
 if(grp(p)){const t=p.aim&&AIM[p.aim]?AIM[p.aim].n:[p.menu?(MENU[p.menu]||{}).n.replace(/\(.*$/,''):null,p.it!=null?INT[p.it].n:null,p.pm?PM[p.pm].n:null].filter(Boolean).join('・');
  addNews('予定どおり、今週は'+WHO[p.who||'']+'('+n+' 人)が「'+t+'」の稽古をしました'+(ni?'。けが人 '+ni+' 人は治療に回しました':'')+'。');}
 if(p.ind)addNews('予定どおり、'+Object.keys(p.ind).length+' 人は一人ずつ決めた稽古をしました。');
 try{return dw1.apply(this,arguments);}finally{for(const id in M0){const r=G.R[id];if(!r)continue;const m=M0[id];r.menu=m[0];r.it=m[1];r.pm=m[2];if(m[3])r.kMan=m[3];else delete r.kMan;}}};
document.head.insertAdjacentHTML('beforeend','<style>.wph{margin:12px 0 4px}.wph small{font-weight:normal;opacity:.65;font-size:12px}.wprow{flex-wrap:wrap;gap:6px}.wprow .btn{text-align:left;line-height:1.25}.wprow .btn small{display:block;opacity:.7;font-size:11px}'+
 '.wpaim{flex-wrap:wrap;gap:8px}.wpaim .btn{text-align:left;padding:8px 10px;min-width:150px}.wpaim .btn small{display:block;opacity:.75;font-size:12px}'+
 '.wpd{margin-top:10px}.wpd>summary{cursor:pointer;color:#c9a227;font-size:15px}.wpck{display:block;margin-top:6px;font-size:14px}'+
 '.wpind{max-height:320px;overflow:auto;margin-top:6px;border:1px solid rgba(201,162,39,.4);border-radius:4px}.wpr{display:flex;gap:6px;align-items:center;padding:4px 6px;border-bottom:1px solid rgba(128,128,128,.25);flex-wrap:wrap}.wpn{min-width:120px;font-weight:700}.wpn small{font-weight:normal;opacity:.65;margin-left:4px;font-size:11px}.wpn em{font-style:normal;background:#b33;color:#fff;font-size:10px;padding:0 4px;border-radius:6px;margin-left:4px}.wpr select{font-size:13px;padding:2px;max-width:150px}'+
 '.wpsum{margin-top:12px;border:1px solid #c9a227;border-radius:6px;padding:8px 10px;background:rgba(201,162,39,.08);font-size:14px;line-height:1.6}.wpsum .mute2{opacity:.75}</style>');
})();
</script>
