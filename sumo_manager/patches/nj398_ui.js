/* v395 なじみ(見本 nb398b、ダルマさん「B」12-05):誰が会いに行っても深まる。親方 3・部屋付き親方 2・マネージャー 1(推定) */
(function(){
function roleOfWho(w){if(w==='親方')return 'oy';const s=(G.staff||[]).find(x=>x.n===w);return s?s.role:'sc';}
window.njVis=function(p){const V=(p&&p.vlog||[]).filter(v=>!v.first);const c={oy:0,co:0,sc:0};V.forEach(v=>{const r=roleOfWho(v.who);c[r==='co'?'co':r==='oy'?'oy':'sc']++;});if(!V.length&&p&&p.visOyN)c.oy=p.visOyN;return c;};
window.njOf=function(p){const c=njVis(p);return c.oy*3+c.co*2+c.sc;};
const LV=['まだ','顔見知り','通って少し','打ち解けた'];
window.njLv=function(p){const n=njOf(p);return n<=0?0:n<=2?1:n<=5?2:3;};
/* 決まりやすさ:親方のほかに、部屋付き親方 +3/+2/+1%・マネージャー +2/+1%、合わせて +6% まで(推定) */
const ob=offerBonus;offerBonus=function(p){let b=ob.apply(this,arguments);try{const c=njVis(p);b+=Math.min(.06,[0,.03,.05,.06][Math.min(3,c.co)]+[0,.02,.03][Math.min(2,c.sc)]);}catch(e){}return b;};
const SAY={oy:['親方が来てくれたことを、家族がとても喜んでいました','本人が親方の話に、身を乗り出して聞いていました','お父さんと親方で、遅くまで話しこみました'],
 co:['家族とも話ができました','本人と少しずつ話ができるようになりました','稽古のあと、ちゃんこの話で盛り上がりました','本人から、部屋の生活のことを質問されました'],
 sc:['寮の様子や毎日の生活を、ていねいに説明しました','お母さんから、質問をたくさんいただきました','進路の先生とも話ができました']};
const dt=doTrack;doTrack=function(cid){const p=G.pros.find(x=>x.cid===cid);const l0=p?njLv(p):0;const n0=p&&p.vlog?p.vlog.length:0;const r=dt.apply(this,arguments);
 try{if(p&&p.vlog&&p.vlog.length>n0||p&&p.vlog&&p.vlog.length===12){const last=p.vlog[p.vlog.length-1];const ro=roleOfWho(last.who);const rr=ro==='co'?'co':ro==='oy'?'oy':'sc';
  if(rr==='co')p.int=Math.max(0,(p.int||0)-(1+Math.floor(Math.random()*3)));
  const l1=njLv(p);const box=document.querySelector('#mbox .vrw');const L=SAY[rr];const t=L[Math.floor(Math.random()*L.length)];
  if(box){const h='<div class="vrnj">なじみ<span class="sg">'+[1,2,3].map(k=>'<i class="'+(k<=l1?'on':'')+'"></i>').join('')+'</span><b>'+LV[l1]+'</b>'+(l1>l0?'<em>深まった</em>':'')+'<small>'+esc(t)+'</small></div>';const s=box.querySelector('.vrsay');s?s.insertAdjacentHTML('afterend',h):box.insertAdjacentHTML('beforeend',h);}}}catch(e){console.error(e)}return r;};
function cards(){document.querySelectorAll('.nl.ncg>.nr.nc').forEach(c=>{if(c.querySelector('.njr'))return;const nx=c.nextElementSibling;const b=nx&&nx.querySelector('[onclick*="ckTog"]');let p=null;
  if(b){const m=b.getAttribute('onclick').match(/ckTog\('([^']+)'\)/);if(m)p=G.pros.find(x=>x.cid===m[1]);}
  if(!p){const nm=(c.querySelector('.t b')||{}).textContent;p=G.pros.find(x=>x.n===nm);}if(!p)return;
  const l=njLv(p);const row=[...c.querySelectorAll('.row')].find(r=>/今の力/.test(r.textContent));
  const h='<div class="row njr"><span>なじみ</span><div class="sg">'+[1,2,3].map(k=>'<i class="'+(k<=l?'on':'')+'"></i>').join('')+'</div><em class="nj'+l+'">'+LV[l]+'</em></div>';
  row?row.insertAdjacentHTML('beforebegin',h):(c.querySelector('.bd')||c).insertAdjacentHTML('beforeend',h);});}
document.head.insertAdjacentHTML('beforeend','<style id="njcss">.njr .sg{display:flex;gap:3px;flex:1;max-width:88px}.njr .sg i,.vrnj .sg i{flex:1;height:7px;border-radius:2px;background:#2a2218}.njr .sg i.on,.vrnj .sg i.on{background:#d06a4a}.njr em{color:#8a7a5a;font-style:normal;font-weight:700}.njr em.nj1{color:#cbbd9c}.njr em.nj2,.njr em.nj3{color:#f3a080}'+
'.vrnj{display:flex;align-items:center;flex-wrap:wrap;gap:8px;font-size:13px;margin:6px 0}.vrnj .sg{display:flex;gap:3px;width:70px}.vrnj b{color:#f3a080}.vrnj em{font-style:normal;font-size:11px;background:#b3261e;color:#fff;border-radius:8px;padding:1px 7px}.vrnj small{flex-basis:100%;color:#cbbd9c;font-size:12px}</style>');
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(UI.view==='scout')cards();}catch(e){console.error(e)}return x;};
})();
