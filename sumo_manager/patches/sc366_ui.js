/* v363 新弟子タブの候補を見やすく(ダルマさん「新弟子タブ 見やすくする」→見本 samples/scout366_b_*→「b」)。
   v165 の 1 人 1 行(.nl の .nr)を、描いたあとに札の形へ組みかえる(押すと開く・チェックはそのまま)。
   ・素質を大きな札(S 金・A だいだい・B 緑・C 青・D 灰)。今の力は見立ての幅を帯で(0〜20)、他部屋の関心も帯で(〜49 緑・50〜 金・80〜 赤)。
   ・付出の資格・注目・取り合い(関心 80 以上)は小さな札。出身の県は横書き。
   ・並べ方(UI.nsSort):素質・今の力・取り合いが少ない・年齢。しぼる(UI.nsF):すべて・中学・高校・大学・社会人など・✓ チェック(前の「チェックだけ」)。チェックした候補はいつも先頭。 */
function nsGrade(t){t=String(t||'').trim();return /^[SABCD]$/.test(t)?t:'?';}
function nsCards(){const L=document.querySelector('.nl');if(!L||L.dataset.nc)return;L.dataset.nc=1;L.classList.add('ncg');
 const pairs=[...L.querySelectorAll(':scope>.nr')].map(r=>{const box=r.nextElementSibling&&r.nextElementSibling.classList.contains('nopen')?r.nextElementSibling:null;
  const s=(r.querySelector('.s')||{}).textContent||'';const sm=(r.querySelector('.n small')||{}).textContent||'';const nm=(r.querySelector('.n span')||{}).textContent||'';
  const m=s.match(/今の力\s*([\d.]+)\s*〜\s*([\d.]+)/);const m1=s.match(/今の力\s*([\d.]+)/);const lo=m?+m[1]:m1?+m1[1]:0,hi=m?+m[2]:lo;
  const kwm=s.match(/関心\s*(\d+)/);const kw=kwm?+kwm[1]:null;const g=nsGrade((r.querySelector('.s b')||{}).textContent);
  const age=+((sm.match(/(\d+)歳/)||[])[1]||99);const kind=/中学/.test(sm)?'chu':/高校/.test(sm)?'ko':'dai';
  const ck=!!(box&&box.querySelector('.card.ckd'));
  return {r,box,nm,sm,pf:((r.querySelector('.pf')||{}).textContent||'').trim(),lo,hi,kw,g,age,kind,ck};});
 const chips=x=>{let sm=x.sm,c='';const parts=sm.split(/\s*・\s*/).filter(Boolean);const keep=[];
  parts.forEach(t=>{if(/付出$/.test(t))c+='<span class="chip cpa">'+esc(t.replace('最下位格',''))+'</span>';else if(t==='注目')c+='<span class="chip cpn">注目</span>';else keep.push(t);});
  if(x.kw!=null&&x.kw>=80)c+='<span class="chip cpb">取り合い</span>';return [keep.join('・'),c];};
 const rng=x=>'<div class="rng"><i style="left:'+Math.min(100,x.lo/20*100)+'%;width:'+Math.max(2,Math.min(100,(x.hi-x.lo)/20*100))+'%"></i></div>';
 const ivb=x=>'<div class="ivb"><i style="width:'+(x.kw||0)+'%;background:'+((x.kw||0)>=80?'#c0392b':(x.kw||0)>=50?'#c9a24a':'#5a9a5a')+'"></i></div>';
 pairs.forEach(x=>{const [sm,c]=chips(x);const r=x.r;r.classList.add('nc');if(x.kw!=null&&x.kw>=80)r.classList.add('hot2');if(x.ck)r.classList.add('ckd2');
  r.innerHTML='<span class="gr g'+x.g+'">'+x.g+'</span><div class="bd"><div class="t"><b>'+esc(x.nm)+'</b>'+(x.ck?'<span class="chip cpk">✓</span>':'')+'<span class="x"></span></div><div class="meta">'+esc(x.pf)+(x.pf&&sm?'・':'')+esc(sm)+c+'</div>'+
   '<div class="row"><span>今の力</span>'+rng(x)+'<em>'+(x.hi>x.lo?x.lo+'〜'+x.hi:x.lo)+'</em></div>'+(x.kw!=null?'<div class="row"><span>他部屋の関心</span>'+ivb(x)+'<em>'+x.kw+'</em></div>':'')+'</div>';});
 const so=UI.nsSort||'so',fi=UI.nsF||'all',ord={S:0,A:1,B:2,C:3,D:4,'?':5};
 const cmp={so:(a,b)=>ord[a.g]-ord[b.g]||b.hi-a.hi,pw:(a,b)=>b.hi-a.hi||ord[a.g]-ord[b.g],iv:(a,b)=>(a.kw||0)-(b.kw||0)||ord[a.g]-ord[b.g],age:(a,b)=>a.age-b.age||ord[a.g]-ord[b.g]}[so]||((a,b)=>0);
 const P=pairs.slice().sort((a,b)=>(b.ck-a.ck)||cmp(a,b));
 P.forEach(x=>{const show=fi==='all'||x.kind===fi;x.r.style.display=show?'':'none';if(x.box&&!show)x.box.style.display='none';L.appendChild(x.r);if(x.box)L.appendChild(x.box);});
 const note=L.previousElementSibling;if(note&&note.matches('p')&&/1 人 1 行/.test(note.textContent))note.remove();
 const ckb=document.querySelector('.ckbar');const nck=ckb?((ckb.textContent.match(/チェックだけ\s*(\d+)/)||[])[1]||0):0;if(ckb)ckb.style.display='none';
 const cnt=k=>pairs.filter(x=>k==='all'||x.kind===k).length;
 const B=(on,f,t,dis)=>'<button class="'+(on?'on':'')+'" onclick="'+f+'"'+(dis?' disabled':'')+'>'+t+'</button>';
 const bar=document.createElement('div');bar.className='sxbar';
 bar.innerHTML='<b>並べ方</b>'+[['so','素質'],['pw','今の力'],['iv','取り合いが少ない'],['age','年齢']].map(x=>B(so===x[0],"nsSet('nsSort','"+x[0]+"')",x[1])).join('')+
  '<b class="sp">しぼる</b>'+B(fi==='all'&&!UI.ckOnly,"nsSet('nsF','all')",'すべて')+[['chu','中学'],['ko','高校'],['dai','大学・社会人など']].map(x=>B(fi===x[0]&&!UI.ckOnly,"nsSet('nsF','"+x[0]+"')",x[1]+' '+cnt(x[0]),!cnt(x[0])&&!UI.ckOnly)).join('')+
  B(!!UI.ckOnly,'nsSet(\'ck\',1)','✓ チェック '+nck,!+nck);
 L.before(bar);
 const hint=document.createElement('p');hint.className='mute kaku sxh2';hint.textContent='札を押すと、会いに行く・勧誘・チェックのボタンが開きます。赤い枠=ほかの部屋も強く狙っている(取り合い)。';bar.after(hint);}
window.nsSet=function(k,v){const y=window.scrollY;if(k==='ck'){UI.nsF='all';if(typeof ckOnly==='function'){ckOnly(1);return;}}
 else{UI[k]=v;if(k==='nsF'&&UI.ckOnly){UI.ckOnly=0;}}render();window.scrollTo(0,y);};
{const r0=render;render=function(){const x=r0.apply(this,arguments);try{if(typeof UI!=='undefined'&&UI.view==='scout'&&G&&!UI.title)nsCards();}catch(e){try{sysLog('新弟子の札',e);}catch(z){}}return x;};}
(function(){const st=document.createElement('style');st.id='sc366';st.textContent=
'.sxbar{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:8px 0 4px}.sxbar b{font-size:13px;color:#cbbd9f;margin-right:2px}.sxbar b.sp{margin-left:10px}'+
'.sxbar button{background:#2a2116;color:#e9dcc0;border:1px solid #6b5630;border-radius:16px;padding:5px 12px;font-size:13px;cursor:pointer}.sxbar button.on{background:#7a1d10;border-color:#ffd76a;color:#fff}.sxbar button[disabled]{opacity:.4}'+
'.sxh2{font-size:12px!important;margin:2px 0 6px!important}'+
'.nl.ncg{grid-template-columns:repeat(auto-fill,minmax(min(330px,100%),1fr));gap:10px}'+
'.nl .nr.nc{display:flex;gap:12px;align-items:flex-start;background:#16110c;border:1px solid #4a3c26;border-radius:12px;padding:12px;font-family:sans-serif}'+
'.nl .nr.nc.hot2{border-color:#c0392b;box-shadow:0 0 0 1px #c0392b55}.nl .nr.nc.ckd2{background:#1d1608}.nl .nr.nc.op{border-color:#ffd76a;box-shadow:0 0 0 2px #ffd76a66}'+
'.nr.nc .gr{display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:10px;font:bold 32px Georgia,serif;flex:none;border:2px solid}'+
'.gS{color:#1a140c;background:linear-gradient(#ffe9a8,#d4a83a);border-color:#fff3c4}.gA{color:#ffb347;border-color:#ffb347;background:#2a1a08}.gB{color:#8fd08f;border-color:#5a9a5a;background:#122012}.gC{color:#9fb8cc;border-color:#56708a;background:#101820}.gD,.g\\?{color:#999;border-color:#555;background:#161616}'+
'.nr.nc .bd{flex:1;min-width:0}.nr.nc .t{display:flex;align-items:center;gap:6px}.nr.nc .t b{font-size:18px;color:#f3e7c9}.nr.nc .t .x{margin-left:auto;color:#8a7a5a;font-size:12px}'+
'.nr.nc .meta{font-size:12px;color:#cbbd9f;margin:3px 0 8px;line-height:1.7}'+
'.nr.nc .row{display:grid;grid-template-columns:7em 1fr 5.5em;gap:8px;align-items:center;font-size:12px;color:#cbbd9f;margin:4px 0;white-space:nowrap}.nr.nc .row em{font-style:normal;text-align:right;color:#e9dcc0}'+
'.nr.nc .rng{position:relative;height:8px;background:#2a2116;border-radius:4px}.nr.nc .rng i{position:absolute;top:0;bottom:0;border-radius:4px;background:#c9a24a}'+
'.nr.nc .ivb{height:8px;background:#2a2116;border-radius:4px;overflow:hidden}.nr.nc .ivb i{display:block;height:100%}'+
'.nr.nc .chip{display:inline-block;font-size:11px;padding:0 7px;border-radius:9px;margin-left:5px;line-height:18px;white-space:nowrap}.chip.cpa{background:#3a2a10;color:#ffd76a;border:1px solid #8a6a20}.chip.cpb{background:#3a1010;color:#ff9a8a;border:1px solid #8a3030}.chip.cpn{background:#222;color:#d8c9a4;border:1px solid #5a4a30}.chip.cpk{background:#ffd76a;color:#1a140c;margin-left:4px}'+
'@media(max-width:420px){.nr.nc .row{grid-template-columns:6.5em 1fr 4.8em}.nr.nc .gr{width:46px;height:46px;font-size:27px}}';
document.head.appendChild(st);})();
