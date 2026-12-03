/* v354 「今週のようす」をコンパクトに(ダルマさん「今週の様子をコンパクトにする」)。
   大きな枠(2 つの箱と説明の段落)を、1 行の帯にする:「今週のようす ● 式秀部屋(親) 関取0・弟子8・1220万円 決めています… ● 高砂部屋(子) … 準備できた [?]」。
   説明は「?」を押すと開く。準備を取り消すボタンは帯の右はしに。相手を待つ欄(相手の参加を待っています)はそのまま。 */
function wkCompact(){const app=document.getElementById('app');if(!app)return;
 const c=[...app.querySelectorAll('.mpc')].find(e=>{const h=e.querySelector('h3');return h&&h.textContent.trim()==='今週のようす';});if(!c||c.classList.contains('wkc'))return;
 const items=[...c.querySelectorAll('.mpp')].map(p=>{const b=p.querySelector('b');const st=p.querySelector('.ok2,.wt2');
  const t=p.cloneNode(true);t.querySelectorAll('b,.ok2,.wt2').forEach(x=>x.remove());const info=t.textContent.replace(/\s+/g,' ').replace(/^ /,'').trim();
  return {n:b?b.textContent:'',info:info,ok:!!(st&&st.classList.contains('ok2')),st:st?st.textContent.replace(/^●\s*/,''):''};});
 const help=[...c.querySelectorAll('p.kaku')].map(p=>p.textContent).join(' ');const btn=c.querySelector('button.btn');
 c.classList.add('wkc');
 c.innerHTML='<div class="wkrow"><b class="wkt">今週のようす</b>'+items.map(x=>'<span class="wki"><i class="wkd '+(x.ok?'ok':'wt')+'"></i><b>'+esc(x.n)+'</b>'+(x.info?'<small>'+esc(x.info)+'</small>':'')+'<em class="'+(x.ok?'ok':'wt')+'">'+esc(x.st)+'</em></span>').join('')+
  '<span class="wkr">'+(btn?'<button class="btn sm" onclick="'+(btn.getAttribute('onclick')||'')+'">'+esc(btn.textContent)+'</button>':'')+'<details class="wkh"><summary>?</summary><div>'+esc(help)+'</div></details></span></div>';}
{const r0=render0;render0=function(){const x=r0.apply(this,arguments);try{wkCompact();}catch(e){}return x;};}
(function(){const st=document.createElement('style');st.textContent=
'.mpc.wkc{padding:6px 10px;margin:6px 0}.wkrow{display:flex;align-items:center;gap:8px 14px;flex-wrap:wrap;font-size:13px}.wkt{font-size:13px;color:#f0c75e}'+
'.wki{display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap}.wki small{color:#b8ab92;font-size:12px}.wkd{width:9px;height:9px;border-radius:50%;display:inline-block}.wkd.ok{background:#4caf50}.wkd.wt{background:#e08a2a}'+
'.wki em{font-style:normal;font-size:12px;font-weight:700}.wki em.ok{color:#6fcf73}.wki em.wt{color:#f0a050}.wkr{margin-left:auto;display:inline-flex;align-items:center;gap:6px}'+
'.wkh{position:relative}.wkh summary{list-style:none;cursor:pointer;width:22px;height:22px;border-radius:50%;border:1px solid #8a7a5a;text-align:center;line-height:20px;font-size:12px;color:#d8c9a8}.wkh summary::-webkit-details-marker{display:none}'+
'.wkh[open] div{position:absolute;right:0;top:26px;z-index:30;width:min(360px,80vw);background:#15110d;border:1px solid #c9a24a;border-radius:8px;padding:8px 10px;font-size:12px;line-height:1.6;color:#e8dcc0}';document.head.appendChild(st);})();
