/* v357 二人相撲(Firebase)の同期をゲームとして最良に(ダルマさん「同期の間隔を最良にする」→「ほぼ同期制限がないのでゲームとして最良にする」→「実施」)
   ①相手が変えた知らせ(EventSource)の中身をそのまま使い、読み直さない(念のための読みのときだけ読みにいく)。
   ②子の決定を親へ送るまで 2 秒 → 1 秒。
   ③念のための読み:つながっているとき 15 秒ごと。失敗したら 5・10・20 秒でやり直す。
   ④「生きています」の合図(keep-alive。Firebase は約 30 秒ごと)が 45 秒来なければつなぎ直す。10 秒ごとに確かめる。
   ⑤いる印:アプリが前に出ている間、30 秒ごとに hb_h(親)/hb_g(子)を書く。相手の印は別の EventSource で受け取る。
     相手の印が 2 分来なければ帯に「○の iPad が開いていないようです」。参加の一覧の「親が最後に動いた」も印から。
   ⑥親:子の iPad が開いていない(印が 3 分来ない)ときは、10 分待たずに 3 分で、子は前の週と同じ設定のまま進める(「ずっと待つ」の設定ならそのまま)。
   GitHub(Gist)のゲームは前のまま。 */
const FB2={es:null,key:'',lastEv:0,peerHb:0,hbAt:0,viaKick:0,own:{},short:0};
/* ① 知らせの中身を使う */
fbKick=function(){if(FB.kick)return;FB.kick=setTimeout(function k(){FB.kick=null;if(!MP.on)return;if(MP.busy){FB.kick=setTimeout(k,500);return;}FB2.viaKick=1;Promise.resolve(mpTick()).finally(()=>{FB2.viaKick=0;});},150);};
function fbLiveFor(id){return !!(FB.es&&FB.es.readyState!==2&&FB.esKey&&FB.esKey.indexOf('/g/'+id+'/')===0&&Date.now()-FB.lastEv<45000&&(FB.esKey in FB.last));}
{const R1=MPT.read;MPT.read=async function(id){let f;
  if(fbIsId(id)&&FB2.viaKick&&fbLiveFor(id)){const pk=/\/c$/.test(FB.esKey)?'guest.json':'host.json',ok=pk==='guest.json'?'host.json':'guest.json';
   f={};const pv=FB.last[FB.esKey];if(pv)f[pk]=pv;
   let own=(FB2.own[id]||{})[ok];if(own==null){const v=await fbReq('GET','/g/'+id+'/'+fbK(ok));own=v==null?null:String(v);(FB2.own[id]=FB2.own[id]||{})[ok]=own;}
   if(own!=null)f[ok]=own;if(!f['host.json']&&!f['guest.json'])return R1.apply(this,arguments);
   const g='/g/'+id;let p=null;Object.defineProperty(f,'world.txt',{enumerable:true,configurable:true,get(){return p||(p=fbReq('GET',g+'/w').then(v=>v==null?'':String(v)));}});}
  else f=await R1.apply(this,arguments);
  if(fbIsId(id)){MP.peerHb=FB2.peerHb;if(f&&!FB2.viaKick){const o=FB2.own[id]=FB2.own[id]||{};const ok=UI.mpGuest?'guest.json':'host.json';if(f[ok]!=null)o[ok]=f[ok];}}
  return f;};}
{const W1=MPT.write;MPT.write=async function(id,files){const r=await W1.apply(this,arguments);if(fbIsId(id)){const o=FB2.own[id]=FB2.own[id]||{};for(const k in files)if(k==='host.json'||k==='guest.json')o[k]=files[k]==null?null:String(files[k]);}return r;};}
/* ② 子の決定を 1 秒で送る */
mpPushSoon=function(){if(!(UI.mpGuest&&MPG.id&&!MPT.mock&&typeof mpIsP==='function'&&mpIsP()&&MPX.base))return;if(FBP.t)clearTimeout(FBP.t);FBP.t=setTimeout(mpPushNow,fbIsId(MPG.id)?1000:2000);};
/* ③ 念のための読み */
{const iv1=mpIvNow;mpIvNow=function(){if(!fbCur())return iv1();const f=MP.fail;return f<=0?15000:f===1?5000:f===2?10000:20000;};}
/* ④⑤ つながりの見張りと、いる印 */
function fbHbWant(){const w=fbWant();if(!w)return '';return w.replace(/\/[hc]$/,UI.mpGuest?'/hb_h':'/hb_g');}
function fbHbClose(){if(FB2.es){try{FB2.es.close();}catch(e){}}FB2.es=null;FB2.key='';}
function fbHbStream(force){const want=fbHbWant();if(!want){if(FB2.es)fbHbClose();return;}
 if(!force&&FB2.es&&FB2.key===want&&FB2.es.readyState!==2&&!(FB2.es.readyState===1&&Date.now()-FB2.lastEv>45000))return;
 fbHbClose();FB2.key=want;FB2.lastEv=Date.now();
 fbAuth().then(t=>{if(FB2.key!==want)return;let es;try{es=new EventSource(fbBase()+want+'.json?auth='+encodeURIComponent(t));}catch(e){return;}FB2.es=es;
  const on=ev=>es.addEventListener(ev,m=>{FB2.lastEv=Date.now();let d=null;try{d=JSON.parse(m.data);}catch(e){return;}const v=+(d&&d.data)||0;if(v>FB2.peerHb){const was=fbPeerAway();FB2.peerHb=v;MP.peerHb=v;if(was)try{if(!UI.title)render();}catch(e){}}});
  on('put');on('patch');es.addEventListener('keep-alive',()=>{FB2.lastEv=Date.now();});
  es.addEventListener('auth_revoked',()=>{fbHbClose();fbAuth(true).then(()=>fbHbStream(true)).catch(()=>{});});
  es.addEventListener('cancel',()=>{fbHbClose();});}).catch(()=>{});}
function fbPeerAway(ms){const gh=UI.mpGuest?MPG.gh:(G&&G.mp&&G.mp.gh);return !!(gh>0&&FB2.peerHb&&Date.now()-FB2.peerHb>(ms||120000));}
async function fbHbWrite(){const id=fbCurId();if(!MP.on||!fbIsId(id))return;if(typeof document!=='undefined'&&document.visibilityState==='hidden')return;
 const o={};o[UI.mpGuest?'hb_g':'hb_h']=Date.now();FB2.hbAt=Date.now();try{await fbReq('PATCH','/g/'+id,o);}catch(e){}}
let fbAwayShown=false;
setInterval(()=>{try{
  if(fbWant()){if(!FB.es||FB.es.readyState===2||(FB.es.readyState===1&&Date.now()-FB.lastEv>45000))fbStream(true);}else if(FB.es)fbClose();
  fbHbStream();
  if(fbWant()&&Date.now()-FB2.hbAt>=29000)fbHbWrite();
  const aw=fbCur()&&fbPeerAway();if(aw!==fbAwayShown){fbAwayShown=aw;if(!UI.title&&!(document.querySelector('#mdl.on')))render();}
 }catch(e){}},10000);
{const s1=mpStart;mpStart=function(){const r=s1.apply(this,arguments);FB2.peerHb=0;FB2.own={};setTimeout(()=>{try{if(fbCur()){fbHbWrite();fbHbStream(true);}}catch(e){}},300);return r;};}
{const s1=mpStop;mpStop=function(){const r=s1.apply(this,arguments);try{fbHbClose();}catch(e){}return r;};}
if(typeof document!=='undefined')document.addEventListener('visibilitychange',()=>{try{if(document.visibilityState==='visible'){if(fbWant()){fbHbWrite();fbHbStream(true);}}else fbHbClose();}catch(e){}});
{const c1=mpConn;mpConn=function(){const x=c1.apply(this,arguments);if(!fbCur()||x.k!=='ok'&&x.k!=='wait'&&x.k!=='away')return x;
  if(fbPeerAway()){const who=UI.mpGuest?'親':'子';const ago=Math.round((Date.now()-FB2.peerHb)/60000);
   return {k:'away',c:'#fc4',t:who+'の iPad が開いていないようです',d:who+'の iPad から '+ago+' 分、なにも届いていません。'+who+'の iPad で二人相撲の画面を開いてもらってください。'+(UI.mpGuest?'':' 子の iPad が閉じているときは、3 分待つと、子の部屋は前の週と同じ設定のまま進みます。'),b:''};}
  return x.k==='away'?Object.assign(x,{k:'ok',c:'#5c5',t:'つながっています',d:'',b:''}):x;};}
/* 参加の一覧:親の印も「動いた時刻」に */
{const L1=MPT.list;MPT.list=async function(){const L=await L1.apply(this,arguments);if(this.mock||!fbOn())return L;
  await Promise.all(L.filter(g=>fbIsId(g.id)).map(async g=>{try{const hb=+(await fbReq('GET','/g/'+g.id+'/hb_h'))||0;if(hb>g.up)g.up=hb;}catch(e){}}));
  const now=Date.now();L.forEach(g=>{g.live=now-g.up<3600000;});return L.sort((a,b)=>(b.live-a.live)||(b.up-a.up));};}
/* ⑥ 子の iPad が閉じていたら 3 分で進める */
{const w1=mpWaitMs;mpWaitMs=function(){const v=w1.apply(this,arguments);FB2.short=0;
  try{if(v>180000&&v!==Infinity&&fbCur()&&!UI.mpGuest&&fbPeerAway(180000)){FB2.short=1;return 180000;}}catch(e){}return v;};}
{const n1=addNews;addNews=function(t){try{if(FB2.short&&typeof t==='string'&&t.indexOf('〔二人相撲〕')===0&&/の準備が \d+ 分間なかったので、/.test(t))t=t.replace(/の準備が \d+ 分間なかったので、/,'の iPad が開いていないようなので、3 分待って');}catch(e){}return n1.apply(this,[t].concat([].slice.call(arguments,1)));};}
