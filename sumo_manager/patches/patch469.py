# v466 部屋タブを短く(見本 M1+N1。ダルマさん「部屋タブが長い」→「部屋の声 名札 様子 まとめられそう」→「実施」)
# ・部屋の声+名札掛け+部屋の様子 → 1 枚の「部屋の人」カード(会話ボタン・数字 1 行・名札・話を聞く名前)。
#   名札を押すと:関取=その力士の詳しい画面、親方・スタッフ=その人の話。
# ・右のカード=注目選手+部屋日誌。
# ・ほかの画面と重なる欄(親方の天秤=記録/力士タブ、目標とライバル=上の今週やること、弟子の様子=力士タブ、下の部屋の様子)は部屋タブでは出さない。
# ・親方の悩みごとをカードのすぐ下へ。悩みごと・会話のボタンを藍色に。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=465;", "const APPV=466;")
rep("const SAVE='sumoManager465',SAVE464", "const SAVE='sumoManager466',SAVE465='sumoManager465',SAVE464")
rep('[SAVE464,SAVE463,SAVE462', '[SAVE465,SAVE464,SAVE463,SAVE462')
rep("<title>It's a Sumo World v465", "<title>It's a Sumo World v466")
JS=r"""<style>/* v466 部屋の人 */
html body #app .hm6g.hm7g{grid-template-columns:1.5fr 1fr}
.hm7p .hm7h{color:#d9b25e;font-weight:700;font-size:14px;border-bottom:1px solid #4a3c26;padding-bottom:6px;margin-bottom:8px}
.hm7p .hm7h small{color:#9c8f78;font-weight:400;font-size:12px;margin-left:8px}
html body #app .hm7p .cvre{display:block;width:100%;margin:0 0 10px;padding:6px 10px;font-size:14px;background:rgb(18,32,58)!important;color:#f6d77a!important;border:1px solid #3f6fb8!important;border-radius:9px;text-align:left;cursor:pointer}
.hm7s{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:14px;color:#e8d9b5;margin:0 0 10px}
.hm7s b{color:#d9b25e;font-weight:400;margin-right:4px}
.hm7x{font-size:12px;color:#b9ab8d;margin:-4px 0 10px;line-height:1.6}.hm7x b{color:#d9b25e;font-weight:400;margin-right:4px}
html body #app .hm7p .nfl{display:flex;flex-wrap:wrap;gap:4px;margin:0 0 10px}
html body #app .hm7p .nf{cursor:pointer}html body #app .hm7p .nf:hover{filter:brightness(1.15)}
html body #app .hm7p .nfw{margin:-4px 0 10px}
html body #app .hm7p .kp{display:flex;flex-wrap:wrap;gap:6px;margin:0}
html body #app .hm7p .kp button{font-size:13px;padding:4px 10px}
html body #app .hbev,html body #app .hbevb{background:rgb(18,32,58)!important;color:#f6d77a!important;border:1px solid #3f6fb8!important;box-shadow:none!important}
html body #app .hbev *{color:#f6d77a!important}
.hm7n{margin-top:12px}
@media (max-width:900px){html body #app .hm6g.hm7g{grid-template-columns:1fr}html body #app .hm6g.hm7g .hm6c:last-child{grid-column:auto}}
</style>
<script>/* v466 部屋タブを短く:部屋の人カード */
(function(){
function nfTap(n,role){const o=own();const r=o.find(x=>x.n===n);if(r&&r.d<=1){showR(r.id);return;}
 const P=koePeople();let i=P.findIndex(p=>String(p.who).replace(/^元・/,'').indexOf(n)>=0||(role==='師匠'&&p.role==='師匠'));
 if(i<0&&role==='マネージャー')i=P.findIndex(p=>p.role==='マネージャー');
 if(i<0&&role==='部屋付き')i=P.findIndex(p=>p.role==='部屋付き親方');
 if(i>=0)koeModal(i);else if(r)showR(r.id);}
window.nfTap=nfTap;
function deshiKoe(){const P=koePeople();openM('<h2>弟子たちの声 <small style="font-size:14px;color:#7a6a55">押すと話が聞けます</small></h2><div class="kp" style="display:flex;flex-wrap:wrap;gap:6px">'+P.map((p,i)=>/弟子/.test(p.role)?'<button onclick="koeModal('+i+')">'+esc(p.who)+' <small>'+esc(p.role)+'</small></button>':'').join('')+'</div><div class="btns"><button class="btn" onclick="closeM()">閉じる</button></div>');}
window.deshiKoe=deshiKoe;
function hm7(){if(UI.view!=='home')return;const g=document.querySelector('.hm6g');if(!g||g.classList.contains('hm7g'))return;
 const q=c=>g.querySelector('.hbp.'+c);const hbv=q('hbv'),nfb=q('nfb'),hby=q('hby'),hbo=q('hbo'),hbdy=q('hbdy');
 if(!hbv&&!nfb)return;
 /* 下の欄:重なるものを隠す */
 let nay=null,g2=null;[...g.parentNode.children].forEach(x=>{if(x===g)return;const h=x.querySelector(':scope>h2, :scope>.pn>h2');const t=h?h.textContent:'';
  if(x.matches('.pn.tkpan,.pn.omp'))x.style.display='none';
  else if(x.matches('.pn')&&/^弟子の様子/.test(t))x.style.display='none';
  else if(x.matches('.grid2')&&/^部屋の様子/.test(t)){g2=x;x.style.display='none';}
  else if(x.matches('.pn')&&/^親方の悩みごと/.test(t))nay=x;});
 const o=own();const sek=o.filter(r=>r.d<=1).length;const co=G.staff.filter(s=>s.role==='co').length;
  const card=document.createElement('div');card.className='hm6c hm7p';
 card.innerHTML='<div class="hm7h">部屋の人<small>札や名前を押すと話が聞けます</small></div>';
 const cv=hbv&&hbv.querySelector('.cvre');if(cv)card.appendChild(cv);
 const st=document.createElement('div');st.className='hm7s';
 st.innerHTML='<span><b>関取</b>'+sek+' 人</span><span><b>弟子</b>'+o.length+' 人</span><span><b>部屋付き親方</b>'+co+' 人</span>';
 card.appendChild(st);
 if(g2){const dl=g2.querySelector('dl.kv');if(dl){const L=[...dl.querySelectorAll('dt')].filter(d=>/^(施設|達成)$/.test(d.textContent.trim())).map(d=>'<div><b>'+esc(d.textContent.trim())+'</b>'+esc((d.nextElementSibling||{}).textContent||'')+'</div>');
  if(L.length){const x=document.createElement('div');x.className='hm7x';x.innerHTML=L.join('');card.appendChild(x);}}}
 if(nfb){const nl=nfb.querySelector('.nfl');if(nl){nl.querySelectorAll('.nf').forEach(f=>{const b=f.querySelector('b');const n=b?b.textContent:'';const r=f.getAttribute('title')||'';f.setAttribute('role','button');f.onclick=()=>nfTap(n,r);});card.appendChild(nl);}
  const w=nfb.querySelector('.nfw');if(w)card.appendChild(w);}
 const kp=hbv&&hbv.querySelector('.kp');if(kp){/* 弟子の声は 1 つのボタンにまとめる */
  const P=koePeople();const di=P.map((x,i)=>/弟子/.test(x.role)?i:-1).filter(i=>i>=0);
  const bs=[...kp.querySelectorAll('button')];bs.forEach(b=>{const sm=b.querySelector('small');if(sm&&/弟子/.test(sm.textContent))b.remove();});
  if(di.length){const b=document.createElement('button');b.innerHTML='弟子たち <small>'+di.length+' 人の声</small>';b.onclick=()=>deshiKoe();kp.appendChild(b);}
  card.appendChild(kp);}
 const right=document.createElement('div');right.className='hm6c';[hbo,hbdy].forEach(e=>e&&right.appendChild(e));
 [...g.querySelectorAll('.hbp')].forEach(e=>{if(e!==hbo&&e!==hbdy&&e!==hbv&&e!==nfb&&e!==hby)right.appendChild(e);});
 g.innerHTML='';g.classList.add('hm7g');g.appendChild(card);if(right.children.length)g.appendChild(right);
 if(nay){nay.classList.add('hm7n');g.after(nay);}
 try{if(typeof cvPlace==='function')cvPlace();}catch(e){}}
window.hm7=hm7;
const R0=window.render;window.render=function(){const x=R0.apply(this,arguments);try{hm7();}catch(e){console.error(e)}return x;};
})();
</script>
</body>"""
rep("</body>",JS)
open(dst,'w',encoding='utf-8').write(s)
