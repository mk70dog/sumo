/* v476 年齢の札(ダルマさん「20 代後半はほとんど伸びません?」→ 調べた:関取の最高位は 27〜28 歳ごろ、ゲームも 27 歳ごろで合っている → 見本 ag1・ag2 →「実施」=見本 2)。
 「この場所」の表の名前の横に 伸び盛り/円熟/下り坂 と「下り坂まであと N 年」。型(GT)と年齢から:age<e 伸び盛り、e≦age≦d 円熟、d<age 下り坂(decline は age>d から)。
 あと何年は親方の見立て:目利き 14 以上はそのまま、低いと力士ごとに決まったずれ(最大 ±2 年)。型そのものは見せない。 */
(function(){
 window.agTag=function(r){const g=GT[r.gt];if(!g||r.age==null)return null;const a=r.age;
  const st=a<g.e?['n','伸び盛り']:a<=g.d?['j','円熟']:['k','下り坂'];
  let y=null;if(st[0]!=='k'){let mk=10;try{mk=me().oy.meki||10;}catch(e){}
   const h=((r.id*2654435761)>>>0)%5-2,err=Math.round(h*Math.max(0,14-mk)/8);y=Math.max(1,Math.ceil(g.d-a)+err);}
  return {c:st[0],t:st[1],y:y};};
 const LG='<div class="aglg"><span><span class="agt n">伸び盛り</span>稽古でどんどん伸びる</span><span><span class="agt j">円熟</span>伸びはゆっくり、力はいちばん高い時期</span><span><span class="agt k">下り坂</span>年齢で力が落ちていく</span><span class="agn">「あと N 年」は下り坂までの親方の見立て</span></div>';
 const rd0=render;render=function(){const x=rd0.apply(this,arguments);try{const b=document.querySelector('#app .kbb');if(b&&!b.querySelector('.aglg')){
   b.querySelectorAll('b.nm').forEach(e=>{const m=(e.getAttribute('onclick')||'').match(/showR\((\d+)\)/);if(!m)return;const r=G.R[+m[1]];if(!r)return;const T=agTag(r);if(!T)return;
    e.insertAdjacentHTML('afterend','<span class="agt '+T.c+'">'+T.t+'</span>'+(T.y?'<span class="agy">あと '+T.y+' 年</span>':''));
    const sm=e.parentNode.querySelector('small');if(sm&&r.age!=null&&sm.textContent.indexOf('歳')<0)sm.textContent+='・'+Math.floor(r.age)+' 歳';});
   const t=b.querySelector('.kvtw');if(t)t.insertAdjacentHTML('beforebegin',LG);}}catch(e){console.error(e);}return x;};
 document.head.insertAdjacentHTML('beforeend','<style>.agt{display:inline-block;font-size:11px;padding:1px 7px;border-radius:9px;margin-left:6px;vertical-align:1px;font-weight:700;white-space:nowrap}.agt.n{background:#1f3a24;color:#8fe0a0;border:1px solid #3c7a48}.agt.j{background:#3a3016;color:#f0c860;border:1px solid #8a6e2a}.agt.k{background:#3a2420;color:#e8a090;border:1px solid #7a4438}.agy{font-size:11px;opacity:.65;margin-left:4px;white-space:nowrap}.aglg{display:flex;gap:6px 14px;flex-wrap:wrap;font-size:12px;opacity:.9;margin:6px 0 2px;align-items:center}.aglg .agt{margin:0 4px 0 0}.agn{opacity:.6}</style>');
})();
