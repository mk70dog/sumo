/* v222 挑戦シナリオ(ダルマさん「1 2 3 5」の 3)。スタート画面の「挑戦」から選ぶ。期限と条件、星 3 つで評価、いちばんよい結果は端末に(sumoChal)。
   部屋は実在の部屋から(弟子の数は 2026 年九州場所の番付)。星の決まりは推定。終わったあとも、そのまま遊び続けられる。 */
(function(){
const CH=[
 {k:'tiny',h:'芝田山',t:'小さな部屋から関取を',d:'弟子 4 人・関取なしの芝田山部屋。5 年(30 場所)のうちに関取を 1 人出す。',lim:30,st:[24,18]},
 {k:'yoko',h:'伊勢ヶ濱',t:'横綱を 2 人',d:'関取の多い伊勢ヶ濱部屋。10 年(60 場所)のうちに、部屋から横綱を 2 人出す(いまの横綱は数えない)。',lim:60,st:[48,36]},
 {k:'debt',h:'西岩',t:'借金からの立て直し',d:'西岩部屋。借金 1000 万円から始めて、3 年(18 場所)のうちに資金をプラスに戻す。借金が 2000 万円を超えると部屋を閉じることに。',lim:18,st:[12,8]},
 {k:'ichi',h:'朝日山',t:'一門の部屋番付 1 位',d:'弟子 6 人の朝日山部屋。5 年(30 場所)のうちに、1 年の部屋番付で一門の 1 位になる。',lim:30,st:[18,12]},
 {k:'scout',h:'式秀',t:'育てた弟子を幕内へ',d:'関取のいない式秀部屋。10 年(60 場所)のうちに、自分でスカウトした弟子を幕内に上げる。',lim:60,st:[48,36]}];
window.CHAL=CH;
function best(){try{return JSON.parse(localStorage.getItem('sumoChal')||'{}');}catch(e){return {};}}
const star=n=>'<span class="chst">'+'★'.repeat(n)+'<i>'+'★'.repeat(3-n)+'</i></span>';
window.chalOpen=function(){const B=best();openM('<button class="btn sm x" onclick="closeM()">閉じる</button><h2>挑戦</h2><p class="kaku mute">期限つきの目標に挑みます。早く果たすほど星が増えます(★★★ が最高)。'+(G?'<br><b class="shu">いまの保存データ('+esc(me().n)+'部屋)は消えて、新しく始まります。</b>':'')+'</p><div class="chl">'+
 CH.map(c=>{const b=B[c.k];return '<div class="chc"><div class="cht"><b>'+esc(c.t)+'</b>'+(b?star(b.s):'<span class="mute" style="font-size:12px">まだ挑んでいません</span>')+'</div><p>'+esc(c.d)+'</p><p class="mute" style="font-size:12px">★★★ '+c.st[1]+' 場所以内・★★ '+c.st[0]+' 場所以内・★ '+c.lim+' 場所以内'+(b?'・いちばん早かったのは '+b.b+' 場所':'')+'</p><button class="btn main" onclick="chalGo(\''+c.k+'\')">挑む</button></div>';}).join('')+'</div>');};
window.chalGo=function(k){const c=CH.find(x=>x.k===k);if(!c)return;closeM();UI.start=null;UI.title=false;UI.mode=null;newGameReal(c.h);
 if(k==='debt')G.money=-1000;
 G.chal={k:k,b0:G.bnum,lim:c.lim,done:0,y:{},got:[],got0:own().filter(r=>r.t==='Y').map(r=>r.id)};
 save();UI.view='home';render();window.scrollTo(0,0);setTimeout(()=>alertM('挑戦:'+c.t,c.d+'<br>星:★★★ '+c.st[1]+' 場所以内・★★ '+c.st[0]+' 場所以内'),400);};
function used(){return G.bnum-G.chal.b0;}
function judge(){const C=G&&G.chal;if(!C||C.done)return;const c=CH.find(x=>x.k===C.k);if(!c)return;let ok=false;
 if(C.k==='tiny')ok=own().some(r=>r.d<=1);
 else if(C.k==='yoko'){own().forEach(r=>{if(r.t==='Y'&&!(C.got0||[]).includes(r.id)&&!C.got.includes(r.id))C.got.push(r.id);});ok=C.got.length>=2;}
 else if(C.k==='debt')ok=G.money>=0;
 else if(C.k==='ichi')ok=!!C.ok1;
 else if(C.k==='scout')ok=own().some(r=>r.d===0&&r.join!=null&&r.join>=C.b0);
 const u=used();if(ok){C.done=1;const s=u<=c.st[1]?3:u<=c.st[0]?2:1;C.s=s;C.u=u;const B=best();if(!B[C.k]||B[C.k].s<s||(B[C.k].s===s&&B[C.k].b>u)){B[C.k]={s:s,b:u};try{localStorage.setItem('sumoChal',JSON.stringify(B));}catch(e){}}
  addNews('挑戦「'+c.t+'」を果たしました('+u+' 場所・'+'★'.repeat(s)+')。');UI.chQ={ok:1,t:c.t,s:s,u:u};}
 else if(u>=C.lim){C.done=-1;addNews('挑戦「'+c.t+'」は期限に届きませんでした。');UI.chQ={ok:0,t:c.t,u:u};}}
/* 一門の部屋番付:場所ごとの部屋の点を 1 年分ためて、九州場所のあとにくらべる */
const eb0=endBasho;endBasho=function(){const r0=eb0.apply(this,arguments);try{const C=G.chal;if(C&&!C.done&&C.k==='ichi'&&G.hs&&G.hs.last){G.hs.last.forEach((v,i)=>{C.y[i]=(C.y[i]||0)+(v||0);});
 if(G.bnum%6===0){const ic=me().ic;const L=G.heya.map((h,i)=>[i,C.y[i]||0]).filter(x=>!G.heya[x[0]].closed&&G.heya[x[0]].ic===ic).sort((a,b)=>b[1]-a[1]);C.rk=L.findIndex(x=>x[0]===ME())+1;C.rkN=L.length;if(L[0]&&L[0][0]===ME())C.ok1=1;
  addNews('一門の部屋番付(この 1 年):'+C.rk+' 位 / '+L.length+' 部屋。');C.y={};}}judge();}catch(e){console.error(e);}return r0;};
const nc0=nextCycle;nextCycle=function(){const res=nc0.apply(this,arguments);try{if(res!==false)judge();}catch(e){console.error(e);}return res;};
function chLine(){const C=G&&G.chal;if(!C)return '';const c=CH.find(x=>x.k===C.k);if(!c)return '';
 return '<span class="oml">挑戦</span>'+esc(c.t)+' '+(C.done===1?'<b class="kin">達成 '+'★'.repeat(C.s)+'</b>':C.done===-1?'<span class="mute">届かず</span>':'<span class="mute">あと '+Math.max(0,C.lim-used())+' 場所'+(C.k==='ichi'&&C.rk?'・去年は一門 '+C.rk+' 位':'')+(C.k==='debt'?'・資金 '+man(G.money):'')+(C.k==='yoko'?'・横綱 '+C.got.length+'/2':'')+'</span>');}
window.chLine=chLine;
const ht0=hbTodo;hbTodo=function(row){let h=ht0.apply(this,arguments);try{const l=chLine();if(l)h=h.replace(/<\/div>$/,'<div class="hbom">'+l+'</div></div>');}catch(e){}return h;};
const hh0=homeHTML;homeHTML=function(){let h=hh0.apply(this,arguments);try{const l=chLine();if(l){const i=h.indexOf('<div class="pn">');const p='<div class="pn omp"><div class="omr">'+l+'</div></div>';h=i>=0?h.slice(0,i)+p+h.slice(i):p+h;}}catch(e){}return h;};
/* スタート画面に「挑戦」 */
const th0=topHTML;topHTML=function(){let h=th0.apply(this,arguments);try{if(!UI.mode){const i=h.indexOf('<div class="st-go">');const j=i<0?-1:h.indexOf('</div>',i);if(j>=0)h=h.slice(0,j)+'<button class="st-dok big st-chal" onclick="chalOpen()"><b>挑戦</b><small>期限つきの目標に挑む(5 つ)</small></button>'+h.slice(j);}}catch(e){}return h;};
function chModal(){const q=UI.chQ;if(!q||document.querySelector('#mdl.on'))return;UI.chQ=null;
 openM('<div class="memx"><div class="memk">挑戦</div><h2>'+esc(q.t)+'</h2>'+(q.ok?'<p style="font-size:30px;margin:6px 0">'+star(q.s)+'</p><p class="kaku">'+q.u+' 場所で果たしました。</p>':'<p class="kaku">期限('+q.u+' 場所)に届きませんでした。</p>')+'<p class="mute" style="font-size:12px">このまま遊び続けられます。ほかの挑戦はスタート画面の「挑戦」から。</p><button class="btn main" onclick="closeM()">OK</button></div>');save();}
const rn0=render;render=function(){const x=rn0.apply(this,arguments);try{if(!UI.title&&UI.chQ)setTimeout(chModal,200);}catch(e){}return x;};
setTimeout(()=>{try{if(!G||UI.title)render();}catch(e){}},0);
document.head.insertAdjacentHTML('beforeend','<style>.chl{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));margin-top:8px}.chc{border:1px solid var(--line);border-radius:8px;padding:10px 12px;background:var(--paper)}.chc p{margin:6px 0;font-size:14px;line-height:1.6}.cht{display:flex;justify-content:space-between;align-items:center;gap:6px}.cht b{font-size:17px}.chst{color:#e0b84a;letter-spacing:.1em}.chst i{font-style:normal;color:#666}</style>');
})();
