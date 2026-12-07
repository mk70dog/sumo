// Sumo Manager のオフライン用(サービスワーカー)。v38 から。
// ネットにつながっているときはいつもネットの最新を使い、取れたものを保存しておく。つながらないときだけ保存したものを出す。
// Sumo Manager のファイル(入口・設定・sumo_manager/ の中。見本 samples/ は除く)だけを扱い、judge/ などほかには何もしない。
const CACHE='sumo-manager-1';
const BASE=new URL('./',self.location).pathname; // 例:/sumo/
const mine=p=>p===BASE||p===BASE+'index.html'||p===BASE+'manifest.webmanifest'||(p.startsWith(BASE+'sumo_manager/')&&!p.startsWith(BASE+'sumo_manager/samples/'));
const key=u=>{const x=new URL(u,self.location);return x.origin+x.pathname;};
self.addEventListener('install',e=>{e.waitUntil((async()=>{const c=await caches.open(CACHE);
 const list=[BASE,BASE+'index.html',BASE+'manifest.webmanifest',BASE+'sumo_manager/index.html',BASE+'sumo_manager/latest.json',BASE+'sumo_manager/img/icon180.png',BASE+'sumo_manager/img/icon512.png'];
 for(const u of list){try{const r=await fetch(u,{cache:'no-store'});if(r.ok)await c.put(key(u),r);}catch(_){}}
 try{const j=await (await fetch(BASE+'sumo_manager/latest.json',{cache:'no-store'})).json();if(j&&j.file){const u=BASE+'sumo_manager/'+j.file;if(await c.match(key(u)))throw 0;const r=await fetch(u,{cache:'no-store'});if(r.ok){await c.put(key(u),r);await keep2(c);}}}catch(_){}
 await self.skipWaiting();})());});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('sumo-manager-')&&k!==CACHE)await caches.delete(k);await self.clients.claim();})());});
/* v457 のあと(2026-12-07):番号つきの本体 sumo_manager_vNNN.html は一度出したら中身を変えないので、保存があればそれを出す(毎回 53MB を取り直さない)。
   ダルマさん「普通に終了して再度タップするとこの表示が出て待たされる」。保存するのは新しい 2 版まで。入口・latest.json・絵などは今までどおりネットを先に見る。 */
const VER=/\/sumo_manager\/sumo_manager_v(\d+)\.html$/;
async function keep2(c){try{const ks=(await c.keys()).map(r=>r.url).filter(x=>VER.test(new URL(x).pathname));
 ks.sort((x,y)=>(+new URL(y).pathname.match(VER)[1])-(+new URL(x).pathname.match(VER)[1]));for(const k of ks.slice(2))await c.delete(k);}catch(_){}}
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);if(u.origin!==self.location.origin||!mine(u.pathname))return;
 if(VER.test(u.pathname)){e.respondWith((async()=>{const c=await caches.open(CACHE);const m=await c.match(key(q.url));if(m)return m;
  const r=await fetch(q,{cache:'no-store'});if(r.ok&&r.type==='basic'){const r2=r.clone();e.waitUntil(c.put(key(q.url),r2).then(()=>keep2(c)).catch(()=>{}));}return r;})());return;}
 e.respondWith((async()=>{const c=await caches.open(CACHE);
  try{const r=await fetch(q,{cache:'no-store'});if(r.ok&&r.type==='basic')c.put(key(q.url),r.clone());return r;}
  catch(err){const m=await c.match(key(q.url));if(m)return m;if(q.mode==='navigate'){const i=await c.match(key(BASE+'index.html'))||await c.match(key(BASE));if(i)return i;}throw err;}})());});
