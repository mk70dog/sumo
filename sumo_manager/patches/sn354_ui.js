/* v351 二人相撲の同期を 2 台で 1 時間 50 回までに(ダルマさん「同期は1時間で2台で100回で制限がかかるため最小限にする 手動同期ボタンを追加」→「2台で同期回数を1時間50回にする」)
   ・数えるのは GitHub の API(api.github.com/gists)への読み書き。1 台 1 時間 25 回を目安にする(2 台で 50 回)。この iPad の分を localStorage(gsmSyncLog)に時刻で残す。
   ・自動で読むのは「待っているとき」だけ:親は「準備できた」のあと・子の参加待ち、子は「準備できた」のあと・受け付け待ち。始めたとき 1 回、そのあと 2 分ごとに最大 5 回。
     この 1 時間で 22 回をこえたら自動はやめて「同期する」だけにする。自分が決めているあいだ・アプリが裏にあるときは読まない。
   ・帯の右に「⟳ 同期する」(押すと 1 回すぐ読む。待っていれば自動の残りも 5 回に戻す)と「最後に同期 ○:○ ・ この 1 時間 ○/25 回」。
   ・いる印(hb_h/hb_g)は書かない。「相手の iPad が開いていないようです」は出さない(印がないため)。参加の一覧の「親が開いていません」は 60 分動きがないとき。
   ・テスト用の受け渡し(#mpmock)は前のまま(数えるのと帯の表示だけ)。 */
const SYN={lim:25,auto:22,iv:120000,n0:5};
function synLog(){try{return JSON.parse(localStorage.getItem('gsmSyncLog')||'[]');}catch(e){return [];}}
function synCount(){const t=Date.now()-3600000;return synLog().filter(x=>x>t).length;}
function synAdd(){try{const t=Date.now()-3600000;const L=synLog().filter(x=>x>t);L.push(Date.now());localStorage.setItem('gsmSyncLog',JSON.stringify(L));}catch(e){}}
{const f0=window.fetch.bind(window);window.fetch=function(u,o){try{const s=typeof u==='string'?u:(u&&u.url)||'';if(/^https:\/\/api\.github\.com\/gists/.test(s))synAdd();}catch(e){}return f0(u,o);};}
function mpWaiting(){if(UI.mpGuest){if(!MPG.id)return false;return MPG.gh<0||!(typeof mpIsP==='function'&&mpIsP())||!!MPG.ready;}
 const m=G&&G.mp;if(!m||m.role!=='host'||!m.id)return false;return m.gh<0||!!m.hReady;}
MP.autoLeft=SYN.n0;MP.wasW=false;MP.first=true;MP.lastSync=0;
function mpAutoOK(){if(synCount()>=SYN.auto)return false;if(MP.first)return true;const w=mpWaiting();if(w&&!MP.wasW)MP.autoLeft=SYN.n0;MP.wasW=w;return w&&MP.autoLeft>0;}
{const t0=mpTick;mpTick=async function(){if(MPT.mock)return t0.apply(this,arguments);
  if(!MP._man){if(typeof document!=='undefined'&&document.visibilityState==='hidden'){mpSched();return;}
   if(!mpAutoOK()){mpSched();return;}if(!MP.first)MP.autoLeft--;}
  MP.first=false;const r=await t0.apply(this,arguments);MP.lastSync=Date.now();MP.wasW=mpWaiting();try{if(!UI.title)render();}catch(e){}return r;};}
{const iv0=mpIvNow;mpIvNow=function(){if(MPT.mock)return iv0();const f=MP.fail;const k=f<=0?1:f===1?2:4;return SYN.iv*k;};}
{const s0=mpStart;mpStart=function(){MP.first=true;MP.autoLeft=SYN.n0;return s0.apply(this,arguments);};}
async function mpSyncNow(){if(MP.busy)return;if(mpWaiting())MP.autoLeft=SYN.n0;MP._man=1;try{await mpTick();}finally{MP._man=0;}}
/* 準備できたを押したら、待つ状態になるので自動の残りを戻し、すぐ 1 回読む(親の mpHostReady は前から mpTick を呼ぶ) */
{const g0=mpGuestReady;mpGuestReady=async function(v){const r=await g0.apply(this,arguments);if(v&&!MPT.mock){MP.autoLeft=SYN.n0;MP.wasW=true;mpSched();}return r;};}
/* いる印は書かない */
{const hb0=mpHb;mpHb=async function(){if(MPT.mock)return hb0.apply(this,arguments);};}
{const r0=MPT.read;MPT.read=async function(id){const o=await r0.apply(this,arguments);if(!this.mock)MP.peerHb=0;return o;};}
/* 帯の「同期する」 */
function synHTML(){if(!((UI.mpGuest&&MPG.id)||(G&&G.mp&&G.mp.role==='host'&&G.mp.id)))return '';const n=synCount();const t=MP.lastSync||MP.lastRx;
 const d=t?new Date(t):null;const hm=d?('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2):'—';
 const man=n>=SYN.auto?'<b class="synw">回数が多いので手動にしています ・ </b>':(!MPT.mock&&!mpWaiting()?'':'');
 return '<span class="sync"><small>'+man+'最後に同期 '+hm+' ・ この 1 時間 '+n+'/'+SYN.lim+' 回</small><button onclick="event.stopPropagation();mpSyncNow()"'+(MP.busy?' disabled':'')+'>⟳ 同期する</button></span>';}
{const b0=mpBar;mpBar=function(){let h=b0.apply(this,arguments);try{const s=synHTML();if(s){const i=h.indexOf('<span class="mpt">');if(i>=0)h=h.slice(0,i)+s+h.slice(i);}}catch(e){}return h;};}
(function(){const st=document.createElement('style');st.textContent='.mpb .sync{margin-left:auto;display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap}.mpb .sync button{background:#c9a24a;color:#1a140c;border:none;border-radius:14px;padding:3px 12px;font-weight:700;font-size:12px;cursor:pointer}.mpb .sync button[disabled]{opacity:.5}.mpb .sync small{color:#cfd8e3;font-size:11px}.mpb .sync .synw{color:#ffcf6a;font-weight:700}.mpb .mpt{display:none}';document.head.appendChild(st);})();
/* 親が「準備できた」を押したとき・取り消したときは、様子(host.json)だけ書く(ゲームのデータは進めたときに書く。前は毎回データも書いていた) */
async function mpWriteHostOnly(){const m=G.mp;await MPT.write(m.id,{'host.json':JSON.stringify({n:m.n,ready:m.hReady?1:0,act:m.act||'',gh:m.gh,dkno:m.dkno||'',ts:Date.now()})});}
{const hr0=mpHostReady;mpHostReady=function(k){if(MPT.mock)return hr0.apply(this,arguments);
  if(k==='doNext'&&G.ev&&G.ev.length){return MP_ORIG.doNext();}
  const m=G.mp;m.act=k;m.hReady=1;m.since=Date.now();save();render();mpWriteHostOnly().catch(e=>{MP.err=String(e.message||e);render();});MP.autoLeft=SYN.n0;MP.wasW=true;mpTick();};}
{const c0=mpCancel;mpCancel=function(){if(MPT.mock)return c0.apply(this,arguments);const m=G.mp;m.act=null;m.hReady=0;save();render();mpWriteHostOnly().catch(()=>{});};}
