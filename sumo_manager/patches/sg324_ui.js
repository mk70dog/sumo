<script>/* v321 保存データに名前を付けて GitHub に預け、選んで再開する(見本 sg0〜sg3。ダルマさん「実施」)
 ・鍵は二人相撲と同じ(gsmTok)。置き場所は保存データ専用の非公開の Gist(説明「Grand Sumo Manager 保存データ」)。ID は gsmSvGist に覚え、なければ自分の Gist の一覧から探す。
 ・Gist の中:index.json(一覧)と、1 件ごとに sv_<id>.txt(縮めた保存データ。mpEnc)・sv_<id>_prev.txt(上書きする前の 1 つ前)。10 件まで。
 ・いま遊んでいるデータは G.svSlot{id,name,auto} を持つ(保存データの中に入るので、別の iPad で続けても同じ名前に預ける)。
 ・auto のときは、場所が終わって番付が出たとき(nextCycle のあと)に自動で預ける。
 ・iPad の名前は gsmDev(最初に預けるときに入れる)。テストは #mpmock で localStorage(svmock)に置く。 */
(function(){
const DESC='Grand Sumo Manager 保存データ',MAX=10;
const mock=()=>/mpmock/.test(location.hash);
const H=()=>({Authorization:'Bearer '+mpTok(),Accept:'application/vnd.github+json','Content-Type':'application/json'});
const SG={
 async find(){let id='';try{id=localStorage.getItem('gsmSvGist')||'';}catch(e){}if(id)return id;if(mock())return localStorage.getItem('svmock')?'mock':'';
  for(let p=1;p<=5;p++){const r=await fetch('https://api.github.com/gists?per_page=100&page='+p+'&t='+Date.now(),{headers:H(),cache:'no-store'});if(!r.ok)throw new Error('GitHub を読めませんでした('+r.status+')');
   const L=await r.json();const g=L.find(x=>x.description===DESC);if(g){try{localStorage.setItem('gsmSvGist',g.id);}catch(e){}return g.id;}if(L.length<100)break;}return '';},
 async read(id){if(mock()){return JSON.parse(localStorage.getItem('svmock')||'{}');}
  const r=await fetch('https://api.github.com/gists/'+id+'?t='+Date.now(),{headers:H(),cache:'no-store'});
  if(r.status===404){try{localStorage.removeItem('gsmSvGist');}catch(e){}throw new Error('預け場所が見つかりません');}if(!r.ok)throw new Error('GitHub を読めませんでした('+r.status+')');
  const j=await r.json(),out={};for(const k in j.files){const f=j.files[k];out[k]={raw:f.raw_url,tr:f.truncated,c:f.content};}return out;},
 async text(F,k){const f=F[k];if(!f)return null;if(mock())return f;if(f.tr)return await (await fetch(f.raw,{cache:'no-store'})).text();return f.c;},
 async write(id,files){if(mock()){const o=JSON.parse(localStorage.getItem('svmock')||'{}');for(const k in files){if(files[k]===null)delete o[k];else o[k]=files[k];}localStorage.setItem('svmock',JSON.stringify(o));return 'mock';}
  const w={};for(const k in files)w[k]=files[k]===null?null:{content:files[k]};
  if(!id){const r=await fetch('https://api.github.com/gists',{method:'POST',headers:H(),body:JSON.stringify({description:DESC,public:false,files:w})});if(!r.ok)throw new Error('預け場所を作れませんでした('+r.status+')');const nid=(await r.json()).id;try{localStorage.setItem('gsmSvGist',nid);}catch(e){}return nid;}
  const r=await fetch('https://api.github.com/gists/'+id,{method:'PATCH',headers:H(),body:JSON.stringify({files:w})});if(!r.ok)throw new Error('GitHub に書けませんでした('+r.status+')');return id;}};
const pad=n=>String(n).padStart(2,'0');
const nowS=()=>{const d=new Date();return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())+' '+pad(d.getHours())+':'+pad(d.getMinutes());};
const devN=()=>{try{return localStorage.getItem('gsmDev')||'';}catch(e){return '';}};
const rid=()=>Math.random().toString(36).slice(2,10);
const cur=()=>{const L=own();return {h:me().n+'部屋',b:bname(G.bnum),n:L.length,s:L.filter(r=>r.d<=1).length};};
async function idx(){const id=await SG.find();if(!id&&!mock())return {id:'',F:{},L:[]};if(mock()&&!localStorage.getItem('svmock'))return {id:'',F:{},L:[]};
 const F=await SG.read(id);let L=[];try{L=JSON.parse((await SG.text(F,'index.json'))||'{}').list||[];}catch(e){}return {id,F,L};}
/* 預ける(slotId なしは新しく)。戻り値:預けた項目 */
async function put(name,slotId,auto){if(!G)throw new Error('保存データがありません');if(!mpTok()&&!mock())throw new Error('GitHub の鍵がありません(「⚙ 設定」の「GitHub の鍵」で入れてください)');
 const X=await idx();const L=X.L.slice();let it=slotId?L.find(x=>x.id===slotId):null;
 if(!it&&L.length>=MAX)throw new Error('預けられるのは '+MAX+' 件までです。いらないものを消すか、上書きしてください');
 const id=it?it.id:rid();G.svSlot={id:id,name:name,auto:auto?1:0};try{save();}catch(e){}
 const body=await mpEnc(svStr());const files={};files['sv_'+id+'.txt']=body;
 if(it&&X.F['sv_'+id+'.txt']){const old=await SG.text(X.F,'sv_'+id+'.txt');if(old)files['sv_'+id+'_prev.txt']=old;}
 const c=cur();const rec={id:id,name:name,h:c.h,b:c.b,n:c.n,s:c.s,t:nowS(),dev:devN(),v:APPV,kb:Math.round(body.length/1024),pt:it?(it.t||''):''};
 if(it){Object.assign(it,rec);}else L.push(rec);L.sort((a,b)=>(b.t||'').localeCompare(a.t||''));
 files['index.json']=JSON.stringify({list:L});await SG.write(X.id,files);try{localStorage.setItem('gsmSvLast',rec.t+'|'+name);}catch(e){}return rec;}
window.sgPut=put;
const row=(x,mode)=>{const on=G&&G.svSlot&&G.svSlot.id===x.id;
 return '<div class="sgr'+(on?' on':'')+'"><div class="b"><b>'+esc(x.name)+'</b>'+(on?'<span class="sgtag">いま遊んでいるデータ</span>':'')+'<br>'+esc(x.h)+'・'+esc(x.b)+'・力士 '+x.n+' 人・関取 '+x.s+' 人<br><span class="m">預けた日 '+esc(x.t)+(x.dev?'・'+esc(x.dev):'')+'・v'+x.v+'・'+x.kb+' KB</span></div>'+
 (mode==='save'?'<div class="btns"><button class="btn sm" onclick="sgSave(\''+x.id+'\')">これに上書き</button></div>'
  :'<div class="btns"><button class="btn sm main" onclick="sgLoad(\''+x.id+'\')">この続きから</button>'+(x.pt?'<button class="btn sm" onclick="sgLoad(\''+x.id+'\',1)">1 つ前('+esc(x.pt.slice(5))+')</button>':'')+'<button class="btn sm" onclick="sgRen(\''+x.id+'\')">名前を変える</button><button class="btn sm" onclick="sgDel(\''+x.id+'\')">消す</button></div>')+'</div>';};
const wait=t=>openM('<h2>'+t+'</h2><p class="kaku">GitHub とやりとりしています…</p>');
const fail=e=>alertM('うまくいきませんでした',esc(String(e&&e.message||e)));
const noKey=()=>{if(mpTok()||mock())return false;alertM('GitHub の鍵がありません','「⚙ 設定」の「GitHub の鍵(二人相撲)」で鍵を入れてください。二人相撲と同じ鍵を使います。');return true;};
let LAST=[];
window.sgOpenSave=async function(){if(!G||noKey())return;wait('GitHub に預ける');let X;try{X=await idx();}catch(e){fail(e);return;}LAST=X.L;const c=cur();
 const nm=G.svSlot&&G.svSlot.name||(me().n+' '+bname(G.bnum).replace(/\s/g,''));const au=G.svSlot?!!G.svSlot.auto:true;
 openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>GitHub に預ける</h2><p class="kaku sgsm" style="margin:0 0 6px">'+esc(c.h)+'・'+esc(c.b)+'・力士 '+c.n+' 人(縮めて送ります)</p>'+
  (devN()?'':'<label class="kaku">この iPad の名前(どの端末で預けたか分かるように。最初の 1 回だけ)</label><input id="sg_dev" class="sgin" placeholder="例:リビングの iPad">')+
  '<label class="kaku">名前</label><input id="sg_nm" class="sgin" value="'+esc(nm)+'"><div class="btns" style="margin-top:8px"><button class="btn main" onclick="sgSave()">新しく預ける</button>'+(G.svSlot&&X.L.some(x=>x.id===G.svSlot.id)?'<button class="btn main" onclick="sgSave(\''+G.svSlot.id+'\')">いまの名前のデータに上書き</button>':'')+'</div>'+
  '<label style="display:block;margin:8px 0;font:14px var(--kaku)"><input type="checkbox" id="sg_au"'+(au?' checked':'')+'> 場所が終わるたびに、この名前で自動で預ける</label>'+
  '<div style="margin-top:10px;font:bold 15px var(--min)">預けてあるデータ('+X.L.length+' 件・あと '+(MAX-X.L.length)+' 件まで)</div><div class="sgl">'+(X.L.map(x=>row(x,'save')).join('')||'<p class="kaku sgsm">まだありません。</p>')+'</div>'+
  '<p class="kaku sgsm">預けたデータは、二人相撲と同じ GitHub の鍵で、あなたの非公開の Gist(保存データ専用)に入ります。上書きしても 1 つ前の分は残るので、間違えても戻せます。</p>');};
window.sgSave=async function(slot){const nm=(($('#sg_nm')||{}).value||'').trim()||(me().n+'部屋');const d=$('#sg_dev');if(d&&d.value.trim()){try{localStorage.setItem('gsmDev',d.value.trim().slice(0,20));}catch(e){}}
 const au=!!($('#sg_au')||{}).checked;if(slot){const it=LAST.find(x=>x.id===slot);if(it&&it.name!==nm&&!(G.svSlot&&G.svSlot.id===slot)){/* ほかのデータに上書きするときは、名前はその入力を使う */}}
 wait('GitHub に預けています');try{const rec=await put(nm,slot||null,au);closeM();toast('「'+rec.name+'」を GitHub に預けました');render();}catch(e){fail(e);}};
window.sgOpenLoad=async function(){if(noKey())return;wait('GitHub から続きを選ぶ');let X;try{X=await idx();}catch(e){fail(e);return;}LAST=X.L;
 openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>GitHub から続きを選ぶ</h2><p class="kaku sgsm" style="margin:0 0 6px">預けてあるデータ '+X.L.length+' 件(新しい順)。「この続きから」を押すと、読み込む前に確かめる画面が出ます。</p><div class="sgl">'+
  (X.L.map(x=>row(x,'load')).join('')||'<p class="kaku">まだ預けてあるデータがありません。ほかの iPad の「⚙ 設定」→「保存データ」→「GitHub に預ける」で預けてください。</p>')+'</div>');};
window.sgLoad=async function(id,prev){wait('GitHub から読んでいます');try{const X=await idx();const it=X.L.find(x=>x.id===id);const t=await SG.text(X.F,'sv_'+id+(prev?'_prev':'')+'.txt');if(!t)throw new Error('データが見つかりません');
 const s=await mpDec(t);const g=JSON.parse(s);window._svT=s;window._svN='GitHub:「'+(it?it.name:'')+'」'+(prev?'の 1 つ前':'');closeM();svConfirm(g);}catch(e){fail(e);}};
window.sgRen=function(id){const it=LAST.find(x=>x.id===id);if(!it)return;openM('<h2>名前を変える</h2><input id="sg_rn" class="sgin" value="'+esc(it.name)+'"><div class="btns" style="margin-top:8px"><button class="btn main" onclick="sgRen2(\''+id+'\')">変える</button><button class="btn" onclick="sgOpenLoad()">やめる</button></div>');};
window.sgRen2=async function(id){const nm=(($('#sg_rn')||{}).value||'').trim();if(!nm)return;wait('名前を変えています');try{const X=await idx();const it=X.L.find(x=>x.id===id);if(it)it.name=nm;await SG.write(X.id,{'index.json':JSON.stringify({list:X.L})});if(G&&G.svSlot&&G.svSlot.id===id){G.svSlot.name=nm;save();}sgOpenLoad();}catch(e){fail(e);}};
window.sgDel=function(id){const it=LAST.find(x=>x.id===id);if(!it)return;openM('<h2>「'+esc(it.name)+'」を消しますか?</h2><p class="kaku">GitHub に預けたこのデータ(1 つ前の分も)が消えます。この iPad の保存データは消えません。</p><div class="btns"><button class="btn main" onclick="sgDel2(\''+id+'\')">消す</button><button class="btn" onclick="sgOpenLoad()">やめる</button></div>');};
window.sgDel2=async function(id){wait('消しています');try{const X=await idx();const L=X.L.filter(x=>x.id!==id);const f={'index.json':JSON.stringify({list:L})};if(X.F['sv_'+id+'.txt'])f['sv_'+id+'.txt']=null;if(X.F['sv_'+id+'_prev.txt'])f['sv_'+id+'_prev.txt']=null;await SG.write(X.id,f);if(G&&G.svSlot&&G.svSlot.id===id){delete G.svSlot;save();}sgOpenLoad();}catch(e){fail(e);}};
/* 場所が終わって番付が出たら、自動で預ける */
const nc0=nextCycle;nextCycle=function(){const res=nc0.apply(this,arguments);try{if(res!==false&&G&&G.svSlot&&G.svSlot.auto&&(mpTok()||mock())&&!UI.mpGuest){const s=G.svSlot;
 put(s.name,s.id,1).then(r=>toast('「'+r.name+'」を GitHub に自動で預けました')).catch(e=>{try{sysLog('エラー','自動で預けられませんでした:'+(e&&e.message||e));}catch(z){}toast('GitHub に自動で預けられませんでした(あとで「GitHub に預ける」で預けてください)');});}}catch(e){}return res;};
/* 設定の「保存データ」の欄に GitHub の段(見本 sg0) */
const sh0=sysSaveHTML;sysSaveHTML=function(){const h=sh0();const last=(()=>{try{return localStorage.getItem('gsmSvLast')||'';}catch(e){return '';}})().split('|');
 const s=G&&G.svSlot;const add='<div class="sgsec"><b>☁ GitHub(別の iPad と共有)</b><p class="kaku sgsm" style="margin:2px 0">'+(s?'いまのデータの名前「'+esc(s.name)+'」'+(s.auto?'・場所が終わるたびに自動で預ける':'')+(last[0]?'・この iPad で最後に預けた日 '+esc(last[0]):''):'まだ預けていません。名前を付けて預けると、別の iPad で選んで続きから遊べます(二人相撲と同じ GitHub の鍵を使います)。')+'</p>'+
  '<div class="btns"><button class="btn main" onclick="sgOpenSave()">GitHub に預ける</button><button class="btn main" onclick="sgOpenLoad()">GitHub から続きを選ぶ</button></div></div>';
 return h.replace(/<\/div>$/,add+'</div>');};
const ss0=svStartHTML;svStartHTML=function(){return ss0().replace(/<\/div><\/div>$/,'<button class="btn main" onclick="sgOpenLoad()">☁ GitHub から続きを選ぶ</button></div></div>');};
/* スタート画面(見本 sg3) */
const th0=topHTML;topHTML=function(){const h=th0();if(UI.mode)return h;return h.replace('<div class="st-go">','<div class="st-go"><div class="st-sg"><button class="btn main" onclick="sgOpenLoad()">☁ GitHub から続きを選ぶ</button></div>');};
})();
</script><style>.sgl{display:flex;flex-direction:column;gap:6px;margin:6px 0}.sgr{display:flex;gap:10px;align-items:center;border:1px solid #6b5a33;border-radius:6px;padding:8px 10px;background:rgba(255,255,255,.04)}.sgr.on{border-color:#e0b44a;background:rgba(201,162,74,.12)}
.sgr .b{flex:1;min-width:0;font:13px/1.5 var(--kaku)}.sgr .b b{font:bold 16px var(--min)}.sgr .m{opacity:.7;font-size:12px}.sgr .btns{flex-wrap:wrap;justify-content:flex-end}
.sgtag{font-size:11px;border:1px solid #c9a24a;color:#e0b44a;border-radius:3px;padding:0 5px;margin-left:6px}.sgin{width:100%;box-sizing:border-box;font-size:16px;padding:8px;border-radius:4px;border:1px solid #c9a24a;background:#14110d;color:#eee3cc}.sgsm{font-size:12px;opacity:.75}
.sgsec{margin-top:10px;border-top:1px solid #4a3f2c;padding-top:8px}.sgsec>b{font:bold 15px var(--min)}
.st-sg{flex-basis:100%;width:100%;display:flex;justify-content:center;margin:0 0 2px}.st-go .st-sg .btn{flex:0 0 auto!important;width:auto!important;min-width:0!important;max-width:100%;font-size:17px!important;padding:10px 26px!important;white-space:nowrap;text-align:center!important;border:2px solid #c9a24a!important;background:rgba(20,16,12,.92)!important;color:#f0c75e!important;min-height:0!important}
@media(max-width:600px){.sgr{flex-wrap:wrap}.sgr .btns{width:100%;justify-content:flex-start}}</style>
