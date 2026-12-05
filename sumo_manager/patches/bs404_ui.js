/* v401 本場所タブを見やすく(見本 bs404b、ダルマさん「本場所のレイアウトを見やすくわかりやすくする」→ 見本 a・b →「b」12-05)
   「○日目の取組」の 1 行を 1 人 1 枚の札に(関取・幕下・三段目以下の見出し、星取 15 個、成績と勝ち越しの札、明日の相手、新聞 3 紙の予想を「有利・互角・不利」の棒に)。
   行の作りと押したときの動き(新聞の予想・本人の話・作戦が開く .bopen)は今のまま、見た目だけ変える。「幕内上位の取組」の崩れも直す。 */
(function(){
const sc=s=>[...String(s||'')].reduce((t,c)=>t+({'◎':3,'○':2,'▲':1.5,'△':1}[c]||0),0);
function hos(r){const B=G.B,c=B&&B.rec[r.id];if(!c)return '';const nb=c.nb||15;return '<div class="bxh">'+c.res.slice(0,nb).map((x,i)=>x?'<i class="'+(x.r==='○'?'w':x.r==='●'?'l':'k')+'" title="'+esc((x.k||'')+(x.r==='□'?'不戦':''))+'"></i>':'<i class="'+(i===B.day?'n':'')+'"></i>').join('')+'</div>';}
function score(r){const c=G.B&&G.B.rec[r.id];if(!c)return '';const nb=c.nb||15;const h=Math.floor(nb/2)+1;const k=c.w>=h?'<span class="bxk bxkc">勝ち越し</span>':(c.l+c.ab)>=h?'<span class="bxk bxmk">負け越し</span>':'';return '<span class="bxs">'+c.w+'-'+(c.l+c.ab)+'</span>'+k;}
function divOf(r){return r.d<=1?'関取':r.d===2?'幕下':'三段目以下';}
function cards(){const app=document.getElementById('app');if(!app)return;const pn=[...app.querySelectorAll(':scope>.pn')].find(e=>/日目の取組/.test((e.querySelector('h2')||{}).textContent||'')&&e.querySelector('.bl .br'));if(!pn||pn.dataset.bx)return;pn.dataset.bx=1;pn.classList.add('bxp');
 const note=pn.querySelector('.bnote');if(note)note.textContent='札を押すと新聞の予想・本人の話・作戦が開きます。棒は新聞 3 紙(相撲日報・スポーツ角界・週刊土俵裏)の予想をまとめたもの。';
 const bl=pn.querySelector('.bl');let last='';
 [...bl.querySelectorAll(':scope>.br')].forEach(br=>{const sp=br.querySelector('.a>span');if(!sp)return;const nm=sp.textContent.replace('★','').trim();const r=own().find(x=>x.n===nm);if(!r)return;
  const g=divOf(r);if(g!==last){last=g;const n=[...bl.querySelectorAll(':scope>.br')].filter(b=>{const s=b.querySelector('.a>span');const q=s&&own().find(x=>x.n===s.textContent.replace('★','').trim());return q&&divOf(q)===g;}).length;br.insertAdjacentHTML('beforebegin','<div class="bxg">'+g+'<small>'+n+' 人</small></div>');}
  const a=br.querySelector('.a');a.insertAdjacentHTML('afterend','<div class="bxsc">'+score(r)+'</div>'+hos(r));
  const v=br.querySelector('.v');if(v)v.textContent='明日';
  const p=br.querySelector('.p');if(p){const t=p.textContent;const m=t.match(/予想\s*(\S*)\s*対\s*(\S*)/);const A=m?sc(m[1]):0,B2=m?sc(m[2]):0;const pc=A+B2?Math.round(A/(A+B2)*100):50;const lb=pc>=60?'有利':pc<=40?'不利':'互角';
   const tac=(t.split('作戦')[1]||'').trim();p.innerHTML='<div class="bxy"><div class="bar"><i style="width:'+pc+'%"></i></div><em class="'+(pc>=60?'u':pc<=40?'d':'')+'">'+lb+'</em></div><span class="bxt">作戦 '+esc(tac||'おまかせ')+' ▾</span>';}
 });}
document.head.insertAdjacentHTML('beforeend','<style id="bxcss">'+
'.bxp .bl{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:8px;align-items:start}.bxp .bl>.bopen{grid-column:1/-1}'+
'.bxg{grid-column:1/-1;margin:8px 0 0;font-size:14px;font-weight:700;color:#c9a24a;border-bottom:1px solid #3a2f20;padding-bottom:3px}.bxg small{font-weight:400;color:#8a7a5a;margin-left:6px;font-size:12px}'+
'.bxp .bl>.br{display:grid!important;grid-template-columns:auto 1fr auto;grid-template-areas:"a a sc" "h h h" "v c c" "p p p";gap:6px 8px;border:1px solid #3a2f20;border-radius:10px;background:#120e0a;padding:10px 12px;cursor:pointer;min-height:0}'+
'.bxp .bl>.br.os{border-color:#c9a24a}.bxp .br>.a{grid-area:a;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;text-align:left}.bxp .br>.a>span{font:800 20px/1.1 serif}.bxp .br>.a small{font-size:12px;color:#8a7a5a}.bxp .br>.a .fzr{display:none}'+
'.bxp .br>.bxsc{grid-area:sc;text-align:right;white-space:nowrap}.bxs{font:800 17px serif}.bxk{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:8px;font-size:11px;font-weight:700;vertical-align:middle}.bxk.bxkc{background:#b3261e;color:#fff}.bxk.bxmk{background:#333;color:#ccc;font-size:11px}'+
'.bxh{grid-area:h;display:grid;grid-template-columns:repeat(15,1fr);gap:3px;max-width:260px}.bxh i{aspect-ratio:1;border-radius:50%;border:1px solid #5a4a30}.bxh i.w{background:#f3ead8;border-color:#f3ead8}.bxh i.l{background:#000;border-color:#bbb}.bxh i.k{background:#444;border-color:#444}.bxh i.n{border:2px solid #c9a24a}'+
'.bxp .br>.v{grid-area:v;align-self:center;font-size:11px;color:#9cc3f0;border:1px solid #3a4f6a;border-radius:8px;padding:1px 6px;background:none!important;width:auto!important}'+
'.bxp .br>.c{grid-area:c;display:flex;align-items:baseline;gap:6px;flex-wrap:wrap;text-align:left;background:#1a140e;border-radius:8px;padding:4px 8px}.bxp .br>.c>span{font:700 16px serif}.bxp .br>.c small{font-size:11px;color:#8a7a5a}'+
'.bxp .br>.x{display:none}.bxp .br>.p{grid-area:p;display:flex;align-items:center;gap:10px;font-size:12px;white-space:normal}'+
'.bxy{display:flex;align-items:center;gap:6px;flex:1;max-width:200px}.bxy .bar{flex:1;height:8px;border-radius:4px;background:#2a2218;position:relative;overflow:hidden}.bxy .bar i{position:absolute;left:0;top:0;bottom:0;background:#d06a4a}.bxy em{font-style:normal;font-size:12px;color:#cbbd9c}.bxy em.u{color:#f3a080;font-weight:700}.bxy em.d{color:#8a9ab0}'+
'.bxt{display:inline-block;padding:3px 10px;border-radius:12px;border:1px solid #5a4a30;font-size:12px;color:#eadfc8;white-space:nowrap}'+
/* 幕内上位の取組:1 番 1 行 */
'.jor{display:grid!important;grid-template-columns:1fr auto 1fr;align-items:center;gap:8px;padding:6px 4px;border-bottom:1px solid #2a2218}.jor>div:first-child{text-align:right!important}.jor>div:last-child{text-align:left!important;justify-self:start}.jor>div:first-child{justify-self:end}.jor .nm{font:700 16px serif}.jor .sm{font-size:11px;color:#8a7a5a}.jor .mm{display:block;font-size:11px;color:#8a7a5a;white-space:nowrap}.jor .mm b{font-size:14px!important;margin:0 2px 0 1px}.jor .vs{font-size:13px}'+
'@media(max-width:700px){.bxp .bl{grid-template-columns:1fr}.jor .nm{font-size:14px}.jor .sm{display:block}}'+
'</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='basho')cards();}catch(e){console.error(e)}return x;};
})();
