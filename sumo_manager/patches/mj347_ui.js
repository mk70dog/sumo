/* v344 二人相撲:同じ GitHub の鍵なら、合言葉なしでゲームを見つけて参加(ダルマさん「合言葉ではなくGITHUBの同期を利用してできる?」→見本 samples/mpjoin347_*→「実施」)
   ・親は受け渡しの場所(Gist)に info.json(親の部屋・ゲームの中の日付・子の部屋)も書く(host.json を書くときにいっしょに。書く回数は増えない)。
   ・スタート画面の「参加する」で、この鍵のアカウントにある二人相撲(説明が「Grand Sumo Manager 二人相撲」の Gist)を新しく動いた順に 5 つまで出す。
     相手を待っているものは「参加する」、子がいるものは「入り直す」。info.json のない古いゲームは「部屋名不明」。
   ・鍵がちがう(別のアカウント)と相手の非公開の Gist は見えないので、合言葉の欄も残す。 */
const MPL={st:'idle',L:[],err:''};
function mpInfo(){const m=G&&G.mp;if(!m)return null;let when='';try{when=bname(G.bnum)+(G.phase==='basho'&&G.B?'・'+G.B.day+'日目':G.phase==='train'?'・稽古 '+(G.wk||1)+' 週目':G.phase==='post'?'・場所後':'');}catch(e){}
 return JSON.stringify({hn:mpHeyaN(0),gn:m.gh>0?mpHeyaN(m.gh):'',when:when,ts:Date.now()});}
{const w0=MPT.write.bind(MPT);MPT.write=async function(id,files){try{if(files&&files['host.json']&&G&&G.mp&&G.mp.role==='host'&&id===G.mp.id){const i=mpInfo();if(i)files=Object.assign({},files,{'info.json':i});}}catch(e){}return w0(id,files);};}
{const c0=MPT.create.bind(MPT);MPT.create=async function(files){try{if(files&&files['host.json']&&G&&G.mp&&G.mp.role==='host'){const i=mpInfo();if(i)files=Object.assign({},files,{'info.json':i});}}catch(e){}return c0(files);};}
MPT.list=async function(){
 if(this.mock){const out=[];for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);const m=/^mpmock_([a-z0-9]+)$/.exec(k);if(!m)continue;let f={};try{f=await this.read(m[1]);}catch(e){continue;}
   const info=mpJ(f['info.json']||localStorage.getItem('mpmock_'+m[1]+'_info.json'));out.push({id:m[1],up:info.ts||0,info:info,guest:mpJ(f['guest.json'])});}
  return out.sort((a,b)=>b.up-a.up).slice(0,5);}
 const r=await fetch('https://api.github.com/gists?per_page=50&t='+Date.now(),{headers:this.h(),cache:'no-store'});
 if(r.status===401)throw new Error('GitHub の鍵が使えません');if(!r.ok)throw new Error('GitHub を読めませんでした('+r.status+')');
 const L=(await r.json()).filter(g=>g&&g.description==='Grand Sumo Manager 二人相撲'&&g.files&&g.files['world.txt']).sort((a,b)=>Date.parse(b.updated_at)-Date.parse(a.updated_at)).slice(0,5);
 const raw=async f=>{if(!f||!f.raw_url)return '';try{return await (await fetch(f.raw_url,{cache:'no-store'})).text();}catch(e){return '';}};
 return Promise.all(L.map(async g=>({id:g.id,up:Date.parse(g.updated_at)||0,info:mpJ(await raw(g.files['info.json'])),guest:mpJ(await raw(g.files['guest.json']))})));};
async function mpListLoad(){if(MPL.st==='load')return;MPL.st='load';MPL.err='';try{MPL.L=await MPT.list();MPL.st='ok';}catch(e){MPL.st='err';MPL.err=String(e.message||e);}if(UI.mpJoin&&!UI.mpGuest)render();}
function mpAgo(t){if(!t)return '—';const s=(Date.now()-t)/1000;if(s<90)return 'いま動いています';if(s<3600)return Math.round(s/60)+' 分前';if(s<86400)return Math.round(s/3600)+' 時間前';return Math.round(s/86400)+' 日前';}
function mpListHTML(){if(!mpTok()&&!MPT.mock)return '';
 if(MPL.st==='idle')setTimeout(mpListLoad,0);
 let b='';
 if(MPL.st==='idle'||MPL.st==='load')b='<p>探しています…</p>';
 else if(MPL.st==='err')b='<p class="shu">'+esc(MPL.err)+'</p>';
 else if(!MPL.L.length)b='<p>この GitHub には、二人相撲のゲームが見つかりませんでした。</p>';
 else b=MPL.L.map(g=>{const i=g.info||{};const joined=(g.guest&&g.guest.gh>0);const fresh=!joined&&Date.now()-g.up<86400000;
  const st=joined?'子:'+esc(i.gn||'参加済み'):'相手を待っています';
  return '<div class="mpg"><div class="t"><b>'+esc(i.hn||'部屋名不明')+'(親)'+(fresh?'<span class="new">新</span>':'')+'</b><small>'+(i.when?esc(i.when)+' ・ ':'')+'最後に動いた:'+mpAgo(g.up)+' ・ '+st+'</small></div><button class="btn main" onclick="mpJoin(\''+esc(g.id)+'\')">'+(joined?'入り直す':'参加する')+'</button></div>';}).join('');
 return '<div class="mpls"><h4>この GitHub にある二人相撲 <button class="btn sm" onclick="MPL.st=\'idle\';render()">もう一度探す</button></h4><p class="sub">同じ GitHub の鍵で作られたゲームです。押すと子として参加します。</p>'+b+'<div class="or">見つからないときは、親の画面の合言葉を入れてください</div></div>';}
(function(){const st=document.createElement('style');st.textContent=
'.mpls{flex:1 1 100%;width:100%;box-sizing:border-box;margin:10px 0;text-align:left;background:#15110d;border:1px solid #c9a24a;border-radius:10px;padding:10px 12px}'+
'.mpls h4{margin:0 0 6px;color:#f0c75e;font-size:15px;display:flex;align-items:center;gap:8px;justify-content:space-between}.mpls p{margin:0 0 8px;font-size:12px;color:#bba}'+
'.mpg{display:flex;align-items:center;gap:10px;padding:8px 6px;border-top:1px solid #3a2f22}.mpls .sub+.mpg{border-top:none}'+
'.mpg .t{flex:1;min-width:0}.mpg .t b{display:block;color:#f3e7c9;font-size:15px}.mpg .t small{color:#aa9;font-size:12px}.mpg .btn{flex:none;width:auto;min-width:6.5em}'+
'.mpg .new{display:inline-block;background:#4a7a3a;color:#fff;border-radius:4px;font-size:11px;padding:0 5px;margin-left:4px}'+
'.mpls .btn{flex:none!important;width:auto!important;min-width:0!important;max-width:10em;padding:6px 14px!important;font-size:14px!important;height:auto!important}.mpls h4 .btn{font-size:12px!important;padding:3px 10px!important}'+
'.mpls .or{margin:10px 0 2px;font-size:12px;color:#aa9;text-align:center}';document.head.appendChild(st);})();
