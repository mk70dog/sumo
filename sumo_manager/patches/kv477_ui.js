/* v474 稽古の見える化(ダルマさん「体力・技術・柔軟性・疲れなどを稽古の内容で見えるようにするのはどう?」→ 見本 kv1〜kv3 →「全て実施」)。
 ① メニューの効き目を棒で(MENU の w・f・i から。体力=筋力・瞬発力・持久力・回復力・腰の重さ、技術=技 10、柔軟性、心=心 6、疲れ=f、けが=i。5 段階)
 ② 1 週間を過ごしたあとの「今週の伸び」(全員。体力・技術・柔軟性・心の合計の伸びと疲れの変わり方。G.wkG)
 ③ 疲れを緑・黄・赤の帯で(緑 45 未満・黄・赤 70 以上=伸びが落ち始める)。赤の人に強い稽古なら注意と「この N 人だけ軽めにする」。 */
(function(){
 const PH=['str','exp','end','rec','kos'],TE=['tac','tsk','mae','mig','hid','yor','nag','hik','ash','tgw'],MI=['tos','rei','sho','ken','gam','pro'];
 const CATS=[['体力',PH,'#e08a5a'],['技術',TE,'#6aa8e8'],['柔軟性',['flx'],'#7fd18b'],['心',MI,'#c9a0e8']];
 const sumW=(w,K)=>K.reduce((t,k)=>t+(w[k]||0),0);
 const MX={体力:3.3,技術:7.2,柔軟性:1,心:2.4,疲れ:18,けが:1.3},COL={体力:'#e08a5a',技術:'#6aa8e8',柔軟性:'#7fd18b',心:'#c9a0e8',疲れ:'#e0c060',けが:'#e07a6a'};
 const lv=(k,v)=>v<=0?0:Math.max(1,Math.min(5,Math.round(v/MX[k]*5)));
 window.kvScore=function(m){const M=MENU[m];if(!M)return null;const w=M.w||{};return {体力:sumW(w,PH),技術:sumW(w,TE),柔軟性:w.flx||0,心:sumW(w,MI),疲れ:Math.max(0,M.f),けが:M.i};};
 window.kvBars=function(m){const S=kvScore(m);if(!S)return '';return Object.keys(S).map(k=>{const L=lv(k,S[k]);let b='';for(let i=0;i<5;i++)b+='<i'+(i<L?' style="background:'+COL[k]+'"':'')+'></i>';return '<div class="kvbr"><span>'+k+'</span><span class="kvbx">'+b+'</span></div>';}).join('');};
 const fc=v=>v>=70?'r':v>=45?'y':'g';
 window.kvFat=function(v){v=Math.round(v||0);return '<span class="kvfb"><i class="'+fc(v)+'" style="width:'+Math.min(100,v)+'%"></i></span><em class="kvf '+fc(v)+'">'+v+'</em>';};
 /* ② 週の伸びをとる */
 const snap=()=>{const o={};ownAll().forEach(r=>{o[r.id]={a:Object.assign({},r.a),fat:r.fat,menu:r.menu,it:r.it};});return o;};
 const dw0=doWeek;doWeek=function(){let S=null,wk=G&&G.wk;try{if(G&&G.phase==='train')S=snap();}catch(e){}
  const res=dw0.apply(this,arguments);
  try{if(S){const rows=[];ownAll().forEach(r=>{const s=S[r.id];if(!s||!r.a)return;const d={};CATS.forEach(([n,K])=>{d[n]=Math.round(K.reduce((t,k)=>t+((r.a[k]||0)-(s.a[k]||0)),0)*10)/10;});
     rows.push({id:r.id,n:r.n,rk:r.rkS||'',m:s.menu,it:s.it,d:d,f0:Math.round(s.fat),f1:Math.round(r.fat)});});
    G.wkG={w:wk,rows:rows};}}catch(e){}
  return res;};
 function growthHTML(){const W=G.wkG;if(!W||!W.rows||!W.rows.length||G.phase!=='train')return '';
  const R=W.rows.filter(x=>G.R[x.id]&&!G.R[x.id].ret);if(!R.length)return '';
  let best=null;R.forEach(x=>CATS.forEach(([n])=>{if(!best||x.d[n]>best[2])best=[x.n,n,x.d[n]];}));
  const cell=v=>'<td class="'+(v>=.1?'up':v<=0?'mu':'')+'">'+(v>0?'+':v<0?'':'+')+v.toFixed(2)+'</td>';
  const mn=x=>x.m?((MENU[x.m]?MENU[x.m].n.replace(/\(.*\)/,''):x.m)+(x.it!=null&&INT[x.it]?'・'+INT[x.it].n:'')):'—';
  return '<details class="pn kvg" open><summary><b>第 '+W.w+' 週の伸び</b><span class="sub">1 週間を過ごした結果。数字は 1〜20 の力の伸び(合計)。金色=大きく伸びた・赤=疲れすぎ</span></summary><div class="kvtw"><table><tr><th>力士</th><th>稽古</th>'+CATS.map(c=>'<th>'+c[0]+'</th>').join('')+'<th>疲れ</th></tr>'+
   R.map(x=>'<tr><td><b class="nm" onclick="showR('+x.id+')">'+esc(x.n)+'</b> <small>'+esc(x.rk)+'</small></td><td class="mn">'+esc(mn(x))+'</td>'+CATS.map(c=>cell(x.d[c[0]]||0)).join('')+'<td class="'+(x.f1>=70?'dn':'')+'">'+x.f0+'→'+x.f1+'</td></tr>').join('')+'</table></div>'+
   (best&&best[2]>0?'<div class="kvn">いちばん伸びたのは '+esc(best[0])+'('+best[1]+' +'+best[2].toFixed(2)+')。</div>':'')+'</details>';}
 /* ① メニューの効き目 */
 function menuHTML(){const used={};ownAll().forEach(r=>{if(r.menu)used[r.menu]=1;});
  return '<details class="pn kvm"><summary><b>稽古の種類と効き目</b><span class="sub">棒=どれだけ伸びるか・疲れるか・けがのしやすさ(5 段階)。青い枠=今週だれかが選んでいる稽古</span></summary><div class="kvgrid">'+
   Object.keys(MENU).map(k=>'<div class="kvc'+(used[k]?' on':'')+'"><b>'+esc(MENU[k].n.replace(/\(.*\)/,''))+'</b>'+kvBars(k)+'</div>').join('')+
   '</div><div class="kvn">強さ(軽め・ふつう・強め・猛稽古)で、伸びと疲れがそろって上下します(軽め:伸び ×0.6・疲れ ×0.55/猛稽古:伸び ×1.6・疲れ ×2)。</div></details>';}
 /* ③ 疲れの帯と注意 */
 const heavy=r=>{const M=MENU[r.menu],I=INT[r.it==null?1:r.it];return M&&I&&M.f*I.f>=12;};
 function fatFix(root){root.querySelectorAll('.kg').forEach(g=>{const sp=[...g.querySelectorAll('.kgl>span')];const red=[];
   sp.forEach(s=>{const m=(s.getAttribute('onclick')||'').match(/showR\((\d+)\)/);if(!m)return;const r=G.R[+m[1]];if(!r)return;const sm=s.querySelector('small');if(sm)sm.innerHTML=kvFat(r.fat);s.classList.add('kvch');if(r.fat>=70&&heavy(r)&&!(r.inj&&r.inj.s>=2))red.push(r);});
   if(red.length&&!g.querySelector('.kvw')){const d=document.createElement('div');d.className='kvw';d.innerHTML=red.map(r=>esc(r.n)).join('・')+'は疲れすぎです。このままだと伸びが落ちて、けがもしやすくなります。<button class="btn sm" onclick="ktSet(['+red.map(r=>r.id).join(',')+'],\'it\',0)">この '+red.length+' 人だけ軽めにする</button>';g.appendChild(d);}});}
 const rd0=render;render=function(){const x=rd0.apply(this,arguments);try{if(UI.view==='keiko'&&G&&G.phase==='train'){const app=document.getElementById('app');const tb=app.querySelector('.ktabs>button.on');const wk=!tb||tb===app.querySelector('.ktabs>button');
   if(wk){const km=app.querySelector('.pn.kmain');if(km&&!app.querySelector('.kvg')){const g=growthHTML();if(g)km.insertAdjacentHTML('beforebegin',g);}
    if(km&&!app.querySelector('.kvm')){const s3=[...km.querySelectorAll('*')].find(e=>e.children.length<=4&&/^\s*3\s*番付ごとに決める/.test(e.textContent||''));if(s3)s3.insertAdjacentHTML('beforebegin',menuHTML());}
    fatFix(app);}}}catch(e){console.error(e);}return x;};
 document.head.insertAdjacentHTML('beforeend','<style>.kvg summary,.kvm summary{cursor:pointer;list-style:none;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}.kvg summary b,.kvm summary b{font-size:16px;color:#e7b94a}.kvg .sub,.kvm .sub{font-size:12px;opacity:.7}'+
  '.kvtw{overflow-x:auto}.kvg table{width:100%;border-collapse:collapse;font-size:14px;margin-top:6px}.kvg td,.kvg th{padding:5px 8px;border-bottom:1px solid rgba(255,255,255,.07);text-align:left;white-space:nowrap}.kvg th{font-weight:400;font-size:12px;opacity:.65}.kvg .nm{cursor:pointer}.kvg small{opacity:.6}.kvg .mn{font-size:13px}.kvg .up{color:#f2d27a;font-weight:700}.kvg .mu{opacity:.45}.kvg .dn{color:#e07a6a;font-weight:700}.kvn{font-size:12px;opacity:.75;margin-top:6px}'+
  '.kvgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:8px;margin-top:8px}.kvc{border:1px solid rgba(201,162,74,.3);border-radius:8px;padding:7px 9px}.kvc.on{border-color:#3d6ea8;box-shadow:0 0 0 2px rgba(61,110,168,.35)}.kvc b{display:block;font-size:14px;margin-bottom:3px}'+
  '.kvbr{display:flex;align-items:center;gap:6px;margin:2px 0}.kvbr>span:first-child{width:44px;font-size:12px;opacity:.8}.kvbx{display:inline-flex;gap:2px}.kvbx i{width:17px;height:9px;border-radius:2px;background:rgba(255,255,255,.1);display:inline-block}'+
  '.kvch small{display:inline-flex;align-items:center}.kvfb{display:inline-block;width:46px;height:7px;border-radius:4px;background:rgba(255,255,255,.12);position:relative;margin:0 4px;vertical-align:middle;overflow:hidden}.kvfb i{position:absolute;left:0;top:0;bottom:0;border-radius:4px}.kvfb i.g{background:#7fd18b}.kvfb i.y{background:#e0c060}.kvfb i.r{background:#e07a6a}.kvf{font-style:normal;font-size:11px}.kvf.g{color:#7fd18b}.kvf.y{color:#e0c060}.kvf.r{color:#e07a6a;font-weight:700}'+
  '.kvw{background:rgba(160,72,58,.22);border:1px solid #a0483a;color:#f0b0a0;border-radius:8px;padding:7px 10px;font-size:13px;margin-top:8px;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}</style>');
})();
