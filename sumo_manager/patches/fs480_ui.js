/* v477 海外へスカウトに行く(ダルマさん「新弟子に外国人があまり出ない?」→ 案 3 → 見本 fs1 →「留守 5 日くらいでもいい?」→「実施」)。
 外国出身の力士は 1 部屋 1 人(実際の決まり。v6 から)。枠が空いているときだけ、親方か部屋付き親方が海外へ 5 日行って候補を探す。
 その週にまだ外出していないときだけ行ける(5 日留守=週 4 日の上限をこえる特別な外出。その週はほかの外出なし)。
 行き先 6 つ。旅費・見つかる人数・体の特徴は推定。出身国の多さはモンゴルがいちばん(SPAIA 2023 年九州場所の関取の出身地でモンゴル 10 人など)。 */
(function(){
 const FS=[
  {k:'mn',n:'モンゴル',c:25,h:['モンゴル'],w:[15,35,35,15],t:'候補が見つかりやすい(高校・地方の大会)',nm:null},
  {k:'eu',n:'ジョージア・東欧',c:45,h:['ジョージア','ウクライナ','ブルガリア','カザフスタン'],w:[35,45,17,3],t:'柔道・レスリング出身。体が強い',str:.6,
   nm:[['ギオルギ','ダヴィト','レヴァン','ニカ','イラクリ','アンドリー','オレクサンドル','ディミタル'],['ベリゼ','カパナゼ','ゲラシヴィリ','メリキゼ','コヴァレンコ','ボンダレンコ','ペトロフ','イワノフ']]},
  {k:'us',n:'ハワイ・米国',c:40,h:['ハワイ','米国'],w:[45,40,13,2],t:'体が大きい。見つかる数は少なめ',big:1,
   nm:[['カイ','ノア','ケアヌ','マイカ','ジェイソン','タイラー','ケオニ','ファレ','シオネ'],['カハレ','パレカ','カウイ','ジョンソン','ウィリアムズ','ケアロハ','トゥイラギ','ファトゥ']]},
  {k:'br',n:'ブラジル・南米',c:50,h:['ブラジル','ブラジル','アルゼンチン'],w:[35,45,17,3],t:'日系の相撲クラブ',
   nm:[['ラファエル','ルーカス','マテウス','ガブリエル','ヒロシ','ケンジ'],['シルバ','サントス','オリベイラ','ナカムラ','タナカ','ソウザ']]},
  {k:'sa',n:'東南アジア',c:20,h:['フィリピン','タイ','インドネシア'],w:[45,40,13,2],t:'旅費が安い。見つかる数は少なめ',
   nm:[['ホセ','マーク','ジョン','ソムチャイ','アーティット','アディ','ワヤン'],['サントス','レイエス','ガルシア','ブンミー','サクダー','プトラ','スリヤ']]},
  {k:'ca',n:'中国・中央アジア',c:25,h:['中国','カザフスタン','キルギス'],w:[35,45,17,3],t:'レスリング出身。技の覚えが早い',tech:.4,
   nm:[['アスカル','ヌルラン','ダニヤル','ボヘ','スチン','アイベク'],['ベコフ','セリコフ','オスモノフ','バヤル','ウラン','ヌルベコフ']]}];
 window.FSC=FS;
 const DAYS=5;
 window.frSlot=function(){const o=ownAll().find(r=>r.fr&&!r.ret);return o||null;};
 const cos=()=>(G.staff||[]).filter(s=>s.role==='co');
 const canOy=()=>G.phase==='train'&&oyD()===0&&!(G.tmp&&G.tmp.away);
 const canCo=s=>G.phase==='train'&&coD(s.sid)===0;
 window.fsBand=function(){if(!G||G.phase!=='train')return '';const f=frSlot();
  return '<div class="pn fsb"><span>外国出身の枠:'+(f?'<b class="ng">うまっています</b>('+esc(f.n)+')':'<b class="ok">空き</b>(1 部屋 1 人まで。いまはいません)')+'</span><span style="flex:1"></span><button class="btn" '+(f?'disabled':'')+' onclick="fsUI()">海外へスカウトに行く ›</button></div>';};
 let SEL={c:'mn',w:'oy'};
 window.fsUI=function(c,w){if(c)SEL.c=c;if(w!=null)SEL.w=w;if(frSlot()){alertM('外国出身の枠がうまっています','外国出身の力士は 1 部屋 1 人までです(帰化しても枠は空きません)。');return;}
  const C=FS.find(x=>x.k===SEL.c)||FS[0];
  let h='<h2>海外へスカウトに行く</h2><p class="kaku" style="font-size:13px">行き先と、だれが行くかを選びます。遠いので留守は '+DAYS+' 日。その週はほかの外出ができず、稽古を見る目も減ります。旅費・見つかりやすさは推定です。</p><div class="fsg">';
  FS.forEach(x=>{h+='<button class="fsc'+(x.k===C.k?' on':'')+'" onclick="fsUI(\''+x.k+'\')"><b>'+x.n+'</b>留守 '+DAYS+' 日・旅費 '+x.c+' 万円<br>'+x.t+'</button>';});
  h+='</div><div style="font-size:13px;opacity:.75;margin:8px 0 4px">だれが行く?</div><div class="fsw">';
  const om=me().oy.meki||10;
  h+='<button class="fsc'+(SEL.w==='oy'?' on':'')+'" '+(canOy()?'':'disabled ')+'onclick="fsUI(null,\'oy\')"><b>親方</b>目利き '+om+(canOy()?'':'・今週はもう外に出ています')+'</button>';
  cos().forEach(s=>{h+='<button class="fsc'+(String(SEL.w)===String(s.sid)?' on':'')+'" '+(canCo(s)?'':'disabled ')+'onclick="fsUI(null,\''+s.sid+'\')"><b>部屋付き親方 '+esc(s.n)+'</b>目利き '+(s.sk.meki||8)+(canCo(s)?'・親方は部屋に残る':'・今週はもう外に出ています')+'</button>';});
  h+='</div>';
  const isOy=SEL.w==='oy',ok=isOy?canOy():(()=>{const s=cos().find(x=>String(x.sid)===String(SEL.w));return s&&canCo(s);})();
  const mon=G.money>=C.c;
  h+='<div style="font-size:12px;opacity:.8;margin:8px 0">'+esc(C.n)+'へ '+DAYS+' 日。'+(isOy?'稽古の伸びが少し落ちます(−'+(Math.round(4*DAYS/6*10)/10)+'% ほど)。この週は親方がじっくり見られる弟子は 1 人だけ。':'その部屋付き親方の指導が少し減ります。')+'旅費 '+C.c+' 万円'+(mon?'':'(お金が足りません)')+'。</div>';
  h+='<div class="btns"><button class="btn main" '+(ok&&mon?'':'disabled ')+'onclick="fsGo()">'+esc(C.n)+'へ行く</button><button class="btn" onclick="closeM()">やめる</button></div>';
  openM(h);};
 const wp=w=>{let t=w.reduce((a,b)=>a+b,0),x=Math.random()*t;for(let i=0;i<w.length;i++){x-=w[i];if(x<0)return i;}return 0;};
 window.fsGo=function(){const C=FS.find(x=>x.k===SEL.c)||FS[0];if(frSlot()||G.phase!=='train'||G.money<C.c)return;
  let nm,mk;if(SEL.w==='oy'){if(!canOy())return;nm='親方';mk=me().oy.meki||10;addOyD(DAYS,'海外スカウト('+C.n+')');}
  else{const s=cos().find(x=>String(x.sid)===String(SEL.w));if(!s||!canCo(s))return;nm='部屋付き親方の'+s.n;mk=s.sk.meki||8;addCoD(s.sid,DAYS,'海外スカウト('+C.n+')');}
  G.money-=C.c;
  /* 見つかる人数:国ごとの割合+目利きで少し上ぶれ */
  let n=wp(C.w);if(n<3&&Math.random()<Math.max(0,mk-10)*.02)n++;
  const got=[];
  for(let i=0;i<n;i++){try{const p=mkProspect(6);const r=p.r;const home=C.h[Math.floor(Math.random()*C.h.length)];r.home=home;
    const own=C.nm&&/ハワイ|米国|フィリピン|タイ|インドネシア|ブルガリア/.test(home);
    const HN={ブルガリア:[['ディミタル','イヴァン','ゲオルギ','ストヤン'],['ペトロフ','イワノフ','ディミトロフ','ゲオルギエフ']],フィリピン:[['ホセ','マーク','ジョン','ミゲル','ジェイ'],['サントス','レイエス','ガルシア','クルス','ラモス']],タイ:[['ソムチャイ','アーティット','チャイ','ナロン'],['ブンミー','サクダー','シーサワット','ウォンサー']],インドネシア:[['アディ','ワヤン','ブディ','リズキ'],['プトラ','スリヤ','サプトラ','ヌグロホ']]};
    if(own){const P=HN[home]||C.nm;p.n=P[0][Math.floor(Math.random()*P[0].length)]+'・'+P[1][Math.floor(Math.random()*P[1].length)];}
    else{try{p.n=nameFor(home==='中国'?'モンゴル':home,true);}catch(e){}}
    if(C.big){r.ht=Math.min(200,r.ht+RI(3,8));r.w=Math.round(r.w+R(10,30));r.wT=Math.max(r.wT,r.w+R(10,40));}
    if(C.str&&r.a&&r.cap){['str','kos'].forEach(k=>{if(r.cap[k]!=null){r.cap[k]=Math.min(20,r.cap[k]+C.str);r.a[k]=Math.min(r.cap[k],(r.a[k]||0)+C.str*.6);}});}
    if(C.tech&&r.a&&r.cap){['tsk','nag','ash'].forEach(k=>{if(r.cap[k]!=null){r.cap[k]=Math.min(20,r.cap[k]+C.tech);}});}
    p.src='海外スカウト('+C.n+')';p.int=Math.min(90,(p.int||0)+R(15,30));p.lastV=vWk();p.seenV=1;p._dd=vWk();
    viewPros(p,mk);G.pros.push(p);got.push(p);}catch(e){console.error(e);}}
  const L=got.map(p=>p.n+'('+Math.floor(p.age)+' 歳・'+p.r.home+'・'+p.r.ht+'cm '+Math.round(p.r.w)+'kg)');
  const t=got.length?nm+'が'+C.n+'から戻りました。'+got.length+' 人に会ってきました:'+L.join('、')+'。新弟子の候補に入れました。入門できるのは 1 人だけ(外国出身の枠)。ほかの部屋も声をかけていることがあります。':nm+'が'+C.n+'から戻りました。今回は、部屋に誘えそうな子は見つかりませんでした。';
  addNews('海外スカウト:'+t);save();closeM();render();alertM(got.length?'海外スカウトから戻りました':'見つかりませんでした',t);};
 const sc0=scoutHTML;scoutHTML=function(){const h=sc0.apply(this,arguments);try{const b=fsBand();if(!b)return h;const i=h.indexOf('<div class="pn sdb"');if(i===0){const j=h.indexOf('</div>',h.indexOf('<span class="s">'))+6;return h.slice(0,j)+b+h.slice(j);}return b+h;}catch(e){return h;}};
 document.head.insertAdjacentHTML('beforeend','<style>.fsb{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:10px 14px!important;font-size:14px}.fsb .ok{color:#8fe0a0}.fsb .ng{color:#e8a090}.fsg{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:8px}.fsw{display:flex;gap:8px;flex-wrap:wrap}.fsc{text-align:left;background:none;color:inherit;border:1px solid rgba(201,162,74,.35);border-radius:9px;padding:8px 10px;font-size:12px;line-height:1.6;cursor:pointer;opacity:.9}.fsc b{display:block;font-size:15px}.fsc.on{border-color:#3d6ea8;box-shadow:0 0 0 2px rgba(61,110,168,.4);opacity:1}.fsc:disabled{opacity:.35;cursor:default}</style>');
})();
