<script>/* v322 記録タブを見やすく(見本 kr2。ダルマさん「kr2 で実施」)
 ・上に分類のタブ(部屋・優勝・番付・角界・メディア。どれにも入らない欄があれば「その他」)。選んだタブは UI.krT。
 ・欄は見出しだけにたためる(details)。開け閉めは gsmKrO(この端末)に覚える。はじめは 部屋の歩み・幕内優勝の歴史・相撲部屋の一覧・メディア だけ開く。
 ・「部屋」タブの頭に 幕内優勝・部屋の優勝・達成・引退した弟子 の数。
 ・二人相撲の勝負の欄・見出しのない欄は、どのタブでもいちばん上。
 ・入れ子になっていた欄(「達成」の中に後ろの欄が入っていた)を外に出す。表の四股名をふつうの明朝の太字に。 */
(function(){
const GR=[['heya','部屋',['部屋の歩み','育成の成績','部屋の目標','達成','引退した弟子','若い衆のライバル','部屋日誌']],
 ['yu','優勝・番付',['幕内優勝の歴史','部屋の優勝','部屋番付','給金番付','土俵の時代','横綱審議委員会']],
 ['kak','角界',['相撲部屋の一覧','角界の部屋','不祥事の記録']],
 ['med','メディア',['メディア','新聞の予想','取材の記事']]];
const OPEN0=['部屋の歩み','幕内優勝の歴史','相撲部屋の一覧','メディア'];
const PIN=/勝負|二人相撲/;
let ST=null;const st=()=>{if(ST)return ST;try{ST=JSON.parse(localStorage.getItem('gsmKrO')||'{}')||{};}catch(e){ST={};}return ST;};
window.krTg=function(el){const k=el.getAttribute('data-k');if(!k)return;st()[k]=el.open?1:0;try{localStorage.setItem('gsmKrO',JSON.stringify(ST));}catch(e){}};
window.krTab=function(t){UI.krT=t;render();try{const p=document.querySelector('.pvb');if(p)p.scrollTop=0;else window.scrollTo(0,0);}catch(e){}};
const ttl=c=>[...c.querySelectorAll('h2')].map(h=>((h.childNodes[0]||{}).textContent||'').trim()).filter(x=>x);
const k0=kirokuHTML;
kirokuHTML=function(){const h=k0();let d;try{d=document.createElement('div');d.innerHTML=h;}catch(e){return h;}
 try{
  /* 入れ子の欄を外に出す */
  for(let n=0;n<4;n++){let mv=0;[...d.children].forEach(p=>{if(!p.matches('.pn'))return;[...p.children].filter(c=>c.matches('.pn,.grid2')&&c.querySelector('h2')).reverse().forEach(c=>{p.after(c);mv=1;});});if(!mv)break;}
  const secs=[...d.children];const grp=c=>{const t=ttl(c)[0]||'';if(!t||PIN.test(t))return 'pin';const g=GR.find(g=>g[2].some(k=>t.indexOf(k)===0));return g?g[0]:'etc';};
  const ordI=c=>{const t=ttl(c)[0]||'';for(const g of GR){const i=g[2].findIndex(k=>t.indexOf(k)===0);if(i>=0)return i;}return 99;};
  const cnt={};secs.forEach(c=>{const g=grp(c);cnt[g]=(cnt[g]||0)+Math.max(1,ttl(c).length);});
  const tabs=GR.map(g=>[g[0],g[1]]).concat(cnt.etc?[['etc','その他']]:[]);
  let T=UI.krT;if(!tabs.some(x=>x[0]===T))T='heya';
  const out=document.createElement('div');
  secs.filter(c=>grp(c)==='pin').forEach(c=>out.appendChild(c));
  const bar=document.createElement('div');bar.className='krt';bar.innerHTML=tabs.map(x=>'<button class="'+(x[0]===T?'on':'')+'" onclick="krTab(\''+x[0]+'\')">'+x[1]+'<small>'+(cnt[x[0]]||0)+'</small></button>').join('');out.appendChild(bar);
  if(T==='heya'){const ach=(G.ach||[]).length,ys=(G.yusho||[]).filter(y=>y.own).length,mk=(G.yusho||[]).filter(y=>y.own&&y.d===0).length,rt=(G.retired||[]).filter(x=>x.own).length;
   const sm=document.createElement('div');sm.className='krsum';sm.innerHTML='<div><b>'+mk+'</b><small>幕内優勝</small></div><div><b>'+ys+'</b><small>部屋の優勝(全部の段)</small></div><div><b>'+ach+'</b><small>達成</small></div><div><b>'+rt+'</b><small>引退した弟子</small></div>';out.appendChild(sm);}
  const S=st();
  secs.filter(c=>grp(c)===T).sort((a,b)=>ordI(a)-ordI(b)).forEach(c=>{if(!c.matches('.pn,.grid2')){out.appendChild(c);return;}
   const L=ttl(c);const key=L[0]||'';const sub=(c.querySelector('h2 .sub')||{}).textContent||'';
   const op=S[key]!=null?!!S[key]:OPEN0.some(k=>key.indexOf(k)===0);
   const dt=document.createElement('details');dt.className='krs';dt.setAttribute('data-k',key);dt.setAttribute('ontoggle','krTg(this)');if(op)dt.setAttribute('open','');
   const sm=document.createElement('summary');sm.innerHTML='<span>'+esc(L.join('・'))+'</span><small>'+esc(sub)+'</small>';dt.appendChild(sm);dt.appendChild(c);out.appendChild(dt);});
  return out.innerHTML;
 }catch(e){try{sysLog('エラー','記録タブ:'+(e&&e.message||e));}catch(z){}return h;}};
})();
</script><style>.krt{position:sticky;top:0;z-index:5;display:flex;gap:6px;flex-wrap:wrap;padding:8px 0;background:var(--bg,#141210)}
.krt button{flex:1;min-width:100px;padding:9px 6px;border:1px solid #c9a24a;background:transparent;color:#e0b44a;border-radius:6px;font:15px var(--kaku);cursor:pointer}.krt button.on{background:#c9a24a;color:#1d1a16;font-weight:bold}.krt button small{font-size:11px;opacity:.75;margin-left:4px}
.tb .nm,td.nm{font-family:var(--min)!important;font-weight:700!important;letter-spacing:.02em}
.krs{border:1px solid #6b5a33;border-radius:6px;margin:6px 0;background:rgba(20,16,12,.92)}
.krs>summary{list-style:none;cursor:pointer;padding:10px 12px;display:flex;align-items:center;gap:10px;font:bold 17px var(--min);-webkit-tap-highlight-color:transparent}.krs>summary::-webkit-details-marker{display:none}
.krs>summary:before{content:"▶";font-size:11px;color:#e0b44a}.krs[open]>summary:before{content:"▼"}.krs>summary small{margin-left:auto;font:13px var(--kaku);opacity:.75;text-align:right}
.krs>.pn,.krs>.grid2{margin:0 8px 8px}.krs>.pn>h2:first-child{display:none}
.krsum{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:4px 0 8px}.krsum div{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:6px 10px;text-align:center}.krsum b{display:block;font:bold 22px var(--min);color:#e0b44a}.krsum small{font:12px var(--kaku);opacity:.8}
@media(max-width:600px){.krsum{grid-template-columns:repeat(2,1fr)}.krt button{min-width:70px;font-size:14px}.krs>summary{flex-wrap:wrap}.krs>summary small{margin-left:20px;text-align:left}}</style>
