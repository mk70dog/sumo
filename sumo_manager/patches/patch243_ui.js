/* v240:場内・掲示板・その場で再生・注目選手・本場所タブ・字体のおぎない・おすすめの印 */
(function(){
const XW=315,YH=268;
/* ---------- ① 場内 ---------- */
function crowd2(){let sd=11;const r=()=>{sd=(sd*1103515245+12345)>>>0;return (sd>>>8)/16777216;};
 const C=['#2b2420','#3a2d22','#1d1d1d','#4a3a2a','#6b5a4a','#8a8a8a','#2b2420','#1d1d1d'],B=['#3a4a6a','#6a3a3a','#4a5a3a','#5a4a6a','#7a6a4a','#2d4d7a','#b5361f','#ddd','#c9a24a','#e9e2d0','#4a6a6a'];
 let h='';const Gs=16.5;for(let y=-YH+8;y<=YH-8;y+=Gs)for(let x=-XW+5;x<=XW-5;x+=Gs){const jx=x+(r()-.5)*3,jy=y+(r()-.5)*3;
  if(Math.abs(jx)<232&&Math.abs(jy)<222)continue;if(Math.abs(jx)>XW-9||Math.abs(jy)>YH-9)continue;if(Math.abs(jx)>236&&Math.abs(jx)<300&&jx*jy>0&&Math.abs(jy)>35&&Math.abs(jy)<175)continue;
  h+='<g class="fan" transform="translate('+jx.toFixed(1)+','+jy.toFixed(1)+')"><g style="animation-delay:-'+(r()*.6).toFixed(2)+'s"><circle r="8.8" fill="'+B[Math.floor(r()*B.length)]+'" cy="3"/><circle r="6" fill="'+C[Math.floor(r()*C.length)]+'" cy="-2"/></g></g>';}
 return '<g class="crowd">'+h+'</g>';}
function seat(x,y,rot,body,hak){return '<g transform="translate('+x+','+y+') rotate('+rot+') scale(1.6)"><rect x="-11" y="-11" width="22" height="22" rx="3" fill="#6a2f7a"/><rect x="-9" y="-11" width="18" height="8" rx="3" fill="'+hak+'"/><ellipse cx="0" cy="1" rx="11" ry="6.5" fill="'+body+'"/><path d="M-3,-4 L0,0 L3,-4" fill="none" stroke="#eee" stroke-width="1.3"/><circle cy="2" r="4.8" fill="#2a2018"/></g>';}
function desk(x,y,w,rot){return '<g transform="rotate('+rot+','+x+','+y+')"><rect x="'+(x-w/2)+'" y="'+(y-10)+'" width="'+w+'" height="20" rx="2" fill="#5a3a22" stroke="#2a1a10"/><rect x="'+(x-9)+'" y="'+(y-8)+'" width="18" height="10" fill="#9fc6e8" stroke="#222"/>'+[-1,1].map(s=>'<ellipse cx="'+(x+s*w/4)+'" cy="'+(y+19)+'" rx="11" ry="7" fill="#2f3b4f"/><circle cx="'+(x+s*w/4)+'" cy="'+(y+17)+'" r="6" fill="#2a2018"/>').join('')+'</g>';}
function plate(x,y,t){const w=19+12,h=19+12;return '<g><rect x="'+(x-w/2)+'" y="'+(y-h/2)+'" width="'+w+'" height="'+h+'" rx="2" fill="#efe2c2" stroke="#7a1f1f" stroke-width="2.2"/><rect x="'+(x-w/2+3)+'" y="'+(y-h/2+3)+'" width="'+(w-6)+'" height="'+(h-6)+'" fill="none" stroke="#7a1f1f" stroke-width=".8"/><text x="'+x+'" y="'+(y+1)+'" text-anchor="middle" dominant-baseline="central" font-size="22" fill="#1d1a16" style="font-family:Dela,sans-serif!important;font-weight:400!important">'+t+'</text></g>';}
let OFF=null;function officials(){if(OFF)return OFF;const J='#151515',JH='#7a7a7a',Y='#3d5a8a',YH2='#c8b07a';
 OFF='<g class="ofc"><path d="M-232,-222H232V222H-232Z M-165,-165V165H165V-165Z" fill="#3b2a20" fill-rule="evenodd"/>'+
  /* 審判:正面=審判長、東西に 1 人ずつ、向正面に 2 人(東寄りは時計係) */
  seat(0,192,0,J,JH)+seat(-198,35,90,J,JH)+seat(198,-35,-90,J,JH)+seat(-45,-192,180,J,JH)+seat(45,-192,180,J,JH)+
  /* 呼出(位置は推定) */
  seat(-198,-100,90,Y,YH2)+seat(198,100,-90,Y,YH2)+
  /* 放送席(両サイド、推定) */
  desk(258,105,110,-90)+desk(-258,-105,80,90)+plate(-212,0,'東')+plate(212,0,'西')+'</g>';return OFF;}
const TXT=['<text y="205" text-anchor="middle" font-size="12" fill="#fff8ea" stroke="#3a2a1a" stroke-width="3" paint-order="stroke">正面</text>','<text y="-197" text-anchor="middle" font-size="12" fill="#fff8ea" stroke="#3a2a1a" stroke-width="3" paint-order="stroke">向正面</text>','<text x="-210" y="4" font-size="12" fill="#fff8ea" stroke="#3a2a1a" stroke-width="3" paint-order="stroke">東</text>','<text x="186" y="4" font-size="12" fill="#fff8ea" stroke="#3a2a1a" stroke-width="3" paint-order="stroke">西</text>'];
let CR0=null,CR2=null;
const sv0=dhSVG;dhSVG=function(){let h=sv0.apply(this,arguments);try{
 h=h.replace('viewBox="-215 -215 430 430"','viewBox="-'+XW+' -'+YH+' '+(XW*2)+' '+(YH*2)+'"').replace(/<rect x="-215" y="-215" width="430" height="430"/,'<rect x="-'+XW+'" y="-'+YH+'" width="'+(XW*2)+'" height="'+(YH*2)+'"');
 CR0=CR0||dhCrowd();CR2=CR2||crowd2();const i=h.indexOf(CR0);if(i>=0)h=h.slice(0,i)+CR2+officials()+h.slice(i+CR0.length);
 TXT.forEach(t=>{h=h.replace(t,'');});}catch(e){console.error(e);}return h;};
window.dhSVG=dhSVG;
/* ---------- ⑤ 土俵を真ん中に ---------- */
const hh0=dhHTML;dhHTML=function(){return hh0.apply(this,arguments).replace('<div class="dhbox">','<div class="dhbox ctr">');};window.dhHTML=dhHTML;
/* ---------- ④ 勝敗掲示板 ---------- */
function bB(){if(G&&G.B&&G.B.rec)return G.B;if(G&&G.lastB&&G.lastB.rec)return {day:15,rec:G.lastB.rec};return null;}
const sideOf=r=>r.side||(/^西/.test(r.rk||'')?'西':'東');
function upTo(B,id,dd){const c=B.rec[id];let w=0,l=0;if(!c)return [0,0];for(let i=0;i<dd;i++){const x=c.res[i];if(!x)continue;if(x.r==='○'||x.r==='□')w++;else if(x.r==='●'||x.r==='■')l++;else if(x.r==='や')l++;}return [w,l];}
function fzOn(){try{return localStorage.getItem('sumoFz')!=='0';}catch(e){return true;}}
function bdInner(b,end,width){const B=bB();if(!B||!b)return '';const day=b.day||B.day;const W0=G.R[b.w],L0=G.R[b.l];if(!W0||!L0)return '';const d=Math.min(W0.d,L0.d);if(d>1&&W0.d>1)return '';
 const ids=divIds(d).slice().sort((a,c)=>G.R[a].pos-G.R[c].pos);const seen={};const bo=[];
 const hide=new Set();if(fzOn()&&B.day===day){(UI.dhO||[]).concat(UI.dhT||[]).forEach(x=>{if(x&&typeof fzK==='function'&&!(UI.seenB&&UI.seenB[fzK(x)])){hide.add(x.w+'-'+x.l);}});}
 ids.forEach(id=>{if(seen[id])return;const c=B.rec[id];const x=c&&c.res[day-1];if(!x||x.r==='や'||x.o==null)return;const o=x.o;seen[id]=seen[o]=1;const r=G.R[id],q=G.R[o];if(!q)return;
  let e=r,w=q;if(sideOf(r)===sideOf(q)){if(q.pos<r.pos){e=q;w=r;}}else if(sideOf(r)!=='東'){e=q;w=r;}
  const ex=B.rec[e.id].res[day-1];const ew=ex.r==='○'||ex.r==='□';const wid=ew?e.id:w.id,lid=ew?w.id:e.id;
  const cur=(wid===b.w&&lid===b.l);bo.push({e,w,ew,k:ex.k,top:Math.min(r.pos,q.pos),cur,hid:!cur&&hide.has(wid+'-'+lid)});});
 bo.sort((a,c)=>c.top-a.top);const ci=bo.findIndex(x=>x.cur);if(ci<0)return '';
 const N=Math.max(5,Math.floor(((width||600)-80)/50));const lo=Math.max(0,Math.min(ci-Math.floor(N/2),bo.length-N));const S=bo.slice(lo,lo+N);
 const nm=(r,win,show)=>{const L=[...r.n].length;return '<div class="nm'+(show&&win?' w':'')+(r.h===ME()?' me':'')+(L>=5?' l5':L>=4?' l4':'')+'">'+esc(r.n)+'</div>';};
 const rc=(r,x)=>{const done=(!x.cur||end)&&!x.hid;const t=upTo(B,r.id,done?day:day-1);const half=Math.floor(((B.rec[r.id]||{}).nb||15)/2)+1;return '<div class="rec'+(t[0]>=half?' kk':'')+'">'+t[0]+'-'+t[1]+'</div>';};
 const col=x=>{const show=(!x.cur||end)&&!x.hid;return '<div class="col'+(x.cur?' cur':'')+'">'+rc(x.w,x)+nm(x.w,!x.ew,show)+'<div class="km">'+(show?esc(x.k||''):(x.cur?'<span class="now">取組中</span>':''))+'</div>'+nm(x.e,x.ew,show)+rc(x.e,x)+'</div>';};
 return '<div class="hsb dbb"><div class="lab"><span class="ew">西</span><span class="dv">'+DN[d]+'</span><span class="ew">東</span></div><div class="cols">'+S.map(col).join('')+'</div></div>';}
const BT={};
function bdFill(id,b,end){const el=document.getElementById(id+'bd');if(!el)return;el.innerHTML=bdInner(b,end,el.clientWidth||600);}
const dr=dhRun;dhRun=function(id,b){const r=dr.apply(this,arguments);try{if(document.getElementById(id+'bd')){bdFill(id,b,false);clearTimeout(BT[id]);BT[id]=setTimeout(()=>bdFill(id,b,true),(b&&b.mono)?9200:5400);}}catch(e){console.error(e);}return r;};window.dhRun=dhRun;
/* ---------- ⑥ その場で再生 ---------- */
window._dhx=window._dhx||{};let DX=0;
window.dhxClose=function(id){const x=document.getElementById(id+'x');if(!x)return;const c=x.closest('.r1');x.remove();if(c)c.classList.remove('dhopen');};
const op=dhOpen;dhOpen=function(src,i){try{const ev=window.event;const card=ev&&ev.target&&ev.target.closest?ev.target.closest('.r1'):null;const b=src==='o'?(UI.dhO||[])[i]:(UI.dhT||[])[i];
  if(card&&b){const old=card.querySelector('.dhx');if(old){old.remove();}
   const id='dhx'+(++DX);window._dhx[id]=b;card.classList.add('dhopen');
   card.insertAdjacentHTML('afterbegin','<div class="dhx" id="'+id+'x"><div id="'+id+'bd" class="hsw dbd"></div>'+dhHTML(id,b,1)+'<div class="row dhxb"><button class="btn sm" onclick="dhRun(\''+id+'\',window._dhx[\''+id+'\'])">もう一度見る</button><button class="btn sm" onclick="dhxClose(\''+id+'\')">閉じる</button></div></div>');
   setTimeout(()=>{try{dhRun(id,b);const x=document.getElementById(id+'x');if(x)x.scrollIntoView({behavior:'smooth',block:'start'});}catch(e){console.error(e);}},60);return;}}catch(e){console.error(e);}
 const r=op.apply(this,arguments);try{const bx=document.querySelector('#mbox .dhbox');if(bx&&!document.getElementById('dhmbd'))bx.insertAdjacentHTML('beforebegin','<div id="dhmbd" class="hsw dbd"></div>');}catch(e){}return r;};window.dhOpen=dhOpen;
/* ---------- ⑧ 注目選手・⑬ 本場所タブ ---------- */
const SEC=[['res','今日の結果'],['nx','明日の取組'],['hs','取組板・星取表'],['st','部屋の星取表'],['yu','優勝争い'],['sug','過ごし方']];
window.bsGo=function(k){UI.bsec=k;document.querySelectorAll('[data-bs]').forEach(e=>{e.style.display=e.dataset.bs===k?'':'none';});document.querySelectorAll('.bsbar b').forEach(e=>e.classList.toggle('on',e.dataset.k===k));
 const bar=document.querySelector('.bsbar');if(bar){const p=bar.closest('.pvb');if(p&&p.scrollTop>bar.offsetTop)p.scrollTop=bar.offsetTop;}};
function dots(c,day,show){let h='';for(let i=0;i<15;i++){const y=c.res[i];if(i>=c.nb&&!y)continue;const cl=!y?'n':(y.r==='○'||y.r==='□')?'o':y.r==='や'?'y':'x';const t='<i class="'+cl+'"></i>';h+=(i===day-1&&!show)?'<span class="rsv">'+t+'</span><span class="fz"><i class="n"></i></span>':t;}return '<span class="dots">'+h+'</span>';}
function oshiCards(P){const B=G.B;if(!B||!B.day)return;const ids=(typeof oshiIds==='function'?oshiIds():[]).filter(id=>G.R[id]&&G.R[id].h===ME());if(!ids.length)return;
 const grid=P.querySelector('.rgrid');if(!grid)return;const cards=[...grid.querySelectorAll(':scope > .r1')];const dO=UI.dhO||[];const rm=[];let h='';
 ids.forEach(id=>{const r=G.R[id];const ix=dO.findIndex(b=>b&&(b.w===id||b.l===id));const c=B.rec[id];if(!c)return;const pic=typeof piOfR==='function'?piOfR(r):null;
  const face='<div class="osh">'+(pic?'<img src="'+pic+'" alt="">':'')+'<div><b class="n">'+esc(r.n)+'</b><div class="mute">'+esc(r.rkS||'')+'</div></div>';
  if(ix<0){h+='<div class="osc nb"><div class="ost2">★ 注目</div>'+face+'<span class="big y">'+(c.ky?'休場':'取組なし')+'</span></div><div class="osr"><b>'+c.w+'勝'+c.l+'敗</b>'+dots(c,B.day,true)+'</div></div>';return;}
  const b=dO[ix];const o=G.R[b.w===id?b.l:b.w];const win=b.w===id;if(cards[ix])rm.push(cards[ix]);
  const fc=typeof fzC==='function'?fzC(b):'',fk=typeof fzK==='function'?fzK(b):'';
  h+='<div class="r1 osc'+fc+'" data-k="'+fk+'"><div class="ost2">★ 注目</div>'+face+'<span class="rsv"><span class="big '+(win?'w':'l')+'">'+(b.fus?(win?'不戦勝':'不戦敗'):(win?'勝ち':'負け'))+'</span></span><span class="fz"><span class="big y">取組</span></span></div>'+
   '<div class="osk"><span class="rsv">'+(win?esc(b.k)+'で '+esc(o.n)+' に':esc(o.n)+' の'+esc(b.k)+'に')+'</span><span class="fz">対 '+esc(o.n)+'</span> <span class="mute">('+esc(o.rkS||'')+')</span></div>'+
   '<div class="osr"><span class="rsv"><b>'+c.w+'勝'+c.l+'敗</b></span>'+dots(c,B.day,!fc)+'</div>'+(b.fus?'':'<button class="dhbtn" onclick="dhOpen(\'o\','+ix+')">▶ 土俵で見る</button>')+(fc?'<button class="fz fzbtn" onclick="fzShow(\''+fk+'\')">結果だけ見る</button>':'')+'</div>';});
 rm.forEach(e=>e.remove());if(!h)return;grid.insertAdjacentHTML('beforebegin','<div class="osw">'+h+'</div>'+(grid.children.length?'<div class="mute osl">部屋のほかの力士</div>':''));}
function nxCompact(P){const own2=new Map();own().forEach(r=>own2.set(r.n,r));P.querySelectorAll('.nx').forEach(x=>{if(!x.querySelector('.nxm'))return;const nm=x.querySelector('.nxm .nm');const r=nm?own2.get(nm.textContent):null;
 const open=x.classList.contains('os')||(r&&r.d<=1);if(!open)x.classList.add('cl');x.querySelector('.nxm').insertAdjacentHTML('beforeend','<button class="nxtg" onclick="this.closest(\'.nx\').classList.toggle(\'cl\')"><span class="o">作戦 ▲</span><span class="c">作戦 ▼</span></button>');});}
const bh=bashoHTML;bashoHTML=function(){let h=bh.apply(this,arguments);try{
 const d=document.createElement('div');d.innerHTML=h;const kids=[...d.children];const t2=e=>{const x=e.querySelector&&e.querySelector(':scope > h2');return x?x.textContent:'';};
 const resP=kids.find(e=>/^(\d+日目|千秋楽)の結果/.test(t2(e)));if(resP)oshiCards(resP);
 const map={res:resP,sug:kids.find(e=>/^場所中の過ごし方/.test(t2(e))),hs:kids.find(e=>e.id==='hsP'),nx:kids.find(e=>/^\d+日目の取組/.test(t2(e))),top:kids.find(e=>/^幕内上位の取組/.test(t2(e))),st:kids.find(e=>/^部屋の星取表/.test(t2(e))),yu:kids.find(e=>e.classList&&e.classList.contains('grid2'))};
 if(map.nx)nxCompact(map.nx);
 const have=SEC.filter(x=>map[x[0]]);if(have.length<2||!kids.length)return d.innerHTML;
 const B=bB();const day=B?B.day:0;if(UI.bsD!==day+'/'+G.bnum){UI.bsD=day+'/'+G.bnum;UI.bsec=map.res?'res':'nx';}if(!map[UI.bsec])UI.bsec=have[0][0];
 const cnt={res:resP?resP.querySelectorAll('.r1').length+'番':'',nx:map.nx?map.nx.querySelectorAll('.nx').length+'番':'',st:own().length+'人'};
 Object.keys(map).forEach(k=>{const e=map[k];if(!e)return;const kk=k==='top'?'nx':k;e.setAttribute('data-bs',kk);if(kk!==UI.bsec)e.style.display='none';});
 const head=kids[0];head.insertAdjacentHTML('afterend','<div class="bsbar"><div class="bsw">'+have.map(x=>'<b data-k="'+x[0]+'" class="'+(x[0]===UI.bsec?'on':'')+'" onclick="bsGo(\''+x[0]+'\')">'+x[1]+(cnt[x[0]]?'<small>'+cnt[x[0]]+'</small>':'')+'</b>').join('')+'</div></div>');
 return d.innerHTML;}catch(e){console.error(e);return h;}};
/* ---------- ⑫ 稽古のおすすめ ---------- */
const KPN={go:'しっかり鍛える',std:'ふつう',fin:'仕上げ',rest:'休ませる'};
function snapK(){try{return ownAll().map(r=>r.id+':'+r.menu+r.it+r.pm).join('|');}catch(e){return '';}}
function toast(t){let e=document.getElementById('tst');if(!e){e=document.createElement('div');e.id='tst';document.body.appendChild(e);}e.textContent=t;e.classList.remove('on');void e.offsetWidth;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),2600);}
function kpDeco(){try{const K=G&&G.kpre;document.querySelectorAll('.kpre button[onclick*="ktPre"]').forEach(btn=>{const m=/ktPre\('(\w+)'\)/.exec(btn.getAttribute('onclick')||'');if(!m)return;btn.classList.remove('kon','kpart');const q=btn.querySelector('.kpt');if(q)q.remove();
  if(K&&K.p===m[1]){const same=K.s===snapK();btn.classList.add(same?'kon':'kpart');btn.insertAdjacentHTML('afterbegin','<span class="kpt">'+(same?'✓ いまの稽古':'一部変更')+'</span>');}});}catch(e){}}
if(typeof ktPre==='function'){const kp=ktPre;ktPre=function(p){const r=kp.apply(this,arguments);try{G.kpre={p:p,s:snapK()};save();kpDeco();toast('「'+(KPN[p]||p)+'」を部屋の全員に当てました');}catch(e){}return r;};window.ktPre=ktPre;}
/* ---------- ⑪ 字体に入っていない字 ---------- */
const GF={};let gcv=null;const OURS=new Set(['Dela','YSk','SMin','ZMG']);
function hasG(fam,ch){const k=fam+'|'+ch;if(GF[k]!=null)return GF[k];if(!gcv){gcv=document.createElement('canvas');gcv.width=gcv.height=48;}const x=gcv.getContext('2d',{willReadFrequently:true});
 const draw=f=>{x.clearRect(0,0,48,48);x.font='40px '+f;x.textBaseline='top';x.fillStyle='#000';x.fillText(ch,2,2);return x.getImageData(0,0,48,48).data;};
 /* その字体で描いた形が、代わりの字体(serif)と同じなら、その字は字体に入っていない */
 const sum=d=>{let t=0;for(let i=3;i<d.length;i+=4)t+=d[i];return t;};const a=sum(draw('"'+fam+'",serif')),b=sum(draw('serif'));
 /* 形のちがい(インクの量)が 5% 未満なら同じ=入っていない */const has=Math.abs(a-b)>Math.max(a,b)*.05;GF[k]=has;return has;}
function famOf(e){return getComputedStyle(e).fontFamily.split(',')[0].replace(/["']/g,'').trim();}
let gfBusy=false,gfT=null;
function gfRun(){if(gfBusy)return;gfBusy=true;try{document.querySelectorAll('.fuda,.nm,.hsb .nm,.hsn .nmc b').forEach(e=>{if(e.closest('svg'))return;const tx=e.textContent;if(e.dataset.gf===tx)return;const fam=famOf(e);if(!OURS.has(fam)){e.dataset.gf=tx;return;}
  const W=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);const L=[];while(W.nextNode())L.push(W.currentNode);
  L.forEach(n=>{if(n.parentElement&&n.parentElement.classList.contains('gfb'))return;const s=n.nodeValue;if(!/[㐀-鿿豈-﫿]/.test(s))return;let out='',hit=false;
   for(const ch of s){if(/[㐀-鿿豈-﫿]/.test(ch)&&!hasG(fam,ch)){out+='<span class="gfb gf-'+(fam==='YSk'||fam==='SMin'?'m':'g')+'">'+ch+'</span>';hit=true;}else out+=ch.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));}
   if(hit){const sp=document.createElement('span');sp.innerHTML=out;n.replaceWith(...sp.childNodes);}});
  e.dataset.gf=e.textContent;});}catch(e){console.error(e);}gfBusy=false;}
function gfSoon(){clearTimeout(gfT);gfT=setTimeout(gfRun,80);}
try{const go=()=>{gfSoon();new MutationObserver(()=>{if(!gfBusy)gfSoon();}).observe(document.body,{childList:true,subtree:true});};
 if(document.fonts&&document.fonts.load)Promise.all(['Dela','YSk'].map(f=>document.fonts.load('40px "'+f+'"','相撲'))).then(go,go);else go();}catch(e){}
/* ---------- render のあと ---------- */
const rn=render;render=function(){const x=rn.apply(this,arguments);try{kpDeco();}catch(e){}return x;};
/* ---------- 見た目 ---------- */
document.head.insertAdjacentHTML('beforeend','<style>'+
 '.dhbox.ctr{display:flex!important;flex-direction:column;align-items:center;gap:6px}.dhbox.ctr>div:first-child{width:min(680px,100%,calc((100vh - 330px)*1.175));min-width:260px}.dhbox.ctr ol.dhph{width:min(680px,100%);max-height:8em;overflow:auto;padding-left:22px}'+
 '#mbox h2:has(+ #dhmbd),#mbox h2:has(+ .dhbox){text-align:center}'+
 '.dbd{width:100%;margin:0 0 6px}.dbd:empty{display:none}.hsb.dbb{background:linear-gradient(#2a1d14,#120c08)!important;padding:8px}.dbb .cols{overflow:hidden}.dbb .col{flex:0 0 44px}.dbb .nm{height:104px;font-size:19px}.dbb .km{height:62px;font-size:11px}.dbb .col.cur{outline:3px solid #ffd700;outline-offset:2px;border-radius:3px}.dbb .km .now{color:#c0392b;font-weight:800}'+
 '.hsb .lab .dv,.hsb .lab .ew,.hsb .rec{font-family:Dela,sans-serif!important;font-weight:400!important}.hsb .rec{font-size:14px!important}.hsb .lab .dv{font-size:28px!important}.hsb .lab .ew{font-size:20px!important}'+
 '.r1.dhopen{grid-column:1/-1}.dhx{margin:0 0 8px;padding:8px;border-radius:10px;background:rgba(0,0,0,.04)}.dhxb{justify-content:center;margin-top:6px}'+
 '.osw{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:8px 0 6px}.osc{border:2px solid #c9a24a!important;border-radius:10px;padding:12px 10px 10px!important;background:rgba(201,162,74,.08);position:relative}.ost2{position:absolute;top:-10px;left:10px;background:#c9a24a;color:#111;font-size:11px;font-weight:800;padding:1px 8px;border-radius:9px}'+
 '.osh{display:flex;gap:8px;align-items:center}.osh img{width:48px;height:48px;border-radius:50%;object-fit:cover;object-position:top}.osh .n{font-size:20px}.osh .big{margin-left:auto}.big{display:inline-block;font-size:19px;font-weight:900;padding:4px 12px;border-radius:6px;color:#fff;margin-left:auto}.big.w{background:#c0392b}.big.l{background:#3d5a80}.big.y{background:#777}.osh>span{margin-left:auto}'+
 '.osk{margin:6px 0;font-size:14px}.osr{display:flex;align-items:center;gap:8px;margin-bottom:6px;flex-wrap:wrap}.dots{display:inline-flex;gap:3px}.dots i{width:10px;height:10px;border-radius:50%;border:1px solid #888;display:inline-block}.dots i.o{background:#fff;border-color:#c9a24a}.dots i.x{background:#222}.dots i.y{background:#888}.dots i.n{opacity:.3}.osl{font-size:12px;margin:4px 0}'+
 '.bsbar{position:sticky;top:0;z-index:6;padding:6px 0;margin:-4px 0 8px;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}.bsw{display:flex;gap:6px;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none}.bsw b{flex:0 0 auto;padding:7px 14px;border-radius:18px;border:1px solid rgba(201,162,74,.6);font-size:14px;color:var(--sumi,#2b2118);background:var(--paper,#fff);cursor:pointer;white-space:nowrap}.bsw b small{margin-left:5px;font-size:11px;opacity:.75}.bsw b.on{background:#7a1f1f;color:#fff;border-color:#7a1f1f}'+
 '.nxm .nxtg{grid-column:1/-1;justify-self:end}.nxtg{margin-left:auto;font-size:12px;padding:3px 10px;border-radius:12px;border:1px solid #c9a24a;background:none;color:#b8860b;cursor:pointer;align-self:center}.nxtg .c{display:none}.nx.cl .nxtg .o{display:none}.nx.cl .nxtg .c{display:inline}.nx.cl>*:not(.nxm){display:none!important}.nx.cl{padding-top:6px;padding-bottom:6px}'+
 '.kpre button.kon{outline:3px solid #c9a24a;background:rgba(201,162,74,.18)!important}.kpre button.kpart{outline:2px dashed #c9a24a}.kpt{display:block;font-size:11px;font-weight:800;color:#b8860b;margin-bottom:2px}'+
 '#tst{position:fixed;left:50%;bottom:28px;transform:translate(-50%,20px);background:rgba(20,15,10,.92);color:#fff;padding:10px 18px;border-radius:20px;font-size:14px;z-index:99;opacity:0;pointer-events:none;transition:all .25s}#tst.on{opacity:1;transform:translate(-50%,0)}'+
 '.gfb.gf-g{font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif!important;font-weight:900!important;-webkit-text-stroke:.05em currentColor}.gfb.gf-m{font-family:"Hiragino Mincho ProN","Yu Mincho","Noto Serif JP",serif!important;font-weight:700!important;-webkit-text-stroke:.03em currentColor}'+
 '</style>');
})();
