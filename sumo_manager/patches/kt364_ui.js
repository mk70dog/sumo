/* v361 稽古タブをわかりやすく(ダルマさん「稽古タブをわかりやすく、見やすくする」→見本 samples/keiko364_a_*→「a実施」)。
   描いたあとに並べ替えるだけ(中身の数字・決まりは変えない)。
   ・稽古タブの中に小さいタブ 4 つ:今週の稽古/育つ環境/部屋の方針(師弟・ちゃんこ・巡業)/しくみ・ノート(育成ノート・稽古のしくみ・稽古の種類・指導力)。選んだタブは UI.kTab に覚える。
   ・今週の稽古:週の進み・進めるボタン → 初日の見込み → 稽古を決める人(1 行) → ①まとめて選ぶ ②稽古日と出稽古(横に 2 つ) ③番付ごとに決める ④ひとりずつ決める → 育つ環境の 1 行(くわしく)。
   ・重なっていた 2 つ目の「稽古」(進めるボタンと稽古のしくみの写し)は外す。 */
function kkTab(){const app=document.getElementById('app');if(!app||app.querySelector(':scope>.ktabs'))return;
 const kp=[...app.querySelectorAll(':scope>div.pn')].find(e=>e.querySelector(':scope>.kpre'));if(!kp)return;
 const D=[...app.querySelectorAll(':scope>details.kacc')];const sumT=d=>{const s=d.querySelector(':scope>summary');return s?(s.innerText||'').trim():'';};
 const byS=t=>D.find(d=>sumT(d).startsWith(t));
 const note=byS('部屋の育成ノート'),shitei=byS('師弟'),chanko=byS('ちゃんこ'),jun=byS('巡業');
 const dup=D.find(d=>{const b=d.querySelector(':scope>summary b');return b&&b.innerText.trim()==='稽古';});
 const rest=[...app.children].filter(e=>e!==kp&&!D.includes(e)&&/^(稽古の種類|部屋の指導力)/.test((e.innerText||'').trim()));
 const pk=app.querySelector(':scope>.pkall'),kch=app.querySelector(':scope>.kch1');
 const pre=kp.querySelector(':scope>.kpre'),help=kp.querySelector(':scope>.khelp'),deks=[...kp.querySelectorAll(':scope>.kdek')],ev=kp.querySelector(':scope>.ev1'),
  h3=[...kp.querySelectorAll(':scope>h3')].find(e=>/番付ごと/.test(e.innerText)),kgs=kp.querySelector(':scope>.kgs'),one=[...kp.querySelectorAll(':scope>details.kacc')].find(d=>/ひとりずつ/.test(sumT(d)));
 const keep=new Set([kp.querySelector(':scope>h2'),kp.querySelector(':scope>.daybar'),kp.querySelector(':scope>.khint'),kp.querySelector(':scope>.btns')]);
 const left=[...kp.children].filter(e=>!keep.has(e)&&![pre,help,ev,h3,kgs,one].includes(e)&&!deks.includes(e));
 const mk=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h)e.innerHTML=h;return e;};
 const step=(n,t,s)=>mk('div','kstep','<i>'+n+'</i>'+t+(s?'<small>'+s+'</small>':''));
 const week=mk('div','kpane');week.dataset.k='week';
 if(pk){pk.classList.add('kchip');week.appendChild(pk);}
 if(kch){const nm=kch.querySelector('.kcrow b'),tg=kch.querySelector('.kctag'),sub=kch.querySelector('h2 .sub'),bt=kch.querySelector('.btns button');
  const extra=[...kch.children].filter(e=>!e.matches('h2,.kcrow,.btns,p'));
  if(nm&&bt&&!extra.length){const w=mk('div','kwho','<span>稽古を決める人:<b>'+esc(nm.innerText)+'</b>'+(tg?'('+esc(tg.innerText)+')':'')+(sub?'・<b>'+esc(sub.innerText.replace(/\(.*$/,''))+'</b>':'')+'</span>');
   bt.textContent=bt.textContent.replace('おまかせをやめて','');w.appendChild(bt);week.appendChild(w);kch.remove();}
  else week.appendChild(kch);}
 if(pre){const b=pre.querySelector(':scope>b');if(b)b.remove();week.append(step(1,'まとめて選ぶ','おすすめを押すと全員に入ります'),pre);}
 if(deks.length){const k2=mk('div','k2');deks.forEach(d=>k2.appendChild(d));week.append(step(2,'稽古日と出稽古'),k2);}
 if(kgs){if(h3)h3.remove();week.append(step(3,'番付ごとに決める'),kgs);}
 if(one)week.append(step(4,'ひとりずつ決める','必要な人だけ'),one);
 left.forEach(e=>week.appendChild(e));
 let envT='';
 if(ev){const s=ev.querySelector('.sum');const t=s?s.innerText:'';const pts=(t.match(/\d+/)||[''])[0];const lv=(t.match(/(とても良い|良い|ふつう|悪い|とても悪い)/)||[''])[0];
  const weak=[...ev.querySelectorAll('.rows>*')].find(e=>/いちばん弱い/.test(e.innerText));const wn=weak?(weak.innerText.trim().split(/\s|\n/)[0]||''):'';
  envT=pts?(pts+' 点'+(lv?'・'+lv:'')):'';
  const bad=/悪/.test(lv);
  const line=mk('div','kenv'+(bad?' bad':''),'<span>育つ環境</span><em>'+esc(pts)+'</em><span>点'+(lv?'・<b class="lv">'+esc(lv)+'</b>':'')+(wn?'・いちばん弱いのは<b>'+esc(wn)+'</b>':'')+'</span>');
  const bb=mk('button','btn','くわしく ›');bb.onclick=()=>kkTabGo('env');line.appendChild(bb);week.appendChild(line);}
 [...kp.children].forEach(e=>{if(!keep.has(e))e.remove();});kp.appendChild(week);
 const pane=(k,L)=>{const p=mk('div','kpane');p.dataset.k=k;L.filter(Boolean).forEach(e=>p.appendChild(e));return p;};
 const pEnv=pane('env',[ev]),pPol=pane('pol',[shitei,chanko,jun]),pHow=pane('how',[note,help,...rest]);
 if(help)help.open=true;
 if(dup)dup.remove();
 const T=[['week','今週の稽古','決めること'],['env','育つ環境',envT||'若い弟子ののびしろ'],['pol','部屋の方針','師弟・ちゃんこ・巡業'],['how','しくみ・ノート','法則・稽古の種類']];
 const tb=mk('div','ktabs',T.map(x=>'<button data-k="'+x[0]+'" onclick="kkTabGo(\''+x[0]+'\')">'+x[1]+'<small>'+esc(x[2])+'</small></button>').join(''));
 kp.before(tb);kp.after(pEnv,pPol,pHow);kp.classList.add('kmain');
 kkTabShow();}
function kkTabShow(){const k=UI.kTab||'week';const app=document.getElementById('app');if(!app)return;
 app.querySelectorAll(':scope>.ktabs button').forEach(b=>b.classList.toggle('on',b.dataset.k===k));
 const kp=app.querySelector(':scope>.kmain');if(kp)kp.style.display=k==='week'?'':'none';
 app.querySelectorAll(':scope>.kpane').forEach(p=>{p.style.display=p.dataset.k===k?'':'none';});}
function kkTabGo(k){UI.kTab=k;kkTabShow();try{const t=document.querySelector('#app>.ktabs');if(t&&t.getBoundingClientRect().top<0)t.scrollIntoView();}catch(e){}}
{const r0=render;render=function(){const x=r0.apply(this,arguments);try{if(typeof UI!=='undefined'&&UI.view==='keiko'&&G&&!UI.title)kkTab();}catch(e){try{sysLog('稽古タブの並べ替え',e);}catch(x){}}return x;};}
(function(){const st=document.createElement('style');st.id='kt364';st.textContent=
'.ktabs{display:flex;gap:6px;margin:8px 0 10px}.ktabs button{flex:1;background:#2a2116;color:#e9dcc0;border:1px solid #6b5630;border-radius:10px;padding:10px 4px;font:bold 15px sans-serif;cursor:pointer}'+
'.ktabs button small{display:block;font-weight:normal;font-size:11px;opacity:.8;margin-top:2px}.ktabs button.on{background:#7a1d10;border-color:#ffd76a;color:#fff}'+
'.kwho{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#1d1610;border:1px solid #6b5630;border-radius:10px;padding:8px 12px;margin:10px 0;font-size:14px;color:#e9dcc0}.kwho b{color:#ffe9a8}.kwho .btn{margin:0 0 0 auto;padding:6px 12px;font-size:13px;width:auto}'+
'.kstep{font:bold 15px sans-serif;color:#ffe9a8;margin:16px 0 6px;display:flex;align-items:center;gap:8px}.kstep i{font-style:normal;display:inline-flex;width:24px;height:24px;border-radius:50%;background:#c9a24a;color:#1a140c;align-items:center;justify-content:center;font-size:13px;flex:none}.kstep small{font-weight:normal;color:#cbbd9f;font-size:12px}'+
'.k2{display:grid;grid-template-columns:1fr 1fr;gap:10px}.k2 .kdek{margin:0!important}.k2 .kdek small{font-size:11px;opacity:.85}'+
'.pkall.kchip{font-size:12px!important;padding:6px 10px!important;margin:6px 0!important;border-radius:8px}'+
'.kenv{display:flex;align-items:center;gap:10px;flex-wrap:wrap;background:#1d1610;border:1px solid #6b5630;border-left:6px solid #c9a24a;border-radius:10px;padding:10px 12px;margin:14px 0 4px;color:#e9dcc0;font-size:14px}.kenv.bad{border-left-color:#c0392b}'+
'.kenv em{font:bold 26px sans-serif;color:#ffe9a8;font-style:normal}.kenv.bad em,.kenv.bad .lv{color:#e06050}.kenv b{color:#ffe9a8}.kenv .btn{margin-left:auto;width:auto;padding:6px 12px;font-size:13px}'+
'.kpane>details.kacc{margin-bottom:10px}'+
'@media(max-width:700px){.k2{grid-template-columns:1fr}.ktabs{gap:4px}.ktabs button{font-size:13px;padding:8px 2px}.ktabs button small{font-size:10px}}';
document.head.appendChild(st);})();
