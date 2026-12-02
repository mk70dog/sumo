<script>/* v329 部屋付き親方の付きっきりを見つけやすく(ダルマさん「部屋付き親方のつきっきりを設定する場所がわからない」→ 案 →「実施」)
 ・稽古タブの「部屋付き親方の担当」の帯を、はじめからひらいておく(たたむとそのまま覚える)。
 ・スタッフタブの「部屋付き親方」のカードにも「稽古の担当」の行を足す(稽古タブの表と同じ選ぶ欄。coPick で動く)。 */
(function(){
try{UI.kkA=UI.kkA||{};if(UI.kkA['p:部屋付き親方の担当']===undefined)UI.kkA['p:部屋付き親方の担当']=true;}catch(e){}
const core=s=>String(s||'').replace(/^元・/,'').replace(/親方.*$/,'').replace(/[((].*$/,'').trim();
const s0=staffHTML;staffHTML=function(){const h=s0.apply(this,arguments);try{
 if(!G||!(G.staff||[]).some(s=>s.role==='co')||h.indexOf('class="stp"')<0)return h;
 const d=document.createElement('div');d.innerHTML=h;const p=document.createElement('div');p.innerHTML=coPanel();
 const rows=[...p.querySelectorAll('table.cot tr')].map(tr=>({n:core((tr.querySelector('td b')||{}).textContent),td:tr.cells[1]}));
 let n=0;d.querySelectorAll('.stp').forEach(c=>{const nm=core((c.querySelector('.nm')||{}).textContent);if(!nm)return;const r=rows.find(x=>x.n===nm);if(!r||!r.td)return;
  const k=document.createElement('div');k.className='stco';k.innerHTML='<span class="lbl">稽古の担当</span><div class="stcob">'+r.td.innerHTML+'</div>';
  const f=c.querySelector('.stf');if(f)f.after(k);else c.appendChild(k);n++;});
 return n?d.innerHTML:h;}catch(e){console.error(e);return h;}};
document.head.insertAdjacentHTML('beforeend','<style>.stco{display:flex;gap:8px;align-items:flex-start;flex-wrap:wrap;padding:8px 0;border-top:1px dashed var(--line);margin-top:6px}'+
 '.stco .lbl{font-size:13px;color:var(--kin,#e0b44a);font-weight:bold;min-width:76px;padding-top:6px}.stcob{flex:1;min-width:220px}.stcob select{margin:0 4px 4px 0}.stcob .coe{font-size:12px;color:var(--mute)}</style>');
try{render();}catch(e){}})();
</script>
