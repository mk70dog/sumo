/* 新弟子タブ:前回見てから新しい候補に印(ダルマさん「新しい候補には マークをつける サンプル」12-04)
   v194 の印は札(v363)より前に付いていたため、名前に「新」がくっついて顔の絵と素質が出ず、「新しい候補」の見出しも空になっていた。
   v194 の新弟子タブの分は止め、ここで札のあとに付ける:新しい候補を先に、見出し「新しい候補」「前からいる候補」で分ける。
   印 MODE:'a'=札の右上に朱の丸「新」 / 'b'=左上に金の帯「NEW」+金のふち / 'c'=名前の前に朱の判子「新」+左に朱の線 */
(function(){const MODE='__MODE__';
document.head.insertAdjacentHTML('beforeend','<style id="nwcss">.nl.ncg>.nwh2{grid-column:1/-1;font:700 15px sans-serif;color:#f3c64a;margin:6px 0 0;padding-bottom:4px;border-bottom:1px dashed #4a3c26}.nl.ncg>.nwh2 small{color:#8a7a5a;font-weight:400;font-size:12px;margin-left:6px}'+
'.nr.nc{position:relative}'+
'.nr.nc.nwa::after{content:"新";position:absolute;top:-8px;right:-6px;width:34px;height:34px;border-radius:50%;background:#b3261e;color:#fff;font:900 18px/34px serif;text-align:center;box-shadow:0 2px 6px #0009;border:2px solid #f3e3c3}'+
'.nr.nc.nwb{border-color:#f3c64a!important;box-shadow:0 0 0 1px #f3c64a,0 0 14px #f3c64a44}.nr.nc.nwb{overflow:hidden}.nr.nc.nwb::before{content:"NEW";position:absolute;top:10px;left:-30px;width:110px;transform:rotate(-40deg);background:linear-gradient(#f6d97a,#c99a2e);color:#3a2600;font:900 12px/20px sans-serif;text-align:center;letter-spacing:.12em;box-shadow:0 2px 4px #0008;z-index:2}'+
'.nr.nc.nwc2{border-left:6px solid #b3261e!important}.nwhk{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border:2px solid #d0342c;border-radius:5px;color:#e04a40;font:900 16px serif;margin-right:6px;transform:rotate(-8deg);flex:none}'+
'.nwbar2{margin:0 0 10px;padding:8px 12px;border:1px solid #b3261e;border-radius:6px;background:rgba(179,51,51,.12);font-size:14px}.nwbar2 b{color:#e06050}</style>');
function mark(){if(!UI||UI.view!=='scout')return;const nl=document.querySelector('.nl.ncg');if(!nl||nl.dataset.nw)return;nl.dataset.nw=1;const S=UI.nwP||new Set();
 const cards=[...nl.querySelectorAll(':scope>.nr.nc')];const isN=c=>{const b=c.querySelector('.t b');const p=b&&(G.pros||[]).find(x=>x.n===b.textContent.trim());return !!(p&&S.has(p.cid));};
 const N=cards.filter(isN),O=cards.filter(c=>!isN(c));if(!N.length)return;
 const take=c=>{const nx=c.nextElementSibling;const L=[c];if(nx&&nx.classList.contains('nopen'))L.push(nx);return L;};
 const hN=document.createElement('div');hN.className='nwh2';hN.innerHTML='新しい候補 '+N.length+' 人<small>前回この画面を見てから見つかった候補</small>';
 const hO=document.createElement('div');hO.className='nwh2';hO.innerHTML='前からいる候補 '+O.length+' 人';
 const NL=N.map(take),OL=O.map(take);nl.appendChild(hN);NL.forEach(L=>L.forEach(e=>nl.appendChild(e)));if(O.length){nl.appendChild(hO);OL.forEach(L=>L.forEach(e=>nl.appendChild(e)));}
 N.forEach(c=>{if(MODE==='a')c.classList.add('nwa');else if(MODE==='b')c.classList.add('nwb');else{c.classList.add('nwc2');const b=c.querySelector('.t b');if(b&&!c.querySelector('.nwhk'))b.insertAdjacentHTML('beforebegin','<span class="nwhk">新</span>');}});
 if(!document.querySelector('.nwbar2'))nl.parentElement.insertBefore(Object.assign(document.createElement('div'),{className:'nwbar2',innerHTML:'前回見てから <b>新しい候補 '+N.length+' 人</b>'}),nl.parentElement.querySelector('.nsbar,.nsf')||nl);}
const R0=render;render=function(){const x=R0.apply(this,arguments);try{mark();}catch(e){console.error(e)}return x;};
})();
