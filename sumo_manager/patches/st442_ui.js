/* v439:スタッフの絵を増やす(ダルマさん「スタッフの画像のバリエーションを増やす」→「枚数を多めに」)。ダルマさんが Gemini で作った架空の 80 人(data/staff438.json、依頼書 docs/gemini_staff438_a/b.txt)。
 同じ人にはいつも同じ絵(名前で選ぶ)。架空の親方 4→28、おかみさん 2→14(年齢の近い絵から)、マネージャー 3→8(男性)+女性 3(新しく雇うマネージャーの 4 人に 1 人は女性)、
 行司・呼出・床山 1→5、世話人 1→7、若者頭 新しく 4(部屋の人の図に出す)、外部との契約は相手ごとに絵(寝具・睡眠外来・酸素カプセルも)。本物の親方の絵(PIMG・PIMGO)は変えない。 */
const ST4=__ST4__;
(function(){
 const H=n=>{n=String(n||'');let h=0;for(let k=0;k<n.length;k++)h=(h*31+n.charCodeAt(k))>>>0;return h;};
 const by=(L,n)=>L&&L.length?L[H(n)%L.length]:null;
 // 架空の親方
 FACE.oy=FACE.oy.concat(ST4.oy);
 oyHash=function(n){return H(n)%FACE.oy.length;};
 // おかみさん:年齢のいちばん近い絵(±6 歳)から名前で選ぶ
 const OKA=[62,42].concat(ST4.okAge),OKL=OKIMG.concat(ST4.ok);
 okPic=function(o){o=o||G.okami;if(!o)return null;const a=o.age||50;let b=99;OKA.forEach(x=>{b=Math.min(b,Math.abs(x-a));});
  return by(OKL.filter((_,i)=>Math.abs(OKA[i]-a)<=b+6),o.n);};
 // マネージャー
 const MGM=STF.mg.concat(ST4.mgM);
 const p0=piOfS;piOfS=function(s){const r=p0(s);if(s&&s.role==='sc'&&(!r||STF.mg.indexOf(r)>=0))return by(s.fem?ST4.mgF:MGM,s.n);return r;};
 const mk0=mkStaff;mkStaff=function(role,q){const s=mk0(role,q);if(role==='sc'&&Math.random()<.25){s.n=pick(FAM)+' '+pick(OKN);s.fem=1;}return s;};
 // 裏方
 const POOL={gyo:[STF.ura[0]].concat(ST4.gyo),yobi:[STF.ura[1]].concat(ST4.yobi),toko:[STF.ura[2]].concat(ST4.toko),sewa:[STF.ura[3]].concat(ST4.sewa),wkg:ST4.wkg};
 window.st4Pic=function(kind,name){return by(POOL[kind],name!=null?name:((typeof me==='function'&&me()&&me().n)||'')+kind);};
 const im=s=>s?'<img src="'+s+'" alt="">':'';
 const o0=orgHTML;orgHTML=function(){let h=o0.apply(this,arguments);try{
  h=h.replace(/<span class="urp">(?:<img[^>]*>){3}<\/span><b>行司・呼出・床山<\/b>/,'<span class="urp">'+im(st4Pic('gyo'))+im(st4Pic('yobi'))+im(st4Pic('toko'))+'</span><b>行司・呼出・床山</b>');
  if(G.wkg)h=h.replace('<b>若者頭</b>','<span class="urp">'+im(st4Pic('wkg',G.wkg.n))+'</span><b>若者頭</b>');
  const i=h.indexOf('<b>世話人</b>');if(i>=0){const j=h.indexOf('<div class="sub2">',i);const t=h.slice(i+'<b>世話人</b>'.length,j);
   if(t&&t.indexOf('いません')<0){const ns=t.replace(/<[^>]*>/g,'').split('、').slice(0,3);h=h.slice(0,i)+'<span class="urp">'+ns.map(n=>im(st4Pic('sewa',n))).join('')+'</span>'+h.slice(i);}}
 }catch(e){}return h;};
 // 世話人の表にも小さな絵
 const sh0=staffHTML;staffHTML=function(){let h=sh0.apply(this,arguments);try{(G.sewa||[]).forEach(s=>{const a='<tr><td class="nm">'+esc(s.n)+'</td>';
  h=h.split(a).join('<tr><td class="nm"><img class="st4i" src="'+st4Pic('sewa',s.n)+'" alt="">'+esc(s.n)+'</td>');});}catch(e){}return h;};
 // 外部との契約:相手ごとの絵
 window.conPI=function(k,pk){try{if(pk==null){const c=typeof conPick==='function'?conPick(k):null;pk=c&&c.k;}
  return (ST4.con[k]&&ST4.con[k][pk])||(typeof TRIMG!=='undefined'&&TRIMG[k])||null;}catch(e){return null;}};
 window.cpImg=function(k,pk){const s=conPI(k,pk);return s?'<img class="cpi" src="'+s+'" alt="">':'';};
})();
