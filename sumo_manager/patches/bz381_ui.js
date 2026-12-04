/* 番付表を本物の番付(紙の番付表)の形に(ダルマさん「番付表をこのスタイルにする」12-04)
   白い紙・黒い太字・縦書き。右半分が東、左半分が西。いちばん外側が上の地位で、真ん中へ向かって下がる。
   真ん中の列に「蒙御免」と場所・日本相撲協会。各力士の列は 上から 地位(続くときは「同」)・出身地・四股名。自分の部屋の力士は朱。押すと力士の札。
   MODE='all'=1 枚にぜんぶ(下の段ほど字が小さい。本物と同じ) / MODE='div'=段ごとのタブで、読める大きさで折り返す */
(function(){const MODE='__MODE__';
document.head.insertAdjacentHTML('beforeend','<style id="bzrcss">'+
'.bzr{background:#f7f3ea;color:#111;border:6px solid #111;outline:2px solid #111;outline-offset:-12px;padding:14px 10px;border-radius:2px;box-shadow:0 0 0 8px #d9c39a,0 8px 24px #000a;margin:6px 4px 14px;font-family:ZMG,"Hiragino Mincho ProN","Yu Mincho",serif}'+
'.bzr .bzb{display:flex;align-items:stretch;border-bottom:2px solid #111;padding:6px 0}.bzr .bzb:last-child{border-bottom:none}'+
'.bzr .bzh{flex:1;display:flex;flex-direction:row-reverse;gap:0;min-width:0}.bzr .bzh.w{flex-direction:row}'+
'.bzr .bzc{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;border-left:1px solid #0002;padding:0 1px;cursor:pointer}.bzr .bzc:hover{background:#c9a24a22}'+
'.bzr .bzk{writing-mode:vertical-rl;font-weight:900;line-height:1;margin-bottom:3px;white-space:nowrap}'+
'.bzr .bzhm{writing-mode:vertical-rl;line-height:1;opacity:.75;margin-bottom:3px;white-space:nowrap}'+
'.bzr .bznm{writing-mode:vertical-rl;font-weight:900;line-height:1.02;white-space:nowrap;letter-spacing:-.02em}'+
'.bzr .bzme .bznm,.bzr .bzme .bzhm{color:#b3261e}.bzr .bzinj .bznm{text-decoration:underline dotted #b3261e}'+
'.bzr .bzmid{width:clamp(44px,6vw,70px);flex:none;border-left:2px solid #111;border-right:2px solid #111;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:4px 0}'+
'.bzr .bzmid b{writing-mode:vertical-rl;font-weight:900;line-height:1}.bzr .bzmid small{writing-mode:vertical-rl;font-size:11px;line-height:1.1;color:#111}.bzr .bzmid b{color:#111}'+
'.bzr .lbl{display:flex;justify-content:space-between;font:700 12px sans-serif;color:#555;margin:0 4px 2px}'+
'.bzr .bzmid.top b{font-size:clamp(20px,3vw,34px)}'+
'.bzr .bzwl{margin-top:3px;color:#666;font-family:sans-serif;white-space:nowrap}'+
'.bzrwrap{overflow-x:auto}.bzrnote{font-size:12px;color:#a8987a;margin:4px 6px}'+
'</style>');
const DN=['幕内','十両','幕下','三段目','序二段','序ノ口'];
const RK=r=>String(r.rkS||r.rk||'').replace(/^[東西]/,'').replace(/[0-9]+$/,'');
function home(r){let h=String(r.home||'');if(r.fr&&!/[県府都道]$/.test(h))return h;return h.replace(/(都|府|県)$/,'').replace(/^北海道$/,'北海道');}
/* v379 成績(本場所中は今場所、ほかは前の場所)を名前の下に小さく */
function wl(r){const c=G.B?G.B.rec[r.id]:null;const lh=r.hist&&r.hist[r.hist.length-1];return c?(c.w+'-'+(c.l+c.ab)):(lh?lh.w+'-'+(lh.l+lh.ab):'');}
function sideOf(r){return /^西/.test(r.rk||'')?'w':'e';}
function col(r,prev,fs){const c=G.B?G.B.rec[r.id]:null;const t=RK(r);const same=prev&&RK(prev)===t;const st=(r.h===ME()?' bzme':'')+(r.inj?' bzinj':'');
 return '<div class="bzc'+st+'" onclick="showR('+r.id+')"><span class="bzk" style="font-size:'+Math.round(fs*.8)+'px">'+(same?'同':esc(t))+'</span><span class="bzhm" style="font-size:'+Math.max(6,Math.round(fs*.42))+'px">'+esc(home(r))+'</span><span class="bznm" style="font-size:'+fs+'px">'+esc(r.n)+'</span>'+(wl(r)?'<span class="bzwl" style="font-size:'+Math.max(9,Math.round(fs*.45))+'px">'+wl(r)+'</span>':'')+'</div>';}
function band(ids,fs,mid){const L=ids.map(i=>G.R[i]).filter(Boolean);const E=L.filter(r=>sideOf(r)==='e'),W=L.filter(r=>sideOf(r)==='w');
 const half=(A)=>A.map((r,i)=>col(r,A[i-1],fs)).join('');
 return '<div class="bzb"><div class="bzh w">'+half(W)+'</div>'+(mid||'<div class="bzmid"></div>')+'<div class="bzh">'+half(E)+'</div></div>';}
function chunk(ids,n){const L=ids.map(i=>G.R[i]).filter(Boolean);const E=L.filter(r=>sideOf(r)==='e').map(r=>r.id),W=L.filter(r=>sideOf(r)==='w').map(r=>r.id);const out=[];for(let i=0;i<Math.max(E.length,W.length);i+=n)out.push(E.slice(i,i+n).concat(W.slice(i,i+n)));return out;}
function midTop(){const b=bname(G.bnum);return '<div class="bzmid top"><b>蒙御免</b><small>'+esc(b)+'</small></div>';}
function midBot(){return '<div class="bzmid"><small>千穐萬歳大々叶</small><b style="font-size:15px">日本相撲協会</b></div>';}
window.banzukeHTML=function(){const W=Math.min(window.innerWidth,1180);const head='<div class="pn"><h2>番付表<span class="sub">'+bname(G.bnum)+'・名前を押すと力士の札。朱は自分の部屋。下の数字は'+(G.B?'今場所':'前の場所')+'の成績</span></h2>';
 if(MODE==='all'){const per=W-140;const fs=n=>Math.max(5,Math.min(26,Math.floor(per/2/Math.max(1,n)*.82)));
  const ids=d=>divIds(d);const half=d=>Math.ceil(ids(d).length/2);
  let h='<div class="bzrwrap"><div class="bzr"><div class="lbl"><span>西</span><span>東</span></div>';
  h+=band(ids(0),fs(half(0)),midTop());
  h+=band(ids(1).concat(ids(2)),fs(half(1)+half(2)));
  h+=band(ids(3),fs(half(3)));h+=band(ids(4),fs(half(4)));h+=band(ids(5),fs(half(5)),midBot());
  return head+h+'</div></div><p class="bzrnote">本物の番付と同じく、下の段ほど字が小さくなります(本物では「虫眼鏡」と呼ばれます)。ピンチで広げて見られます。</p></div>';}
 const d=UI.div||0;const per=Math.max(8,Math.min(22,Math.floor((W-140)/2/30)));const n0=(()=>{const L=divIds(0).map(i=>G.R[i]).filter(Boolean);return Math.max(L.filter(r=>sideOf(r)==='e').length,L.filter(r=>sideOf(r)==='w').length);})();const n=d===0?n0:per;
 let h='<div class="divbtn">'+DN.map((x,i)=>'<button class="'+(i===d?'on':'')+'" onclick="UI.div='+i+';render()">'+x+'<span class="mute" style="font-size:12px;margin-left:3px">'+divIds(i).length+'</span></button>').join('')+'</div>';
 const fs=Math.max(13,Math.min(26,Math.floor((W-140)/2/n*.82)));
 h+='<div class="bzr"><div class="lbl"><span>西</span><span>東</span></div>'+chunk(divIds(d),n).map((g,i)=>band(g,fs,i===0?midTop():undefined)).join('')+'</div>';
 return head+h+'</div>';};
})();
