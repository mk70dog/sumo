function tSel(){return '';}/* v512 親方の得意は選ばない(その親方の実際の取り口と能力で始める) */
/* v512 独立する親方を、その部屋の部屋付き親方から選ぶ(二人相撲の独立と同じく「詳細」で能力を見てから選ぶ) */
function oyaList(P,used,chk){const L=TOSHI.filter(t=>t[2]===P&&t[3]!==1&&realAge(t[6])<64&&!REALH.some(h=>h[0]===t[0])&&!(used||[]).includes(t[0])&&(!chk||chk(t[0]))).sort((a,b)=>realAge(a[6])-realAge(b[6]))
  .map(t=>({en:t[0],sh:t[4],top:t[5],age:Math.floor(realAge(t[6])),post:t[1],since:t[7],syn:null}));
 if(L.length)return L;const s=pickOya(P,used);return s?[Object.assign(s,{post:'年寄',since:'2018-01'})]:[];}
function withOya(x,Y){if(!x)return x;const c=(x.oyas||[]).find(c=>c.en===Y)||(x.oyas||[])[0];return c?Object.assign({},x,{en:c.en,sh:c.sh,top:c.top,age:c.age,syn:c.syn}):x;}
function oySkOf(c,P){try{if(!c.syn){const s=oySkByMyo(c.en);if(s)return s;}return oySk2(c.sh,c.top,typeOf2(c.sh,P),c.post||'年寄',c.since||'2018-01');}catch(e){return {};}}
function typeOf2(sh,P){const R=REALH.find(x=>x[2]===sh||x[0]===P);if(R&&OYAB[R[5]])return R[5];let h=0;for(const ch of 'type|'+sh)h=(h*31+ch.charCodeAt(0))>>>0;h=(h*1103515245+12345)>>>0;const r=(h>>>8)/16777216;return r<.34?'押':r<.72?'四':'技';}
/* 始めるときの取り口:親方の能力でいちばん高い指導(独立の窓 v319 と同じ決め方) */
function oyTR(x){const c=(x.oyas||[]).find(c=>c.en===x.en)||x;const sk=oySkOf(c,x.P);return [['押',sk.osh||0],['四',sk.yot||0],['技',sk.waz||0]].sort((a,b)=>b[1]-a[1])[0][0];}
const TKN={osh:'押しの指導',yot:'四つの指導',waz:'技の指導',tai:'体づくり',sei:'心の指導・相談',meki:'見る目(見極め)'};
function bestTk(sk){const b=['osh','yot','waz'].sort((a,b)=>(sk[b]||0)-(sk[a]||0))[0];return {osh:'押し',yot:'四つ',waz:'技'}[b];}
function oyaHTML(x,Y,who){if(!x||!x.oyas)return '';const cur=withOya(x,Y);
 return '<h3><span class="no">2</span> 独立する親方を選ぶ <small class="mute">'+E(x.P)+'部屋の部屋付き親方 '+(x.oyas[0]&&x.oyas[0].syn?'0':x.oyas.length)+' 人</small></h3><div class="oyc">'+x.oyas.map(c=>{const sk=oySkOf(c,x.P);
  return '<div class="oy'+(c.en===cur.en?' on':'')+'" role="button" onclick="omkOya(\''+who+'\',\''+E(c.en)+'\')"><div class="t"><b>'+E(c.en)+'</b>'+(c.en===cur.en?'<span class="ck">✓ 選んでいる</span>':'')+'</div><div class="s">元・'+E(c.sh)+'(最高位 '+E(c.top)+')・'+c.age+' 歳</div><div class="s">得意:'+bestTk(sk)+'の指導'+(c.syn?'・架空の親方(部屋付き親方がいないため)':'')+'</div><button class="ddb" onclick="event.stopPropagation();omkOyaDet(\''+who+'\',\''+E(c.en)+'\')">詳細</button></div>';}).join('')+'</div>';}
function oyaDetHTML(x,n,who){const c=(x.oyas||[]).find(c=>c.en===n);if(!c)return '';const sk=oySkOf(c,x.P);const T=(!c.syn&&typeof KEIT!=='undefined'&&KEIT[c.sh])||[];const cut=s=>(s||'').replace(/[(（].*$/,'');
 const img=(!c.syn&&typeof PIMGO!=='undefined'&&PIMGO[c.sh])||'';const rec=(!c.syn&&typeof OYREC!=='undefined'&&OYREC[c.sh])||null;
 return '<div class="omk oyd"><h2>'+E(c.en)+' 親方<span class="sub">'+E(x.P)+'部屋の部屋付き親方</span></h2><div class="ddo">'+(img?'<img src="'+img+'" alt="">':'<div class="ph"></div>')+'<div style="flex:1;min-width:0"><dl>'+
  '<dt>年寄名</dt><dd>'+E(c.en)+'(元・'+E(c.sh)+')</dd><dt>現役の最高位</dt><dd>'+E(c.top)+'</dd>'+(rec?'<dt>現役</dt><dd>初土俵 '+E(rec[0])+'・引退 '+E(rec[1])+(+rec[2]?'・幕内優勝 '+rec[2]+' 回':'')+'</dd>':'')+
  '<dt>年齢</dt><dd>'+c.age+' 歳(定年 65 歳まで あと '+(65-c.age)+' 年)</dd>'+(T[0]?'<dt>出身</dt><dd>'+E(T[0])+'</dd>':'')+((cut(T[2])||cut(T[3]))?'<dt>学校</dt><dd>'+E([cut(T[2]),cut(T[3])].filter(s=>s).join('→'))+'</dd>':'')+
  (c.syn?'<dt>ことわり</dt><dd>'+E(x.P)+'部屋に部屋付き親方がいないので、空いている名跡を使う架空の親方です</dd>':'')+'</dl>'+
  '<div class="ddsh">親方の能力 <small>(1〜20・推定。14 以上で得意、17 以上で名人)</small></div><div class="ddsk">'+['osh','yot','waz','tai','sei','meki'].map(k=>'<span>'+TKN[k]+'</span><div class="ddbar"><i style="width:'+(sk[k]||0)*5+'%"></i></div><span>'+(sk[k]||'—')+(sk[k]>=17?' <span class="tokt tm">名人</span>':sk[k]>=14?' <span class="tokt">得意</span>':'')+'</span>').join('')+'</div>'+
  '<p class="kaku mute ddn">現役の最高位と親方になってからの年数から推定した値です(親方ごとに決まっていて、始めるたびに変わりません)。稽古の得意分野は、この能力のいちばん高い指導になります。</p></div></div>'+
  '<div class="btns" style="margin-top:12px"><button class="btn main" onclick="omkOya(\''+who+'\',\''+E(c.en)+'\')">この親方で独立する</button><button class="btn" onclick="omkOyaDet(\''+who+'\',\'\')">もどる</button></div></div>';}
window.omkOya=function(who,n){const o=who==='g'?(UI.omkG=UI.omkG||{}):(UI.omk=UI.omk||{});o.Y=n;o.det='';if(who==='g')render();else hostWin();};
window.omkOyaDet=function(who,n){const o=who==='g'?(UI.omkG=UI.omkG||{}):(UI.omk=UI.omk||{});o.det=n;if(who==='g'){render();window.scrollTo(0,0);}else hostWin();};
