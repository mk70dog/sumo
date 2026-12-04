/* v367 新弟子の札に小さな顔の絵(見本 scr5)、素質は名前の右 */
(function(){const FACE=__FACE__,BODY=__BODY__,META=__META__;
document.head.insertAdjacentHTML('beforeend','<style id="pzcss">.nr.nc .gr{display:none}.nr.nc{align-items:flex-start}.pzf{width:60px;height:60px;border-radius:10px;object-fit:cover;flex:none;border:1px solid #c9a24a88;margin-right:12px;background:#2a241c}'+
'.gk{display:inline-flex;align-items:center;justify-content:center;min-width:26px;height:24px;padding:0 6px;border-radius:6px;font:700 15px/1 serif;margin-left:8px;vertical-align:middle;flex:none}'+
'.gk.gS{background:linear-gradient(#f6d97a,#c99a2e);color:#3a2600}.gk.gA{background:#c9a24a33;color:#f3c64a;border:1px solid #f3c64a}.gk.gB{background:#1e3324;color:#8fd49a;border:1px solid #8fd49a}.gk.gC{background:#22303a;color:#9fc3dc;border:1px solid #9fc3dc}.gk.gD{background:#2a2a2a;color:#bbb;border:1px solid #888}'+
'.mmc h4 .pzf{width:48px;height:48px;margin-right:4px}.mmc h4.pzh{align-items:center}@media (max-width:600px){.pzf{width:52px;height:52px;margin-right:10px}}</style>');
function bOf(r){const b=r.w/Math.pow(r.ht/100,2);if(r.ht<172)return 'kohei';if(b>=48)return 'chokyo';if(b>=42)return 'kyokan';if(b>=37)return 'anko';if(r.ht>=188&&b<33)return 'hoso';if(b>=32)return 'gash';return 'futsu';}
const NB={kohei:['futsu'],futsu:['gash','hoso','kohei'],gash:['futsu','kyokan'],hoso:['futsu'],anko:['kyokan','gash'],kyokan:['anko','chokyo'],chokyo:['kyokan']};
function pzId(p){if(!p||!p.r)return null;const r=p.r;if(r.gp&&FACE[r.gp])return r.gp;const fr=(p.kind==='海外'||r.fr)?1:0;const b=bOf(r);const ks=Object.keys(META);
 const used=new Set();(G.pros||[]).concat((G.mimi||[]).map(m=>m.p),(G.mimiOf||[]).map(m=>m.p),(G.kake||[]).map(k=>k.m&&k.m.p)).forEach(q=>{if(q&&q!==p&&q.r&&q.r.gp)used.add(q.r.gp);});Object.values(G.R).forEach(x=>{if(x&&x.gp&&!x.ret)used.add(x.gp);});
 const fit=L=>L.filter(k=>!used.has(k));let L=fit(ks.filter(k=>META[k][0]===fr&&META[k][1]===b));if(L.length<1)L=fit(ks.filter(k=>META[k][0]===fr&&(NB[b]||[]).indexOf(META[k][1])>=0));if(!L.length)L=fit(ks.filter(k=>META[k][0]===fr));if(!L.length)L=ks.filter(k=>META[k][0]===fr);if(!L.length)L=ks;
 const s=String(p.cid||p.n||'');let h=7;for(let i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))>>>0;r.gp=L[h%L.length];return r.gp;}
window.pzFace=function(p){try{const id=pzId(p);return id?FACE[id]:null;}catch(e){return null;}};
if(typeof window.scPic==='function'){const sp0=window.scPic;window.scPic=function(p){try{const id=pzId(p);if(id&&BODY[id])return BODY[id];}catch(e){}return sp0.apply(this,arguments);};}
function deco(){
 document.querySelectorAll('.nr.nc').forEach(c=>{if(c.querySelector('.pzf'))return;const nm=c.querySelector('.t b');if(!nm)return;const p=(G.pros||[]).find(x=>x.n===nm.textContent);if(!p)return;const src=pzFace(p);if(!src)return;
  c.insertAdjacentHTML('afterbegin','<img class="pzf" src="'+src+'" alt="">');const g=c.querySelector('.gr');if(g){const k=[...g.classList].find(x=>/^g[SABCD]$/.test(x));nm.insertAdjacentHTML('afterend','<span class="gk '+(k||'')+'">'+esc(g.textContent)+'</span>');}});
 document.querySelectorAll('.mmc h4').forEach(h=>{if(h.querySelector('.pzf'))return;const n=(h.childNodes[0]&&h.childNodes[0].textContent||'').trim();const m=(G.mimi||[]).concat(G.mimiOf||[]).find(x=>x.p.n===n);if(!m)return;const src=pzFace(m.p);if(!src)return;
  const yr=[...h.querySelectorAll('.yr')].find(e=>/素質/.test(e.textContent));if(yr){const g=yr.textContent.replace('素質','').trim();yr.remove();const sp=document.createElement('span');sp.className='gk g'+g;sp.textContent=g;h.childNodes[0].after(sp);}
  h.insertAdjacentHTML('afterbegin','<img class="pzf" src="'+src+'" alt="">');h.classList.add('pzh');});}
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI&&UI.view==='scout')deco();}catch(e){}return x;};
})();
