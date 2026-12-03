/* v349 二人相撲の同期を最小限に(ダルマさん「2人相撲の同期を最小限にする」→「実施」)
   前:5 秒ごとに受け渡しの Gist を丸ごと読んでいた(ゲームのデータ world.txt が 1 回 約 230〜370KB)。
   ①ゲームのデータは別の Gist(説明「Grand Sumo Manager 二人相撲(データ)」)に置き、受け渡しの Gist には wid.json(そのデータの Gist の番号)だけ。
     ふだん読むのは小さい受け渡しの Gist だけ。ゲームのデータは、使うとき(親が進めて番号が変わったとき・参加したとき)だけ読む。
     前の形(world.txt が受け渡しの Gist にある)のゲームは、親が v349 で次に書くときに自動で新しい形に移す(受け渡しの Gist の world.txt は消す)。
   ②読むときは前に受け取った印(ETag)を付け、変わっていなければ中身を送ってもらわない(304。GitHub の回数の上限にも数えられない)。
   ③読みにいく間隔:相手を待っているとき(親:準備できた・子の参加待ち/子:準備できた・受け付け待ち)は 5 秒、ほかは 20 秒。アプリが裏にあるときは読まない。
   ④いる印は 1 分ごと → 2 分半ごと(「開いていないようです」は今までどおり 5 分、一覧の「親が開いていません」は 10 分)。
   テスト用の受け渡し(#mpmock)は前のまま。 */
const MPS={st:{},w:{}};
{const R0=MPT.read.bind(MPT),W0=MPT.write.bind(MPT),C0=MPT.create.bind(MPT);
 const api='https://api.github.com/gists';
 async function ghGet(id,c){const hd=MPT.h();if(c&&c.etag&&c.files)hd['If-None-Match']=c.etag;
  const r=await fetch(api+'/'+id+'?v=2',{headers:hd,cache:'no-store'});
  if(r.status===304&&c&&c.files)return {files:c.files,etag:c.etag,same:1};
  if(r.status===404)throw new Error('ゲームが見つかりません');if(!r.ok)throw new Error('読めませんでした('+r.status+')');
  const j=await r.json(),out={};for(const k in j.files){const f=j.files[k];out[k]=f.truncated?await (await fetch(f.raw_url,{cache:'no-store'})).text():f.content;}
  return {files:out,etag:r.headers.get('ETag')||''};}
 async function ghPatch(id,files){const w={};for(const k in files)w[k]=files[k]===null?null:{content:files[k]};
  const r=await fetch(api+'/'+id,{method:'PATCH',headers:MPT.h(),body:JSON.stringify({files:w})});if(!r.ok)throw new Error('書けませんでした('+r.status+')');}
 async function ghNew(desc,files){const w={};for(const k in files)w[k]={content:files[k]};
  const r=await fetch(api,{method:'POST',headers:MPT.h(),body:JSON.stringify({description:desc,public:false,files:w})});if(!r.ok)throw new Error('作成できませんでした('+r.status+')');return (await r.json()).id;}
 window.mpWorldGet=async function(wid){const c=MPS.w[wid];const g=await ghGet(wid,c);MPS.w[wid]={etag:g.etag,files:g.files};return g.files['world.txt'];};
 function withInfo(files,id){try{if(files['host.json']&&G&&G.mp&&G.mp.role==='host'&&(!id||id===G.mp.id)&&typeof mpInfo==='function'){const i=mpInfo();if(i)return Object.assign({},files,{'info.json':i});}}catch(e){}return files;}
 MPT.read=async function(id){if(this.mock)return R0(id);
  const g=await ghGet(id,MPS.st[id]);const S=MPS.st[id]=Object.assign(MPS.st[id]||{},{etag:g.etag,files:g.files});
  const f=Object.assign({},g.files);const wid=mpJ(f['wid.json']).wid;S.hasW=!!g.files['world.txt'];
  if(wid&&!S.hasW){S.wid=wid;delete f['world.txt'];let p=null;Object.defineProperty(f,'world.txt',{enumerable:true,configurable:true,get(){return p||(p=mpWorldGet(wid));}});}
  const k=UI.mpGuest?'hb_h.json':'hb_g.json';const v=mpJ(f[k]);MP.peerHb=v&&v.ts||0;return f;};
 MPT.write=async function(id,files){if(this.mock)return W0(id,files);files=withInfo(files,id);
  if(files['world.txt']!=null){const wtxt=files['world.txt'];const rest=Object.assign({},files);delete rest['world.txt'];
   if(!MPS.st[id])try{await MPT.read(id);}catch(e){}
   const S=MPS.st[id]||(MPS.st[id]={});let wid=(G&&G.mp&&G.mp.id===id&&G.mp.wid)||S.wid;
   if(!wid){wid=await ghNew('Grand Sumo Manager 二人相撲(データ)',{'world.txt':wtxt});if(G&&G.mp&&G.mp.id===id){G.mp.wid=wid;try{save();}catch(e){}}rest['wid.json']=JSON.stringify({wid:wid});}
   else{await ghPatch(wid,{'world.txt':wtxt});if(!S.wid||S.hasW)rest['wid.json']=JSON.stringify({wid:wid});}
   S.wid=wid;if(S.hasW){rest['world.txt']=null;S.hasW=false;}
   MPS.w[wid]={etag:'',files:null};
   await ghPatch(id,rest);return;}
  await ghPatch(id,files);};
 MPT.create=async function(files){if(this.mock)return C0(files);files=withInfo(files);const rest=Object.assign({},files);let wid=null;
  if(files['world.txt']!=null){wid=await ghNew('Grand Sumo Manager 二人相撲(データ)',{'world.txt':files['world.txt']});delete rest['world.txt'];rest['wid.json']=JSON.stringify({wid:wid});}
  const id=await ghNew('Grand Sumo Manager 二人相撲',rest);if(wid&&G&&G.mp){G.mp.wid=wid;}MPS.st[id]={wid:wid,hasW:false};return id;};
}
{const d0=mpDec;mpDec=async function(t){if(t&&typeof t.then==='function')t=await t;return d0(t);};}
/* 読みにいく間隔 */
function mpBaseIv(){if(UI.mpGuest){if(!MPG.id)return 20000;if(MPG.gh<0||!(typeof mpIsP==='function'&&mpIsP())||MPG.ready)return 5000;return 20000;}
 const m=G&&G.mp;if(!m)return 20000;if(m.gh<0||m.hReady)return 5000;return 20000;}
{const iv0=mpIvNow;mpIvNow=function(){if(MPT.mock)return iv0();const f=MP.fail;const k=f<=0?1:f===1?3:f===2?6:12;return mpBaseIv()*k;};}
{const t0=mpTick;mpTick=async function(){if(!MPT.mock&&typeof document!=='undefined'&&document.visibilityState==='hidden'){mpSched();return;}return t0.apply(this,arguments);};}
