/* v381 新弟子に会いに行く:回数の決まり・名札掛け・稽古が手薄の帯(ダルマさん「実施」12-04) */
(function(){
const LIM={oy:2,co:2,sc:3};
const far=p=>!!(p&&p.r&&(p.r.fr||/北海道|沖縄/.test(p.r.home||'')));/* v316 の isFar と同じ(遠方=海外・北海道・沖縄) */window.vqFar=far;
function who(k){if(k==='oy'||k==null)return {t:'oy',n:'親方'};const s=(G.staff||[]).find(x=>String(x.sid)===String(k));return s?{t:s.role,n:s.role==='co'?s.n.replace(/^元・/,'')+'親方':s.n,s:s}:{t:'oy',n:'親方'};}
function vq(){const w=vWk();if(!G.vq||G.vq.wk!==w)G.vq={wk:w,c:{},far:{}};return G.vq;}
window.vqLeft=function(k){const W=who(k);const q=vq();return Math.max(0,LIM[W.t]-(q.c[String(k==null?'oy':k)]||0));};
const tp=trackPros;trackPros=function(cid,k){const p=G.pros.find(x=>x.cid===cid);const key=String(k==null?'oy':k);const W=who(key);
 if(p&&p.lastV!==vWk()&&G.money>=3){const isF=far(p);const need=isF?2:1;const left=vqLeft(key);
  if(left<need)return W.n+'は今週もう会いに行けません('+(isF?'遠方は 2 回分。':'')+'1 週に '+LIM[W.t]+' 回まで。来週また行けます)。';
  const m=tp.apply(this,arguments);if(p.lastV===vWk()){const q=vq();q.c[key]=(q.c[key]||0)+need;if(isF)q.far[key]=1;p.seenV=1;
   G.tmp.awW=G.tmp.awW||{};(G.tmp.awW[key]=G.tmp.awW[key]||[]).push(p.n+(isF?'(遠方)':''));
   if(W.t==='co')G.tmp.coAway=(G.tmp.coAway||0)+1;
   if(W.t==='sc'){const s=W.s;if(s.awBn!==G.bnum){s.awBn=G.bnum;s.awB=0;}s.awB+=isF?.6:.3;}}
  return m;}
 return tp.apply(this,arguments);};
/* 会いに行く人を選ぶ欄に、残りの回数 */
function selFix(){document.querySelectorAll('select[id^="vis_"]').forEach(sel=>{[...sel.options].forEach(o=>{if(o.dataset.vq)return;o.dataset.vq=1;const l=vqLeft(o.value);o.textContent=o.textContent+'・あと '+l+' 回';if(!l)o.disabled=true;});
  const cid=sel.id.slice(4);const p=G.pros.find(x=>x.cid===cid);const box=sel.parentElement;if(p&&box&&!box.querySelector('.vqfar')&&far(p)&&p.lastV!==vWk())box.insertAdjacentHTML('afterend','<div class="vqfar">遠方:会いに行く人は 2 回分を使います。親方が行くと、今週と来週、部屋を空けます(稽古の伸び −4%)。</div>');});}
/* 名札掛け(部屋タブ) */
function plates(){const L=[];const tw=G.tmp&&G.tmp.awW||{};const oyAway=(G.tmp&&G.tmp.away>0);
 L.push({n:(me().o||'親方').replace(/[((].*$/,''),r:'師匠',out:oyAway,why:oyAway?((tw.oy||[]).length?'新弟子に会いに':'外出'):(G.awayN?'来週 不在':''),soon:!oyAway&&G.awayN});
 (G.staff||[]).filter(s=>s.role==='co').forEach(s=>{const a=(tw[String(s.sid)]||[]).length;L.push({n:s.n.replace(/^元・/,''),r:'部屋付き',out:a>0,why:a?'新弟子に会いに':''});});
 (G.staff||[]).filter(s=>s.role==='sc').forEach(s=>{const a=(tw[String(s.sid)]||[]).length;L.push({n:s.n.split(/\s/)[0],r:'マネージャー',out:a>0,why:a?'新弟子に会いに':''});});
 own().filter(r=>r.d<=1).forEach(r=>{const o=r.inj&&r.inj.s>=2;L.push({n:r.n,r:r.rk.replace(/^[東西]/,'').replace(/[0-9]+$/,''),out:o,why:o?'治療':''});});
 return L;}
window.nfHTML=function(){const L=plates();const loss=Math.round(4*Math.min(3,G.tmp&&G.tmp.away||0)+2*Math.min(3,G.tmp&&G.tmp.coAway||0));
 return '<div class="hbp nfb"><div class="hbk">名札掛け <small>黒=裏返し・不在</small></div><div class="nfl">'+L.map(x=>'<div class="nf'+(x.out?' out':'')+(x.soon?' soon':'')+'" title="'+esc(x.r)+'"><b>'+esc(x.n)+'</b>'+(x.why?'<i>'+esc(x.why)+'</i>':'')+'</div>').join('')+'</div>'+(loss?'<div class="nfw">今週は稽古が手薄:伸び −'+loss+'%</div>':'')+'</div>';};
/* 稽古タブ:手薄の帯 */
function band(){const a=G.tmp&&G.tmp.away||0,c=G.tmp&&G.tmp.coAway||0;const L=[];
 if(a>0)L.push('親方が不在('+((G.tmp.awW&&G.tmp.awW.oy||[]).length?'新弟子に会いに:'+G.tmp.awW.oy.join('・'):'外出')+')→ 全員の稽古の伸び −'+(4*Math.min(3,a))+'%、自分で見る注目選手は 1 人');
 if(c>0)L.push('部屋付き親方 '+c+' 人が新弟子に会いに出ている → 稽古の伸び −'+(2*Math.min(3,c))+'%');
 if(G.awayN>0)L.push('来週も親方は部屋を空けます(遠方など)');
 return L.length?'<div class="tkband">'+L.map(x=>'<div>'+esc(x)+'</div>').join('')+'</div>':'';}
document.head.insertAdjacentHTML('beforeend','<style id="vqcss">.vqfar{font-size:12px;color:#e0a050;margin:2px 0 0}'+
'.nfb .nfl{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}.nf{writing-mode:vertical-rl;background:linear-gradient(#efe2c4,#dcc89e);color:#1d1a16;border:1px solid #8e7347;border-radius:2px;padding:5px 2px;min-height:70px;font:800 13px/1.05 serif;display:flex;align-items:center;gap:3px;box-shadow:0 1px 2px #0008}'+
'.nf i{font:400 9px/1 sans-serif;font-style:normal;color:#5a4a30}.nf.out{background:linear-gradient(#2a2622,#141210);color:#f3ead8;border-color:#000}.nf.out i{color:#c9b28a}.nf.soon{outline:2px dashed #e0a050;outline-offset:1px}'+
'.nfw{margin-top:6px;font-size:12px;color:#ff9a80;font-weight:700}'+
'.tkband{margin:0 0 10px;padding:8px 12px;border-radius:8px;background:rgba(179,38,30,.18);border:1px solid #b3261e;color:#ffd0c0;font-size:14px;font-weight:700}.tkband div+div{margin-top:3px}</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{
 if(UI.view==='scout')selFix();
 if(UI.view==='home'){const r=document.querySelector('.hbright');if(r&&!r.querySelector('.nfb'))r.insertAdjacentHTML('afterbegin',nfHTML());}
 if(UI.view==='keiko'){const km=document.querySelector('#app>.kmain')||document.querySelector('#app>.pn');if(km&&!km.querySelector('.tkband')){const b=band();if(b){const h2=km.querySelector(':scope>h2');h2?h2.insertAdjacentHTML('afterend',b):km.insertAdjacentHTML('afterbegin',b);}}}
}catch(e){console.error(e)}return x;};
})();
