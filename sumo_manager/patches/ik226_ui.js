/* v223 育てる手応え(画面):力士の画面の「育て方の設計」、稽古の画面の「育成ノート」、設計の通信簿・突き抜けたまど、入門のときの四股名付け、愛弟子の敗因。 */
(function(){
const MIX={std:'おまかせ(師匠が決める)',jitsu:'実戦で磨く(申し合い・三番稽古)',kiso:'基礎で土台を作る(四股・すり足・てっぽう)',butsu:'ぶつかりで鍛える(ぶつかり・三番稽古)',ken:'研究と実戦(映像で研究・申し合い)'};
const TKN0={O:'押し相撲',R:'右四つ',L:'左四つ',W:'業師',X:'押してから四つ'};
const WPN=['絞る','保つ','増やす'];
window.dsSet=function(id,k,v){const r=G.R[id];if(!r)return;if(k==='m'){r.ds=r.ds||{};r.ds.m=v;}else if(k==='w')r.wplan=+v;else if(k==='t'){r.tac=Object.assign({ta:'任',kumi:'任'},r.tac||{});r.tac.ta=v;}save();const y=window.scrollY;render();window.scrollTo(0,y);};
window.dsAi=function(id){let a=G.oshi;if(a==null)a=[];if(!Array.isArray(a))a=[a];a=a.filter(x=>G.R[x]&&!G.R[x].ret);if(a.includes(id))a=a.filter(x=>x!==id);else{if(a.length>=3){alertM('愛弟子','愛弟子は 3 人までです。だれかを外してください。');return;}a.push(id);}G.oshi=a;save();const y=window.scrollY;render();window.scrollTo(0,y);};
const sel=(id,k,cur,opts)=>'<select onchange="dsSet('+id+',\''+k+'\',this.value)">'+opts.map(([v,t])=>'<option value="'+v+'"'+(String(v)===String(cur)?' selected':'')+'>'+esc(t)+'</option>').join('')+'</select>';
function lawsHTML(r){const h=G.heya[r.h];const L=dsLaws(r);const g=[],b=[];let ug=0,ub=0;
 L.forEach(([w,st])=>{const k=lawSt(h,w.id)===2;if(st>0){if(k)g.push(w.n);else ug++;}else{if(k)b.push(w.n);else ub++;}});
 return (g.length?g.map(t=>'<div class="dsl ok">○ '+esc(t)+'</div>').join(''):'')+(b.length?b.map(t=>'<div class="dsl ng">× '+esc(t)+'</div>').join(''):'')+
  (ug||ub?'<div class="dsl mute">'+(ug?'まだわからない手応え '+ug+' つ(よい方へ)':'')+(ug&&ub?'・':'')+(ub?'何かが合っていない '+ub+' つ':'')+'</div>':'')+(dsBad(r)>0?'<div class="dsl ng">合っていない法則があると、けがをしやすく(×'+dsInj(r).toFixed(2)+')、親方への信頼が下がり、不祥事も起きやすくなります。</div>':'')+(!L.length?'<div class="dsl mute">いまの設計に、はっきり効いている法則はありません。</div>':'');}
function dsHTML(r){if(!r||r.h!==ME()||r.ret)return '';const f=dsF0(r);const ai=isOshi(r)&&oshiIds().includes(r.id);const kak=r.kak&&G.bnum<=r.kak;
 const w=r.wk&&ai?'<div class="dswk"><b>今週の伸び</b>(第 '+r.wk.w+' 週'+(r.wk.menu?'・'+esc(MENU[r.wk.menu]?MENU[r.wk.menu].n:r.wk.menu):'')+'):'+(r.wk.d.length?r.wk.d.map(([k,v])=>esc(AN[k]||k)+' '+(v>0?'+':'')+v.toFixed(2)).join('・'):'目に見える伸びはなし')+'</div>':'';
 const H=(r.ovH||[]).map(x=>x.o);const sp=ai&&H.length>=2&&typeof spark==='function'?'<div class="dssp">場所ごとの力 '+spark(H.slice(-24),220,40,'#d9b25e')+'</div>':'';
 return '<div class="dsp"><h3>育て方の設計'+(ai?'<span class="dsai">愛弟子</span>':'')+(kak?'<span class="dskak">突き抜けた(あと '+(r.kak-G.bnum+1)+' 場所)</span>':r.kakD?'<span class="dskak o">突き抜けた力士</span>':'')+'<button class="btn sm" style="margin-left:auto" onclick="dsAi('+r.id+')">'+(ai?'愛弟子から外す':'愛弟子にする')+'</button></h3>'+
  '<div class="dsg"><label>稽古の方針'+sel(r.id,'m',dsM(r),Object.keys(MIX).map(k=>[k,MIX[k]]))+'</label>'+
  '<label>型<span class="dsv">'+esc(TKN0[dsP(r)]||'')+'<small>(「型づくり」で変えます)</small></span></label>'+
  '<label>体重'+sel(r.id,'w',r.wplan==null?1:r.wplan,[[0,'絞る'],[1,'保つ'],[2,'増やす']])+'</label>'+
  '<label>立ち合い'+sel(r.id,'t',dsTa(r),Object.keys(TAN).map(k=>[k,TAN[k]]))+'</label></div>'+
  '<div class="dsf">合い具合 <b class="'+(f>=1.15?'kin':f<1?'shu':'')+'">×'+f.toFixed(2)+'</b><span class="dsbar"><i style="width:'+Math.round((f-.75)/.75*100)+'%"></i></span><span class="mute" style="font-size:12px">0.75〜1.5。体格・性格・出身と設計がかみ合うほど伸びる</span></div>'+lawsHTML(r)+w+sp+'</div>';}
window.dsHTML=dsHTML;
const st0=stHTML;stHTML=function(r){let a='';try{a=dsHTML(r);}catch(e){console.error(e);}return a+st0.apply(this,arguments);};
/* 育成ノート */
function noteHTML(){const h=me();const n=LAWS.filter(w=>lawSt(h,w.id)===2).length;
 return '<div class="pn ntp"><h2>部屋の育成ノート<span class="sub">見つけた法則 '+n+' / '+LAWS.length+'</span></h2><details'+(UI.ntOpen?' open':'')+' ontoggle="UI.ntOpen=this.open"><summary>ひらく(法則は、弟子が伸びたとき・伸び悩んだときに見つかります。師匠のヒントも)</summary><ol class="ntl">'+
  LAWS.map(w=>{const s=lawSt(h,w.id);const B=(h.lawB||{})[w.id];return '<li class="s'+s+'">'+(s===2?'<b>'+esc(w.n)+'</b>'+(B?'<small>'+esc(bname(B.b))+'・'+esc(B.r)+'から</small>':''):s===1?'ヒント:'+esc(w.h):'?????')+'</li>';}).join('')+'</ol></details></div>';}
const kh0=keikoHTML;keikoHTML=function(){let h=kh0.apply(this,arguments);try{h=noteHTML()+h;}catch(e){console.error(e);}return h;};
/* 通信簿・突き抜けた */
function rpModal(){const h=me();if(document.querySelector('#mdl.on')||(UI.bkQ&&UI.bkQ.length)||UI.bkGo)return;
 if(h.kakQ&&h.kakQ.length){const id=h.kakQ.shift();const r=G.R[id];if(r){openM('<div class="memx"><div class="memk">突き抜ける</div><h2>'+esc(r.n)+'</h2><p class="kaku">育て方・型・性格・体、すべてがかみ合いました。稽古場の空気が変わるほどの相撲を取り始めています。<br><b class="kin">伸びの上限が上がり、3 場所のあいだ伸びが 1.4 倍に。</b></p><button class="btn main" onclick="closeM()">OK</button></div>');save();return;}}
 if(h.rpQ&&h.rpQ.length){const L=h.rpQ;h.rpQ=null;openM('<div class="memx"><div class="memk">設計の通信簿</div><h2>愛弟子の '+esc(bname(G.bnum))+'</h2><div class="rpl">'+L.map(x=>{const pts=Math.round(x.d*100);const kn=x.good.filter(Boolean),kb=x.bad.filter(Boolean),ug=x.good.filter(v=>!v).length,ub=x.bad.filter(v=>!v).length;
   return '<div class="rpr"><b>'+esc(x.n)+'</b><span>伸び <b class="'+(pts>=10?'kin':pts<3?'shu':'')+'">'+(pts>=0?'+':'')+pts+'</b>・合い具合 ×'+x.f.toFixed(2)+'</span>'+
    kn.map(t=>'<div class="dsl ok">○ '+esc(t)+'</div>').join('')+kb.map(t=>'<div class="dsl ng">× '+esc(t)+'</div>').join('')+(ug||ub?'<div class="dsl mute">'+(ug?'まだわからない手応え '+ug+' つ':'')+(ub?(ug?'・':'')+'何かが合っていない '+ub+' つ':'')+'</div>':'')+
    (x.f<1?'<div class="dsl shu">設計を見直すときかもしれません。</div>':'')+'</div>';}).join('')+'</div><p class="mute" style="font-size:12px">伸びは、場所の前とあとの力の差(×100)。法則は育成ノートに書き込まれると名前が出ます。</p><button class="btn main" onclick="closeM()">OK</button></div>');save();}}
const rn0=render;render=function(){const x=rn0.apply(this,arguments);try{if(!UI.title&&G&&me()&&((me().kakQ&&me().kakQ.length)||(me().rpQ&&me().rpQ.length)))setTimeout(rpModal,260);if(!UI.title&&G&&UI.nmQ&&UI.nmQ.length)setTimeout(nmModal,300);}catch(e){}return x;};
/* 入門のとき四股名を付ける */
const do0=doOffer;doOffer=function(cid,lv){const before=new Set(G.pend);const r0=do0.apply(this,arguments);try{const nid=G.pend.find(id=>!before.has(id));if(nid!=null){(UI.nmQ=UI.nmQ||[]).push(nid);}}catch(e){}return r0;};
function sug(r){const L=[];const pre=me().pre||'';const S2=['山','海','龍','富士','錦','翔','勝','花','若','国','嶺','鵬','光','風'];const hm=String(r.home||'').replace(/[県府都道]$/,'');
 for(let i=0;i<20&&L.length<4;i++){const c=[pre+pick(S2),(hm?hm.slice(0,1):'')+pick(S2),pre+(hm?hm.slice(0,1):'')+pick(S2)][i%3];if(c&&c.length>=2&&c.length<=5&&!L.includes(c)&&!(G.names&&G.names[c]))L.push(c);}return L;}
function nmModal(){if(!UI.nmQ||!UI.nmQ.length)return;if(document.querySelector('#mdl.on')){clearTimeout(UI.nmT);UI.nmT=setTimeout(nmModal,700);return;}const id=UI.nmQ.shift();const r=G.R[id];if(!r)return;UI.nmId=id;
 openM('<div class="memx"><div class="memk">四股名を付ける</div><h2>'+esc(typeof r.real==='string'?r.real:r.n)+'</h2><p class="kaku">'+esc([r.home?r.home+'出身':'',r.kind||''].filter(Boolean).join('・'))+'。師匠として四股名を付けます(1〜5 字)。いまの案は「'+esc(r.n)+'」。</p>'+
  '<input id="nmIn" type="text" maxlength="5" value="'+esc(r.n)+'" style="font-size:22px;text-align:center;width:12em;max-width:90%">'+
  '<div class="nms">'+sug(r).map(n=>'<button class="btn sm" onclick="document.getElementById(\'nmIn\').value=\''+n+'\'">'+esc(n)+'</button>').join('')+'</div>'+
  '<div class="btns" style="justify-content:center;margin-top:10px"><button class="btn main" onclick="nmSet()">この四股名にする</button><button class="btn" onclick="closeM()">いまの案のまま</button></div></div>');}
window.nmSet=function(){const r=G.R[UI.nmId];const v=(document.getElementById('nmIn').value||'').trim();if(!r)return closeM();
 if(!v||v.length>5){alertM('四股名','1〜5 字で付けてください。');return;}
 if(v!==r.n&&G.names&&G.names[v]){alertM('四股名','その四股名はもう使われています。');return;}
 if(G.names){delete G.names[r.n];G.names[v]=1;}const old=r.n;r.n=v;closeM();addNews('新弟子の四股名を「'+v+'」に決めました。');save();render();};
/* 愛弟子の敗因 */
function cause(b){const k=b.k||'';if(['はたき込み','引き落とし','突き落とし','肩透かし','叩き込み','引っ掛け'].includes(k))return '前のめりになったところを引かれた';if(/投げ/.test(k))return '腰が高く、投げに崩れた';if(['寄り切り','寄り倒し','吊り出し','極め出し','浴びせ倒し'].includes(k))return '四つで力負け';if(['押し出し','突き出し','押し倒し','突き倒し'].includes(k))return '立ち合いで当たり負け';return '相手の形に持ち込まれた';}
const ct0=window.cmTag;window.cmTag=function(b,win){let t=ct0?ct0(b,win):'';if(b&&b.ai&&!win&&!b.fus)t+=' <span class="ksn" style="color:#e0806a;background:rgba(224,88,60,.12)">敗因:'+cause(b)+'</span>';return t;};
document.head.insertAdjacentHTML('beforeend','<style>.dsp{margin:8px 0 12px;padding:10px 12px;border:1px solid rgba(201,162,74,.45);border-radius:8px;background:rgba(201,162,74,.05)}.dsp h3{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:0 0 8px}'+
 '.dsai{font-size:12px;padding:1px 8px;border-radius:10px;background:#c9a24a;color:#1a140c}.dskak{font-size:12px;padding:1px 8px;border-radius:10px;background:linear-gradient(90deg,#f6d77a,#c9a24a);color:#1a140c;box-shadow:0 0 8px #f6d77a}.dskak.o{box-shadow:none;opacity:.85}'+
 '.dsg{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px 12px}.dsg label{display:flex;flex-direction:column;font-size:12px;color:var(--mute);gap:2px}.dsg select{font-size:14px}.dsv{font-size:14px;color:var(--sumi)}.dsv small{font-size:11px;color:var(--mute);margin-left:4px}'+
 '.dsf{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:10px 0 4px;font-size:14px}.dsf b{font-size:20px}.dsbar{display:inline-block;width:140px;height:8px;border-radius:4px;background:rgba(255,255,255,.12);overflow:hidden}.dsbar i{display:block;height:100%;background:linear-gradient(90deg,#8a6a2a,#f0c75e)}'+
 '.dsl{font-size:13px;margin:2px 0}.dsl.ok{color:#7fbf8c}.dsl.ng{color:#e0806a}.dswk{font-size:13px;margin-top:6px}.dssp{font-size:12px;color:var(--mute);margin-top:4px;display:flex;align-items:center;gap:8px}'+
 '.ntl{margin:6px 0 0;padding-left:1.6em;font-size:14px;line-height:1.7}.ntl li.s0{color:var(--mute);letter-spacing:.2em}.ntl li.s1{color:var(--sumi2)}.ntl li.s2 b{color:var(--kin)}.ntl small{margin-left:8px;font-size:11px;color:var(--mute)}'+
 '.rpl{text-align:left;max-width:520px;margin:6px auto}.rpr{padding:8px 4px;border-top:1px dashed rgba(201,162,74,.4)}.rpr>span{margin-left:8px;font-size:14px}.nms{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin-top:8px}</style>');
})();
