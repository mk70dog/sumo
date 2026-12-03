/* v356 二人相撲の同期を Firebase Realtime Database でも(ダルマさん:aslsk アプリからの伝言「Firebase 同期の共用」→見本 samples/fbsync359_*→「実施」)
   ・aslsk と同じ Firebase プロジェクト(aslsk-sync)。置き場所は /sumo/<ルーム鍵>/ 。SDK は読み込まず REST と EventSource だけ。
   ・匿名ログイン:identitytoolkit の signUp → idToken(1 時間)。refreshToken は localStorage(gsmFb_rt)。securetoken で更新し、だめなら signUp し直す。
   ・1 つのゲーム = /sumo/<ルーム鍵>/g/<ゲーム番号>/ 。ゲーム番号は "fz" + 16 文字(Gist の番号は 0-9a-f だけなので見分けられる)。
       h:親が書く様子(host.json) c:子が書く様子と変えたところ(guest.json) i:部屋の名前・日付(info.json) w:ゲームのデータ(world.txt)
     親と子で書く場所を分けるので、上書きし合わない。
   ・受け取り:相手の様子だけを EventSource でつなぎっぱなしにする(親は c、子は h)。変わったら、すぐ 1 回読みにいく(小さい h と c だけ。w は週が変わったときだけ)。
     画面に戻ったら(visibilitychange)つなぎ直し、20 秒ごとに、つながっているかも確かめる。念のための読みは 60 秒ごと(失敗したら 10〜60 秒でやり直し)。
   ・「1 時間 25 回」の数えと「同期する」ボタンは、Firebase のゲームでは出さない(Gist のゲームは前のまま)。
   ・ルールは /$app/$room(auth != null かつ ルーム鍵 20 文字以上)。テストモードのルールにはしない。Cloud Storage は使わない。
   ・設定:「⚙ 設定」のいちばん上「二人相撲の同期」。ルーム鍵はふだん ●●● で隠す。設定ファイル(gsm_gist_settings)の書き出し・読み込みにも入れる。
     この端末に sumo のルーム鍵がなく、aslsk のルーム鍵(aslsk_fb_room。同じ github.io なので見える)があれば、それを使う。
   ・新弟子が消える件(親との通信不具合):子が決めたこと(勧誘・スタッフ・稽古など)は、変えて 2 秒後に親へ送る(Gist のゲームは、新弟子とスタッフのときだけ・1 分に 1 回まで)。
     それでも親が先に週を進めたときは、入門を決めた新弟子を新しい週に移す(候補の一覧に残っていれば。支度金はいちばん安い額を差し引く=推定)。 */
const FB={tok:'',exp:0,pend:null,es:null,esKey:'',live:false,lastEv:0,err:'',last:{},st:'',kick:null,infoAt:0};
const FB_DEF={url:'https://aslsk-sync-default-rtdb.asia-southeast1.firebasedatabase.app',key:'AIzaSyBKatLIAv3gF6C8VkQuZ92LyzxEFbGGjRY'};/* API キーは公開してよい値。守りはルーム鍵 */
function fbRaw(k){try{return localStorage.getItem('gsmFb_'+k)||'';}catch(e){return '';}}
function fbAsl(){try{return localStorage.getItem('aslsk_fb_room')||'';}catch(e){return '';}}
function fbGet(k){let v=fbRaw(k);if(!v&&k==='room'&&fbRoomOK(fbAsl()))v=fbAsl();return v||FB_DEF[k]||'';}
function fbSet(k,v){try{if(v==null||v==='')localStorage.removeItem('gsmFb_'+k);else localStorage.setItem('gsmFb_'+k,String(v));}catch(e){}}
function fbRoomOK(r){r=String(r||'');return r.length>=20&&!/[.$#\[\]\/\s]/.test(r);}
function fbUrl(){let u=String(fbGet('url')).trim().replace(/\/+$/,'');if(u&&!/^https:\/\//.test(u))u='https://'+u.replace(/^http:\/\//,'');return u;}
function fbReady(){return !!(fbUrl()&&fbGet('key')&&fbRoomOK(fbGet('room')));}
function fbMode(){let m='';try{m=localStorage.getItem('gsmSyncMode')||'';}catch(e){}if(m!=='fb'&&m!=='gist')m=fbReady()?'fb':'gist';return m;}
function fbOn(){return fbMode()==='fb'&&fbReady();}
function fbIsId(id){return typeof id==='string'&&/^fz[a-z0-9]{8,}$/.test(id);}
function fbCurId(){if(typeof UI!=='undefined'&&UI.mpGuest)return MPG.id;return (typeof G!=='undefined'&&G&&G.mp&&G.mp.role==='host')?G.mp.id:null;}
function fbCur(){return fbIsId(fbCurId());}
function fbRnd(n,a){a=a||'abcdefghijkmnpqrstuvwxyz23456789';const r=new Uint32Array(n);try{crypto.getRandomValues(r);}catch(e){for(let i=0;i<n;i++)r[i]=Math.floor(Math.random()*4e9);}let s='';for(let i=0;i<n;i++)s+=a[r[i]%a.length];return s;}
function fbBase(){return fbUrl()+'/sumo/'+encodeURIComponent(fbGet('room'));}
/* ログイン(匿名) */
function fbAuth(force){if(force){FB.tok='';FB.exp=0;}
 if(FB.tok&&Date.now()<FB.exp-120000)return Promise.resolve(FB.tok);if(FB.pend)return FB.pend;
 const key=encodeURIComponent(fbGet('key')),rt=fbRaw('rt');
 const ref=rt?fetch('https://securetoken.googleapis.com/v1/token?key='+key,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:'grant_type=refresh_token&refresh_token='+encodeURIComponent(rt)})
   .then(r=>{if(!r.ok)throw new Error('token '+r.status);return r.json();}).then(j=>({t:j.id_token,r:j.refresh_token,e:+j.expires_in})):Promise.reject(new Error('no rt'));
 FB.pend=ref.catch(()=>fetch('https://identitytoolkit.googleapis.com/v1/accounts:signUp?key='+key,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({returnSecureToken:true})})
   .then(r=>r.json().catch(()=>({})).then(j=>{if(!r.ok||!j.idToken)throw new Error('Firebase にログインできませんでした(401)'+((j.error&&j.error.message)?' '+j.error.message:''));return {t:j.idToken,r:j.refreshToken,e:+j.expiresIn};})))
  .then(x=>{FB.tok=x.t;FB.exp=Date.now()+(x.e||3600)*1000;if(x.r)fbSet('rt',x.r);FB.pend=null;return x.t;},e=>{FB.pend=null;FB.err=String(e.message||e);throw e;});
 return FB.pend;}
/* 読み書き(p はルーム鍵の下の場所) */
async function fbReq(m,p,body,q){if(!fbReady())throw new Error('ルーム鍵がありません(⚙ 設定の「二人相撲の同期」)');
 for(let i=0;i<2;i++){const t=await fbAuth(i>0);
  const o={method:m,cache:'no-store'};if(body!==undefined){o.headers={'Content-Type':'application/json'};o.body=JSON.stringify(body);}
  let r;try{r=await fetch(fbBase()+p+'.json?'+(q?q+'&':'')+'auth='+encodeURIComponent(t),o);}catch(e){throw new Error('Failed to fetch');}
  if(r.status===401&&i===0)continue;
  if(!r.ok){FB.err='('+r.status+')';throw new Error(r.status===401||r.status===403?'Firebase に断られました('+r.status+')':'Firebase を読めませんでした('+r.status+')');}
  FB.err='';const tx=await r.text();return tx?JSON.parse(tx):null;}}
/* 受け渡し(MPT)を、ゲーム番号で Firebase と Gist に分ける */
const FBK={'host.json':'h','guest.json':'c','info.json':'i','world.txt':'w'};
const fbK=k=>FBK[k]||String(k).replace(/[.$#\[\]\/]/g,'_');
{const R0=MPT.read.bind(MPT),W0=MPT.write.bind(MPT),C0=MPT.create.bind(MPT),L0=MPT.list.bind(MPT);
 MPT.read=async function(id){if(!fbIsId(id))return R0(id);const g='/g/'+id;
  const [h,c]=await Promise.all([fbReq('GET',g+'/h'),fbReq('GET',g+'/c')]);
  if(h==null&&c==null)throw new Error('ゲームが見つかりません');
  const f={};if(h!=null)f['host.json']=String(h);if(c!=null)f['guest.json']=String(c);
  let p=null;Object.defineProperty(f,'world.txt',{enumerable:true,configurable:true,get(){return p||(p=fbReq('GET',g+'/w').then(v=>v==null?'':String(v)));}});
  MP.peerHb=0;return f;};
 MPT.write=async function(id,files){if(!fbIsId(id))return W0(id,files);files=Object.assign({},files);
  try{if(files['host.json']&&G&&G.mp&&G.mp.role==='host'&&(id===G.mp.id||!G.mp.id)&&typeof mpInfo==='function'){const i=mpInfo();if(i){files['info.json']=i;FB.infoAt=Date.now();}}}catch(e){}
  const o={};for(const k in files)o[fbK(k)]=files[k]==null?null:String(files[k]);
  await fbReq('PATCH','/g/'+id,o);};
 MPT.create=async function(files){if(this.mock||!fbOn())return C0(files);const id='fz'+fbRnd(16);await MPT.write(id,files);return id;};
 MPT.list=async function(){if(this.mock||!fbOn())return L0();
  const ids=Object.keys((await fbReq('GET','/g',undefined,'shallow=true'))||{}).filter(fbIsId);
  const L=(await Promise.all(ids.map(async id=>{try{const [i,c,h]=await Promise.all([fbReq('GET','/g/'+id+'/i'),fbReq('GET','/g/'+id+'/c'),fbReq('GET','/g/'+id+'/h')]);
    const info=mpJ(i),hj=mpJ(h);if(!info.hn&&!h)return null;return {id:id,up:Math.max(info.ts||0,hj.ts||0),info:info,guest:mpJ(c)};}catch(e){return null;}}))).filter(Boolean);
  const now=Date.now();L.forEach(g=>{g.live=now-g.up<3600000;});
  return L.sort((a,b)=>(b.live-a.live)||(b.up-a.up)).slice(0,5);};}
/* 相手の様子を、つなぎっぱなしで待つ */
function fbWant(){if(!MP.on||!fbCur())return '';if(typeof document!=='undefined'&&document.visibilityState==='hidden')return '';
 const id=fbCurId();if(UI.mpGuest)return '/g/'+id+'/h';return '/g/'+id+'/c';}
function fbClose(){if(FB.es){try{FB.es.close();}catch(e){}}FB.es=null;FB.esKey='';FB.live=false;}
function fbKick(){if(FB.kick)return;FB.kick=setTimeout(function k(){FB.kick=null;if(!MP.on)return;if(MP.busy){FB.kick=setTimeout(k,800);return;}mpTick();},300);}
function fbStream(force){const want=fbWant();
 if(!want){if(FB.es)fbClose();return;}
 if(!force&&FB.es&&FB.esKey===want&&FB.es.readyState!==2&&!(FB.lastEv&&Date.now()-FB.lastEv>75000&&FB.es.readyState===1))return;
 fbClose();FB.esKey=want;FB.lastEv=Date.now();
 fbAuth().then(t=>{if(FB.esKey!==want)return;let es;try{es=new EventSource(fbBase()+want+'.json?auth='+encodeURIComponent(t));}catch(e){FB.err=String(e.message||e);return;}FB.es=es;
  const on=ev=>es.addEventListener(ev,m=>{FB.lastEv=Date.now();FB.live=true;let d=null;try{d=JSON.parse(m.data);}catch(e){return;}
   const v=d&&d.data!=null?(typeof d.data==='string'?d.data:JSON.stringify(d.data)):'';if(FB.last[want]!==v){FB.last[want]=v;fbKick();}});
  on('put');on('patch');
  es.addEventListener('keep-alive',()=>{FB.lastEv=Date.now();FB.live=true;});
  es.addEventListener('auth_revoked',()=>{fbClose();fbAuth(true).then(()=>fbStream(true)).catch(()=>{});});
  es.addEventListener('cancel',()=>{FB.err='読み取りを断られました(ルーム鍵・ルールを確認)';fbClose();});
  es.onerror=()=>{FB.live=false;};
 }).catch(e=>{FB.err=String(e.message||e);});}
setInterval(()=>{try{if(fbWant())fbStream();else if(FB.es)fbClose();}catch(e){}},20000);
if(typeof document!=='undefined')document.addEventListener('visibilitychange',()=>{try{if(document.visibilityState==='visible'){if(fbWant()){fbStream(true);fbKick();}}else fbClose();}catch(e){}});
/* 進めかた:Firebase のゲームは回数を数えない。読みは 60 秒ごと(念のため)と、相手が変わったとき */
{const t0=mpTick;mpTick=async function(){if(!fbCur())return t0.apply(this,arguments);const m0=MP._man;MP._man=1;
  try{return await t0.apply(this,arguments);}finally{MP._man=m0;try{fbStream();}catch(e){}
   try{if(!UI.mpGuest&&G&&G.mp&&G.mp.id&&Date.now()-FB.infoAt>600000&&typeof mpInfo==='function'){FB.infoAt=Date.now();const i=mpInfo();if(i)fbReq('PATCH','/g/'+G.mp.id,{i:i}).catch(()=>{});}}catch(e){}}};}
{const iv0=mpIvNow;mpIvNow=function(){if(!fbCur())return iv0();const f=MP.fail;return f<=0?60000:f===1?10000:f===2?20000:f===3?40000:60000;};}
{const s0=mpStop;mpStop=function(){const r=s0.apply(this,arguments);try{fbClose();}catch(e){}return r;};}
{const h0=synHTML;synHTML=function(){if(fbCur())return '';return h0.apply(this,arguments);};}
/* つながり具合の文を Firebase 向けに */
{const c0=mpConn;mpConn=function(){const x=c0.apply(this,arguments);if(!fbCur())return x;const set='<button class="btn sm" onclick="UI.view=\'sys\';render()">⚙ 設定を開く</button>';
  if(x.k==='key'||x.k==='limit')return Object.assign(x,{k:'key',c:'#f66',t:'Firebase に入れません',d:'ルーム鍵か API キーが違うか、ログインできませんでした。⚙ 設定の「二人相撲の同期」で「テスト」を押して確かめてください。',b:set});
  if(x.k==='nf')return Object.assign(x,{d:'このルーム鍵の中に、このゲームが見つかりません(ルーム鍵を変えた など)。2 台のルーム鍵が同じか確かめてください。子は「終了(トップへ)」から選び直せます。'});
  return x;};}
/* 文:GitHub の鍵 → ルーム鍵 */
{const l0=mpListHTML;mpListHTML=function(){let h=l0.apply(this,arguments);if(!fbOn()||MPT.mock)return h;
  return h.replace('この GitHub にある二人相撲','このルーム鍵にある二人相撲').replace('同じ GitHub の鍵で作られたゲームです。','同じルーム鍵(Firebase)で作られたゲームです。').replace('この GitHub には、','このルーム鍵には、').replace('2 台に同じ GitHub の鍵が入っているか','2 台に同じルーム鍵が入っているか');};}
{const c0=mpCardHost;mpCardHost=function(){const h=c0.apply(this,arguments);return fbCur()?h.replace('同じ GitHub の鍵','同じルーム鍵'):h;};}
{const t0=topHTML;topHTML=function(){const h=t0.apply(this,arguments);if(UI.mode!=='two')return h;return h.replace('GitHub の鍵がまだありません。','同期の設定がまだありません(Firebase のルーム鍵か、GitHub の鍵)。');};}
/* --- 子:決めたことを、すぐ親へ送る(新弟子が消えないように) --- */
const FBP={t:null,sent:'',last:0};
function mpPushSoon(){if(!(UI.mpGuest&&MPG.id&&!MPT.mock&&typeof mpIsP==='function'&&mpIsP()&&MPX.base))return;if(FBP.t)clearTimeout(FBP.t);FBP.t=setTimeout(mpPushNow,2000);}
async function mpPushNow(){FBP.t=null;if(!(UI.mpGuest&&MPG.id&&mpIsP()&&MPX.base))return;if(MP.busy){FBP.t=setTimeout(mpPushNow,1500);return;}
 let ops;try{ops=mpDiff(MPX.base,mpCanon(),[],[]);}catch(e){return;}const s=JSON.stringify(ops)+'|'+MPG.ready;if(s===FBP.sent||(!ops.length&&!FBP.sent))return;
 if(!fbIsId(MPG.id)){const imp=ops.some(op=>{const p=op[1]||[];return (p[0]==='R'&&p.length===2&&op[0]==='s')||(p[0]==='P'&&p[2]==='staff');});if(!imp)return;
  const w=60000-(Date.now()-FBP.last);if(w>0){FBP.t=setTimeout(mpPushNow,w+500);return;}if(typeof synCount==='function'&&synCount()>=SYN.auto)return;}
 FBP.sent=s;FBP.last=Date.now();MP.busy=1;try{await mpGuestSend();MPX.sentK='';}catch(e){FBP.sent='';}finally{MP.busy=0;}}
{const r0=render;render=function(){const x=r0.apply(this,arguments);try{mpPushSoon();}catch(e){}return x;};}
/* それでも親が先に進めたら、入門を決めた新弟子を新しい週に移す */
{const gl0=mpGLoad;mpGLoad=function(w){let rec=[],side=0;
  try{if(UI.mpGuest&&mpIsP()&&MPX.base&&w&&w.n>MPG.n){const cur=mpCanon(),gh=MPG.gh,B=MPX.base.R||{};mpDiff(MPX.base,cur,[],[]).forEach(op=>{const p=op[1]||[];if(p[0]==='P'&&/^(pend|pros|money|news|log|ach|rel|tmp|fin|acc)$/.test(String(p[2])))side++;});for(const id in (cur.R||{})){const r=cur.R[id];if(r&&r.h===gh&&!r.ret&&!B[id])rec.push(r);}}}catch(e){}
  const r=gl0.apply(this,arguments);FBP.sent='';
  if(!rec.length)return r;
  try{if(!mpIsP())return r;const ok=[],ng=[];
   rec.forEach(x=>{if(G.R[x.id])return;const p=(G.pros||[]).find(y=>y&&y.r&&String(y.r.id)===String(x.id));
    if(!p){ng.push(x.real||x.n);return;}
    G.R[x.id]=x;G.pend=G.pend||[];if(!G.pend.includes(x.id))G.pend.push(x.id);G.pros=G.pros.filter(y=>y!==p);try{G.money-=offerCost(p,0);}catch(e){}ok.push((x.real||'')+'(「'+x.n+'」)');});
   if(ok.length||ng.length){const L=Object.assign({ok:0,ng:0},MPX.lost||{});if(ok.length)L.ng=Math.max(0,L.ng-side);
    setTimeout(()=>{try{alertM('つながっていない間に決めたこと','つながっていない間に、親の iPad が週を進めました。'+(ok.length?'入門を決めた新弟子 '+ok.join('・')+' は、新しい週に移しました(支度金はいちばん安い額を差し引きました。推定)。親へ送り直します。':'')+(ng.length?ng.join('・')+' は、候補の一覧からいなくなっていたため、入門は取り消しになりました。':'')+(L.ok?'稽古・接し方などの '+L.ok+' 件は、新しい週にもう一度当てました。':'')+(L.ng?'お金を使うこと・作戦など '+L.ng+' 件は間に合いませんでした。もう一度決めてください。':''));}catch(e){}},120);
    setTimeout(()=>{try{mpPushSoon();}catch(e){}},200);}
  }catch(e){try{sysLog('二人相撲の新弟子を移すとき',e);}catch(x){}}
  return r;};}
/* --- 設定:二人相撲の同期 --- */
function fbMask(s){s=String(s||'');return s?'●'.repeat(Math.min(24,s.length)):'';}
function fbSetHTML(){const m=fbMode(),room=fbGet('room'),asl=!fbRaw('room')&&room;const live=FB.live&&fbCur();
 const st=FB.st?FB.st:(live?'<i></i>つながっています':(fbReady()?'':'<span class="shu">ルーム鍵がまだありません</span>'));
 return '<div class="pn fbset"><h2>二人相撲の同期<span class="sub">'+(m==='fb'?'Firebase(すぐ届く・回数の心配なし)':'GitHub(Gist)')+'</span></h2>'+
 '<div class="fbr"><label>同期のしかた</label><span class="seg"><button class="'+(m==='fb'?'on':'')+'" onclick="fbSetMode(\'fb\')">Firebase</button><button class="'+(m==='gist'?'on':'')+'" onclick="fbSetMode(\'gist\')">GitHub(Gist)</button></span></div>'+
 '<div class="fbr"><label>データベース URL</label><input id="fb_url" value="'+esc(fbGet('url'))+'" autocapitalize="off" autocorrect="off" spellcheck="false"></div>'+
 '<div class="fbr"><label>ウェブ API キー</label><input id="fb_key" value="'+esc(fbGet('key'))+'" autocapitalize="off" autocorrect="off" spellcheck="false"></div>'+
 '<div class="fbr"><label>ルーム鍵</label><input value="'+(room?fbMask(room):'')+'" placeholder="まだありません" readonly><button class="btn sm" onclick="fbRoomNew()">作る</button><button class="btn sm" '+(room?'':'disabled')+' onclick="fbRoomCopy()">コピー</button><button class="btn sm" onclick="fbRoomIn()">入れる</button></div>'+
 '<p class="kaku" style="font-size:12px">2 台の iPad で同じルーム鍵を使います(1 台で「作る」→「コピー」、もう 1 台で「入れる」)。鍵を知っている人は同じ置き場所を読めるので、人に見せないでください。設定ファイルの書き出し・読み込みでも、もう 1 台に移せます。'+(asl?'<br>いまは aslsk と同じルーム鍵を使っています(置き場所は別です)。':'')+'</p>'+
 '<div class="btns"><button class="btn main" onclick="fbSave()">保存してつなぐ</button><button class="btn" onclick="fbTest()">テスト(書いて読む)</button><span class="fbst">'+st+'</span></div></div>';}
function fbRead(){const u=$('#fb_url'),k=$('#fb_key');if(u)fbSet('url',u.value.trim()===FB_DEF.url?'':u.value.trim());if(k)fbSet('key',k.value.trim()===FB_DEF.key?'':k.value.trim());}
function fbReset(){FB.tok='';FB.exp=0;FB.pend=null;FB.last={};fbClose();}
function fbSetMode(v){fbRead();if(v==='fb'&&!fbReady()){alertM('ルーム鍵がありません','先に「作る」か「入れる」でルーム鍵(20 文字以上)を入れてください。');return;}try{localStorage.setItem('gsmSyncMode',v);}catch(e){}FB.st='';render();toast(v==='fb'?'二人相撲は Firebase で同期します':'二人相撲は GitHub(Gist)で同期します');}
function fbRoomNew(){const go=()=>{fbSet('room',fbRnd(24));fbReset();FB.st='';render();toast('ルーム鍵を作りました。「コピー」してもう 1 台に入れてください');};
 if(fbRaw('room')){openM('<h2>ルーム鍵を作り直しますか</h2><p class="kaku">作り直すと、今のルーム鍵で作ったゲームは見えなくなります。もう 1 台にも新しい鍵を入れ直す必要があります。</p><div class="btns"><button class="btn main" onclick="closeM();fbRoomNew._go()">作り直す</button><button class="btn" onclick="closeM()">やめる</button></div>');fbRoomNew._go=go;return;}go();}
function fbRoomCopy(){const r=fbGet('room');try{navigator.clipboard.writeText(r).then(()=>toast('ルーム鍵をコピーしました。人に見せないでください'),()=>fbRoomShow());}catch(e){fbRoomShow();}}
function fbRoomShow(){openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>ルーム鍵</h2><p class="kaku">コピーできなかったので表示します。写したら閉じてください。</p><input readonly style="width:100%;font-size:15px" value="'+esc(fbGet('room'))+'" onclick="this.select()">');}
function fbRoomIn(){openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>ルーム鍵を入れる</h2><p class="kaku">もう 1 台でコピーしたルーム鍵(20 文字以上)を貼り付けてください。</p><input id="fb_room_in" style="width:100%;font-size:15px" autocapitalize="off" autocorrect="off" spellcheck="false"><div class="btns"><button class="btn main" onclick="fbRoomSet($(\'#fb_room_in\').value)">入れる</button></div>');}
function fbRoomSet(v){v=String(v||'').trim();if(!fbRoomOK(v)){alertM('入れられませんでした','ルーム鍵は 20 文字以上で、. $ # [ ] / と空白は使えません。');return;}closeM();fbSet('room',v);fbReset();try{localStorage.setItem('gsmSyncMode','fb');}catch(e){}FB.st='';render();toast('ルーム鍵を入れました');}
function fbHM(){const d=new Date();return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2);}
async function fbTest(){fbRead();fbReset();if(!fbReady()){FB.st='<span class="shu">URL・API キー・ルーム鍵(20 文字以上)を入れてください</span>';render();return;}
 FB.st='ためしています…';render();const v='test '+Date.now();
 try{await fbReq('PUT','/_test',v);const b=await fbReq('GET','/_test');if(b!==v)throw new Error('書いたものと読んだものが違います');FB.st='<i></i>つながりました(テスト OK '+fbHM()+')';}
 catch(e){FB.st='<span class="shu">だめでした:'+esc(String(e.message||e))+'</span>';}
 render();try{if(MP.on&&fbCur()){fbStream(true);fbKick();}}catch(e){}}
function fbSave(){fbRead();if(!fbReady()){alertM('まだつなげません','ルーム鍵がありません。「作る」か「入れる」で入れてください。');return;}try{localStorage.setItem('gsmSyncMode','fb');}catch(e){}fbTest();}
{const b0=setBody;setBody=function(){return fbSetHTML()+b0.apply(this,arguments);};}
/* 設定ファイル(書き出し・読み込み)にルーム鍵も */
gistExport=function(){const o={type:'gsm_gist_settings',version:2,exportedAt:new Date().toISOString(),gistToken:mpTok(),gistId:(G&&G.mp&&G.mp.id)||(mpJ(localStorage.getItem('gsmGuest')).id)||'',
  fbUrl:fbGet('url'),fbKey:fbGet('key'),fbRoom:fbRoomOK(fbGet('room'))?fbGet('room'):'',syncMode:fbMode()};
 const b=new Blob([JSON.stringify(o,null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='gsm_gist_settings.json';document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},500);
 toast('書き出しました。鍵が入っているので、人に渡さないでください');};
{const a0=gistApply;gistApply=function(txt){let o=null;try{o=JSON.parse(txt);}catch(e){}
  if(o&&typeof o==='object'&&fbRoomOK(o.fbRoom)){fbSet('room',o.fbRoom);if(o.fbUrl)fbSet('url',o.fbUrl===FB_DEF.url?'':o.fbUrl);if(o.fbKey)fbSet('key',o.fbKey===FB_DEF.key?'':o.fbKey);
   try{localStorage.setItem('gsmSyncMode',o.syncMode==='gist'?'gist':'fb');}catch(e){}fbReset();
   const tok=String(o.gistToken||o.token||'').trim();if(/^(ghp_|github_pat_)\S+$/.test(tok))return a0.apply(this,arguments);
   alertM('ルーム鍵を読み込みました','二人相撲の同期(Firebase)のルーム鍵を保存しました。');render();return;}
  return a0.apply(this,arguments);};}
{const k0=gistKeyHTML;gistKeyHTML=function(){let h=k0.apply(this,arguments);if(fbRoomOK(fbGet('room')))h=h.replace('disabled onclick="gistExport()"','onclick="gistExport()"');return h;};}
(function(){const st=document.createElement('style');st.textContent='.fbset .fbr{display:flex;align-items:center;gap:8px;margin:6px 0;flex-wrap:wrap}.fbset .fbr>label{width:9em;font-size:13px;color:#cbbd9f}.fbset input{flex:1;min-width:12em;background:#0f0c09;color:#efe4cc;border:1px solid #5a4a30;border-radius:6px;padding:5px 8px;font-size:13px}.fbset .seg{display:inline-flex}.fbset .seg button{background:#211a12;color:#cbbd9f;border:1px solid #5a4a30;padding:4px 12px;font-size:13px;cursor:pointer}.fbset .seg button.on{background:#c9a24a;color:#1a140c;font-weight:700}.fbst{margin-left:8px;font-size:12px;color:#8fd08f}.fbst i{display:inline-block;width:9px;height:9px;border-radius:50%;background:#4caf50;margin-right:4px}';document.head.appendChild(st);})();
