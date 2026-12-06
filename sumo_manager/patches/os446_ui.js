/* v443:本場所タブのいちばん上に「注目の選手」の帯(ダルマさん「注目の選手に次の日・当日の取組がある場合わかりやすくする サンプル」→ 見本 os1〜os3 →「案 1」)。
 小タブの上に注目の選手 1 人 1 枚。今日(終わった日)の結果=金、明日の取組=青、取組なし=点線。結果を伏せる設定では、まだ見ていない結果は出さない。
 札の印を押すと「今日の結果」「明日の取組」の小タブへ。小タブに注目の選手の数(★N)。 */
(function(){
 const MK={'○':'win','□':'win','●':'lose','■':'lose'};
 function band(){const B=typeof bB==='function'?bB():G.B;if(!B||!B.rec)return '';
  const ids=(typeof oshiIds==='function'?oshiIds():[]).filter(id=>G.R[id]&&B.rec[id]);if(!ids.length)return '';
  const day=B.day||0,dN=d=>d===15?'千秋楽':d===1?'初日':d+'日目';
  const cur=B.cur||[];const endB=day>=15;
  let nT=0,nN=0;
  const cards=ids.map(id=>{const r=G.R[id],c=B.rec[id];let pic=null;try{pic=(typeof piOfR==='function'&&piOfR(r))||(typeof faceOf==='function'&&faceOf(r))||null;}catch(e){}
   let t='',n='',cw=c.w,cl=c.l;
   if(day>=1){const y=c.res&&c.res[day-1];
    if(y&&y.r!=='や'){nT++;const w=MK[y.r]==='win';const o=y.o!=null?G.R[y.o]:null;const b={w:w?id:y.o,l:w?y.o:id};const hid=typeof fzC==='function'&&fzC(b);if(hid){if(w)cw--;else cl--;}
     if(hid)t='<span class="osb today hidr" onclick="bsGo(\'res\')">今日('+dN(day)+') 取組あり'+(o?':'+esc(o.n):'')+'・結果は土俵で</span>';
     else t='<span class="osb today" onclick="bsGo(\'res\')">今日('+dN(day)+') '+(w?'○ 勝ち':'● 負け')+(y.k?'('+esc(y.k)+')':'')+(o?' 対 '+esc(o.n):'')+'</span>';}
    else t='<span class="osb off">今日('+dN(day)+') '+(c.ky||(y&&y.r==='や')?'休場':'取組なし')+'</span>';}
   if(!endB){const p=cur.find(x=>x[0]===id||x[1]===id);
    if(c.ky)n='<span class="osb off">明日('+dN(day+1)+') 休場</span>';
    else if(p){nN++;const o=G.R[p[0]===id?p[1]:p[0]];n='<span class="osb tom" onclick="bsGo(\'nx\')">明日('+dN(day+1)+') 取組あり:'+esc(o.n)+'<small>('+esc(o.rkS||'')+')</small></span>';}
    else n='<span class="osb off">明日('+dN(day+1)+')は取組なし</span>';}
   else n='<span class="osb off">今場所の取組は終わり</span>';
   return '<div class="osbc"><div class="osbh">'+(pic?'<img src="'+pic+'" alt="">':'')+'<div><b>'+esc(r.n)+'</b><div class="mute">'+esc(r.rkS||'')+'・'+cw+'勝'+cl+'敗'+(c.ky?'・休場':'')+'</div></div></div><div class="osbs">'+t+n+'</div></div>';}).join('');
  window._osbN={res:nT,nx:nN};
  return '<div class="pn osband"><div class="osbt">★ 注目の選手<span class="mute">金=今日の取組・青=明日の取組・点線=取組なし。押すと一覧へ</span></div><div class="osbg">'+cards+'</div></div>';}
 const bh=bashoHTML;bashoHTML=function(){let h=bh.apply(this,arguments);try{const bd=band();if(!bd)return h;
   const i=h.indexOf('<div class="bsbar">');
   if(i>=0){h=h.slice(0,i)+bd+h.slice(i);const N=window._osbN||{};
    ['res','nx'].forEach(k=>{if(N[k]){const a='<b data-k="'+k+'" class="';const j=h.indexOf(a);if(j>=0){const e=h.indexOf('</b>',j);h=h.slice(0,e)+'<em class="osbn">★'+N[k]+'</em>'+h.slice(e);}}});}
   else{const d=document.createElement('div');d.innerHTML=h;const f=d.firstElementChild;if(f){f.insertAdjacentHTML('afterend',bd);h=d.innerHTML;}}
  }catch(e){}return h;};
})();
