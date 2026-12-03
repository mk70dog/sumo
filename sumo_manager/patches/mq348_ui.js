/* v345 二人相撲の子の抜け道と、一覧の「親が開いていません」(ダルマさん「ここから先に進まない」「子の画面で「終了(トップへ)」がない」→「実施」)
   ①子が「親の iPad が受け付けるのを待っています」/部屋を選ぶ画面のとき、「終了(トップへ)」と「ほかのゲームを選び直す」を出す。
     抜けるとき、まだ受け付けられていなければ guest.json を空(gh:-1)に戻す(親があとで開いたとき、勝手に子の部屋が足されないように)。
   ②参加の一覧:親の「いる印」(hb_h.json、1 分ごと)と info.json の時刻のうち新しいほうを「親が最後に動いた」にする(子が書いても Gist の更新時刻は変わるため)。
     10 分以上前なら「親が開いていません」と出し、ボタンを控えめにする。動いているゲームを上に並べる。 */
async function mpGuestLeave(repick){try{if(UI.mpGuest&&MPG.id&&!(typeof mpIsP==='function'&&mpIsP())){await MPT.write(MPG.id,{'guest.json':JSON.stringify({gh:-1,n:-1,ts:Date.now()})});}}catch(e){}
 try{localStorage.removeItem('gsmGuest');}catch(e){}MPG.id=null;MPG.gh=-1;MPG.dk=null;
 quitTop();if(repick){UI.mode='two';UI.mpJoin=1;MPL.st='idle';render();window.scrollTo(0,0);}}
{const g0=mpGuestHTML;mpGuestHTML=function(){let h=g0.apply(this,arguments);try{if(!(typeof mpIsP==='function'&&mpIsP()))h+='<div class="pn mpq"><div class="btns"><button class="btn" onclick="mpGuestLeave(0)">終了(トップへ)</button><button class="btn" onclick="mpGuestLeave(1)">ほかのゲームを選び直す</button></div><p class="kaku mute" style="font-size:12px">親の iPad でこのゲームが開いていないと、先に進みません。</p></div>';}catch(e){}return h;};}
MPT.list=async function(){
 const raw=async f=>{if(!f||!f.raw_url)return '';try{return await (await fetch(f.raw_url,{cache:'no-store'})).text();}catch(e){return '';}};
 let L=[];
 if(this.mock){for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);const m=/^mpmock_([a-z0-9]+)$/.exec(k);if(!m)continue;let f={};try{f=await this.read(m[1]);}catch(e){continue;}
   const info=mpJ(f['info.json']||localStorage.getItem('mpmock_'+m[1]+'_info.json'));const hb=mpJ(f['hb_h.json']||localStorage.getItem('mpmock_'+m[1]+'_hb_h.json'));
   L.push({id:m[1],up:Math.max(info.ts||0,hb.ts||0),info:info,guest:mpJ(f['guest.json'])});}}
 else{const r=await fetch('https://api.github.com/gists?per_page=50&t='+Date.now(),{headers:this.h(),cache:'no-store'});
  if(r.status===401)throw new Error('GitHub の鍵が使えません');if(!r.ok)throw new Error('GitHub を読めませんでした('+r.status+')');
  const G0=(await r.json()).filter(g=>g&&g.description==='Grand Sumo Manager 二人相撲'&&g.files&&g.files['world.txt']).sort((a,b)=>Date.parse(b.updated_at)-Date.parse(a.updated_at)).slice(0,8);
  L=await Promise.all(G0.map(async g=>{const info=mpJ(await raw(g.files['info.json']));const hb=mpJ(await raw(g.files['hb_h.json']));
   return {id:g.id,up:Math.max(info.ts||0,hb.ts||0)||Date.parse(g.updated_at)||0,info:info,guest:mpJ(await raw(g.files['guest.json']))};}));}
 const now=Date.now();L.forEach(g=>{g.live=now-g.up<600000;});
 return L.sort((a,b)=>(b.live-a.live)||(b.up-a.up)).slice(0,5);};
mpListHTML=function(){if(!mpTok()&&!MPT.mock)return '';
 if(MPL.st==='idle')setTimeout(mpListLoad,0);
 let b='';
 if(MPL.st==='idle'||MPL.st==='load')b='<p>探しています…</p>';
 else if(MPL.st==='err')b='<p class="shu">'+esc(MPL.err)+'</p>';
 else if(!MPL.L.length)b='<p>この GitHub には、二人相撲のゲームが見つかりませんでした。</p>';
 else b=MPL.L.map(g=>{const i=g.info||{};const joined=(g.guest&&g.guest.gh>0);const fresh=g.live&&!joined;
  const st=joined?'子:'+esc(i.gn||'参加済み'):'相手を待っています';
  return '<div class="mpg'+(g.live?'':' mpoff')+'"><div class="t"><b>'+esc(i.hn||'部屋名不明')+'(親)'+(fresh?'<span class="new">新</span>':'')+'</b><small>'+(i.when?esc(i.when)+' ・ ':'')+'親が最後に動いた:'+mpAgo(g.up)+' ・ '+st+(g.live?'':' ・ <span class="off">親が開いていません</span>')+'</small></div><button class="btn main" onclick="mpJoin(\''+esc(g.id)+'\')">'+(joined?'入り直す':'参加する')+'</button></div>';}).join('');
 return '<div class="mpls"><h4>この GitHub にある二人相撲 <button class="btn sm" onclick="MPL.st=\'idle\';render()">もう一度探す</button></h4><p class="sub">同じ GitHub の鍵で作られたゲームです。押すと子として参加します。親の iPad でそのゲームが開いているときに選んでください。</p>'+b+'<div class="or">見つからないときは、親の画面の合言葉を入れてください</div></div>';};
(function(){const st=document.createElement('style');st.textContent='.mpg.mpoff{opacity:.6}.mpg.mpoff .btn{background:#2a241c!important}.mpg .off{color:#e8a24a}.mpq{margin-top:10px}';document.head.appendChild(st);})();
