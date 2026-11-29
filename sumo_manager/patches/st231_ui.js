/* v228:スタッフ・タニマチ・後援会長・裏方の絵(ダルマさんが Gemini で作った架空の人物)。data/staff228.json。
 タニマチ・後援会長は職業で絵を選ぶ(経営の画面の札と、宴席・頼みごと・張り合い・ゴルフ・会長交代の出来事)。
 マネージャーは名前で固定(女性の絵は使わない:今のマネージャーの名前は男性のみ)。行司・呼出・床山は部屋の組織の札。世話人の絵は髷の直しが届いてから。 */
const STF=__STAFF__;
function stH(n){n=String(n||'');let h=0;for(let k=0;k<n.length;k++)h=(h*31+n.charCodeAt(k))>>>0;return h;}
function tmPic(job,n){job=job||'';if(/IT/.test(job))return STF.tm[1];if(/女将/.test(job))return STF.tm[2];if(/病院/.test(job))return STF.tm[3];return STF.tm[stH(n)%2?0:0];}
function kaiPic(job){job=job||'';if(/建設/.test(job))return STF.kai[0];if(/旅館/.test(job))return STF.kai[1];if(/酒造/.test(job))return STF.kai[2];return STF.kai[3];}
(function(){
 const sc0=spCard;spCard=function(t,w){let h=sc0.apply(this,arguments);try{let src=null;const m=/\(([^)・]+)/.exec(w||'');const job=m?m[1]:'';
  if(t==='タニマチ')src=tmPic(job,w);else if(t==='後援会長')src=kaiPic(job);
  if(src)h=h.replace('<div class="spc">','<div class="spc spcp"><img class="spi" src="'+src+'" alt="">');}catch(e){}return h;};
 const eh0=evHead;evHead=function(e,E){let h=eh0.apply(this,arguments);try{let src=null;const P=spInit();
  if(e&&e.tn){const t=(P.tm||[]).find(x=>x.n===e.tn);if(t)src=tmPic(t.job,t.n);}
  if(!src&&e&&/^(kaicho|golf|tanomi)$/.test(e.k)&&P.kai)src=kaiPic(P.kai.job);
  if(src)h=h.replace('<div class="ev">','<div class="ev"><img class="evpi" src="'+src+'" alt="">');}catch(z){}return h;};
 const s0=piOfS;piOfS=function(s){return s0(s)||(s&&s.role==='sc'?STF.mg[stH(s.n)%3]:null);};
 const o0=orgHTML;orgHTML=function(){let h=o0.apply(this,arguments);try{h=h.replace('<b>行司・呼出・床山</b>','<span class="urp"><img src="'+STF.ura[0]+'" alt=""><img src="'+STF.ura[1]+'" alt=""><img src="'+STF.ura[2]+'" alt=""></span><b>行司・呼出・床山</b>');}catch(e){}return h;};
})();
