<script>/* v324 スタッフタブを見やすく(見本 st2。ダルマさん「2」)
 ・いちばん外の staffHTML を包んで組みかえる。タブ UI.stT:人の図・親方・おかみさん・部屋付き親方・マネージャー・世話人・雇う。
 ・部屋付き親方とマネージャーは 1 人 1 枚のカード:能力と契約(部屋のスタッフの行 .stf)+人物と弟子とのつながり(.cop、たためる)+研修(研修に出すの表の行)。
   研修の選ぶ欄とボタンは id で動くので、そのまま移す。師匠とおかみさんの研修は「親方・おかみさん」へ。どれにも合わない研修の行は「親方・おかみさん」の下に「研修(そのほか)」。
 ・上に 部屋付き親方の数・マネージャーの数・部屋が払う給与・おかみさん の札。名前の飾り文字(.nm の Dela)を明朝の太字に。 */
(function(){
const TABS=[['zu','人の図'],['oya','親方・おかみさん'],['co','部屋付き親方'],['mg','マネージャー・世話人'],['hire','雇う']];
window.stTab=function(t){UI.stT=t;render();try{const p=document.querySelector('.pvb');if(p)p.scrollTop=0;else scrollTo(0,0);}catch(e){}};
const t=c=>((((c.querySelector('h2')||{}).childNodes||[])[0]||{}).textContent||'').trim();
const core=s=>String(s||'').replace(/^元・/,'').replace(/親方.*$/,'').replace(/[((].*$/,'').trim();
const s0=staffHTML;staffHTML=function(){const h=s0();let d;try{d=document.createElement('div');d.innerHTML=h;}catch(e){return h;}
 try{const secs=[...d.children].filter(c=>c.matches('.pn'));const others=[...d.children].filter(c=>!c.matches('.pn'));
  const find=re=>secs.find(c=>re.test(t(c)));
  const stPn=find(/^部屋のスタッフ/),copPn=find(/^部屋付き親方の人物/),kenPn=find(/^研修に出す/);
  if(!stPn)return h;
  /* 部屋のスタッフの行を、h3 で部屋付き親方とマネージャーに分ける */
  const coRows=[],mgRows=[];let cur=null;[...stPn.children].forEach(c=>{if(c.tagName==='H3'){cur=/マネージャー/.test(c.textContent)?mgRows:/部屋付き親方/.test(c.textContent)?coRows:null;return;}if(c.matches('.stf')&&cur)cur.push(c);});
  const stNote=[...stPn.querySelectorAll(':scope > p')];
  const cops=copPn?[...copPn.querySelectorAll('.cop')]:[];const kens=kenPn?[...kenPn.querySelectorAll('table.ken tr')].filter(r=>r.cells.length>1&&r.querySelector('button')):[];const used=new Set();
  const kenDiv=kr=>{used.add(kr);const k=document.createElement('div');k.className='stken';const c0=kr.cells[0].innerText.split('\n');k.innerHTML='<span class="lbl">研修</span><span class="kssm">'+esc(c0.slice(1).join('・'))+'</span>';[...kr.cells].slice(1).forEach(c=>[...c.childNodes].forEach(n=>k.appendChild(n)));return k;};
  const card=r=>{const nm=core((r.querySelector('.nm')||{}).textContent);const box=document.createElement('div');box.className='stp';box.appendChild(r);
   const cp=cops.find(c=>core(c.textContent.slice(0,16))===nm);if(cp){const dd=document.createElement('details');dd.innerHTML='<summary>人物と弟子とのつながり(出身・性格・つながり・助言)</summary>';dd.appendChild(cp);box.appendChild(dd);}
   const kr=kens.find(k=>!used.has(k)&&core(k.cells[0].textContent)===nm);if(kr)box.appendChild(kenDiv(kr));return box.outerHTML;};
  const coH=coRows.map(card).join(''),mgH=mgRows.map(card).join('');
  const oyaKen=kens.filter(k=>!used.has(k)&&/(師匠|おかみさん)/.test(k.cells[0].textContent)).map(k=>{const nm=k.cells[0].innerText.split('\n')[0];const dv=kenDiv(k);return '<div class="stp"><b class="stpn">'+esc(nm)+'</b>'+dv.outerHTML+'</div>';}).join('');
  const restKen=kens.filter(k=>!used.has(k)).map(k=>{const nm=k.cells[0].innerText.split('\n')[0];const dv=kenDiv(k);return '<div class="stp"><b class="stpn">'+esc(nm)+'</b>'+dv.outerHTML+'</div>';}).join('');
  const kenNote=kenPn?[...kenPn.querySelectorAll(':scope > p')].map(p=>p.outerHTML).join(''):'';
  const copNote=copPn?[...copPn.querySelectorAll(':scope > .hl')].map(p=>p.outerHTML).join(''):'';
  let T=UI.stT;if(!TABS.some(x=>x[0]===T))T='co';
  const S=G.staff||[];const co=S.filter(s=>s.role==='co').length,sc=S.filter(s=>s.role==='sc').length,sal=S.filter(s=>s.role!=='co').reduce((x,s)=>x+(s.sal||0),0);
  let out=others.map(o=>o.outerHTML).join('')+'<div class="krt">'+TABS.map(x=>'<button class="'+(x[0]===T?'on':'')+'" onclick="stTab(\''+x[0]+'\')">'+x[1]+'</button>').join('')+'</div>'+
   '<div class="stsum"><div><b>'+co+'</b><small>部屋付き親方</small></div><div><b>'+sc+'</b><small>マネージャー</small></div><div><b>'+man(sal)+'</b><small>部屋が払う給与/場所</small></div><div><b>'+(G.okami?'あり':'—')+'</b><small>おかみさん</small></div></div>';
  const same=re=>secs.filter(c=>re.test(t(c))).map(c=>c.outerHTML).join('');
  if(T==='zu')out+=same(/^部屋の人の図/);
  if(T==='oya')out+=secs.filter(c=>/^親方/.test(t(c))&&!/^親方として/.test(t(c))).map(c=>c.outerHTML).join('')+same(/^おかみさん/)+(oyaKen?'<div class="pn"><h2>研修<span class="sub">師匠・おかみさん</span></h2>'+oyaKen+'</div>':'')+(restKen?'<div class="pn"><h2>研修(そのほか)</h2>'+restKen+'</div>':'')+(kenNote?'<div class="pn">'+kenNote+'</div>':'');
  if(T==='co')out+='<div class="pn"><h2>部屋付き親方<span class="sub">'+co+'/10 人・給与は協会から</span></h2>'+(coH||'<p class="kaku">部屋付き親方はいません。「雇う」のタブで、一門に声をかけられます。</p>')+copNote+(stNote.length?stNote.map(p=>p.outerHTML).join(''):'')+'</div>';
  if(T==='mg')out+='<div class="pn"><h2>マネージャー<span class="sub">'+sc+'/3 人・給与は部屋から</span></h2>'+(mgH||'<p class="kaku">マネージャーはいません。「雇う」のタブで雇えます。</p>')+'</div>'+same(/^世話人/);
  if(T==='hire'){const known=/^(部屋の人の図|親方|おかみさん|部屋のスタッフ|部屋付き親方の人物|研修に出す|世話人)/;out+=secs.filter(c=>!known.test(t(c))||/^親方として/.test(t(c))).map(c=>c.outerHTML).join('');}
  return out;
 }catch(e){try{sysLog('エラー','スタッフタブ:'+(e&&e.message||e));}catch(z){}return h;}};
})();
</script><style>.stp{border:1px solid #6b5a33;border-radius:8px;padding:8px 10px;margin:8px 0;background:rgba(20,16,12,.92)}.stp>.stf{border:0!important;margin:0!important;padding:0!important}
.stp details{margin-top:6px;border-top:1px dotted #4a3f2c;padding-top:4px}.stp summary{cursor:pointer;color:#e0b44a;font:14px var(--kaku)}.stp .cop{border:0!important;background:none!important;padding:4px 0!important;margin:0!important;box-shadow:none!important}
.stken{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font:13px var(--kaku);margin-top:6px;border-top:1px dotted #4a3f2c;padding-top:6px}.stken .lbl{color:#e0b44a;margin-right:4px}.stpn{font:bold 16px var(--min)}
.stsum{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:4px 0 8px}.stsum div{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:6px 10px;text-align:center}.stsum b{display:block;font:bold 22px var(--min);color:#e0b44a}.stsum small{font:12px var(--kaku);opacity:.8}
.stf .nm,.stf b.nm,.cop .nm,.ken .nm{font-family:var(--min)!important;font-weight:700!important}
@media(max-width:600px){.stsum{grid-template-columns:repeat(2,1fr)}.stken select{max-width:100%}}</style>
