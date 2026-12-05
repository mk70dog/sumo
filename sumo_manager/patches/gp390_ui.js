/* v387 見本 scr17:ジェミニの絵を弟子に。同じ人の絵で 新弟子→ざんばら→ちょんまげ→関取(化粧まわし)。歩みの絵は記録タブ、まだ来ていない時期は出さない。本物の力士は浴衣の切りかえ */
(function(){const GI=__G__,YKR=__YKR__,NF=__NF__,NM=__NM__;
 const F=window.__GPF,B=window.__GPB,M=window.__GPM;
 try{Object.keys(NF).forEach(k=>{if(F&&!F[k])F[k]=NF[k];});Object.keys(NM).forEach(k=>{if(M&&!M[k])M[k]=NM[k];});
  Object.keys(GI).forEach(k=>{if(!GI[k]['1']&&B&&B[k])GI[k]['1']=B[k];if(B&&!B[k]&&GI[k]['1'])B[k]=GI[k]['1'];});}catch(e){}
 document.head.insertAdjacentHTML('beforeend','<style id="gpcss">.gpt{display:flex;gap:4px;margin-top:10px;justify-content:flex-start}.gpt button{font-size:12px;padding:4px 10px;border-radius:14px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;cursor:pointer}.gpt button.on{background:#c9a24a;color:#1a1408;font-weight:700}'+
  '.gpstg{margin:10px 0;padding:10px;border:1px solid #ffffff22;border-radius:10px}.gpstg h3{margin:0 0 6px;font-size:14px}.gpstg .row{display:flex;gap:8px;overflow-x:auto}.gpstg figure{margin:0;text-align:center;font-size:11px;flex:none}.gpstg img{width:80px;height:178px;object-fit:cover;border-radius:6px;border:1px solid #c9a24a66;display:block}.gpstg figure.now img{border:2px solid #f3c64a}</style>');
 const ORD=[['1','新弟子'],['z','ざんばら'],['2','ちょんまげ'],['k','関取'],['3','ベテラン']];
 function fake(r){return r&&!(typeof PIMG!=='undefined'&&PIMG[r.n]);}
 function wasSeki(r){try{if(r.d<=1||(r.best!=null&&r.best<divStart(2)))return true;return /横綱|大関|関脇|小結|前頭|十両/.test(String(r.bestS||'')+(typeof bestRankAll==='function'?bestRankAll(r)||'':''));}catch(e){return false;}}
 /* いまの時期:関取なら化粧まわし、34 歳からは年かさの絵(あれば)、入門 1 年まで新弟子、2 年半までざんばら、そのあとちょんまげ */
 function stg(r){const g=GI[r.gp];const yrs=r.join!=null?(G.bnum-r.join)/6:Math.max(0,(r.age||16)-16);if(r.d<=1)return 'k';if((r.age||0)>=34&&g['3'])return '3';if(yrs<1)return '1';if(yrs<2.5&&g.z)return 'z';if(yrs<2.5)return '1';return '2';}
 function gpOK(r){return r&&r.gp&&GI[r.gp]&&r.h===ME()&&fake(r);}
 /* 部屋の架空の弟子に絵の人を決める(新弟子の札から来た弟子は同じ人のまま) */
 function gpAssign(){try{if(!G||!G.R||typeof pzFace!=='function')return;own().forEach(r=>{if(fake(r)&&(!r.gp||!GI[r.gp]))pzFace({r:r,cid:'r'+r.id,kind:r.fr?'海外':''});});}catch(e){}}
 window.gpPic=function(r,s){if(!gpOK(r))return null;s=s||stg(r);return GI[r.gp][s]||GI[r.gp]['2'];};
 const p0=piOfR;piOfR=function(r){return gpPic(r)||p0(r);};
 let YK=0;window.gpYK=function(v,id){YK=v;showR(id);};
 const btn=id=>'<div class="gpt"><button class="'+(YK?'':'on')+'" onclick="gpYK(0,'+id+')">まわし</button><button class="'+(YK?'on':'')+'" onclick="gpYK(1,'+id+')">浴衣</button></div>';
 const s0=showR;showR=function(id){gpAssign();const x=s0.apply(this,arguments);try{const r=G.R[id];const f=document.querySelector('#mbox figure.pim1');if(!r||!f)return x;const im=f.querySelector('img');
   if(!gpOK(r)){if(YKR[r.n]&&im){if(YK)im.src=YKR[r.n];f.insertAdjacentHTML('beforeend',btn(id));}return x;}
   const g=GI[r.gp],s=stg(r);if(im)im.src=YK&&g.y?g.y:gpPic(r);if(g.y)f.insertAdjacentHTML('beforeend',btn(id));
   const rt=document.querySelector('#mbox .rtabs');
   if((UI.rtab||0)===2&&rt){const ci=ORD.findIndex(t=>t[0]===s);
    const L=ORD.filter((t,i)=>g[t[0]]&&(t[0]===s||(i<ci&&t[0]!=='3'&&t[0]!=='k')||(t[0]==='k'&&wasSeki(r))));
    rt.insertAdjacentHTML('afterend','<div class="gpstg"><h3>'+esc(r.n)+'の歩み</h3><div class="row">'+L.map(t=>'<figure class="'+(t[0]===s?'now':'')+'"><img src="'+g[t[0]]+'" alt=""><figcaption>'+t[1]+'</figcaption></figure>').join('')+'</div></div>');}
 }catch(e){}return x;};
 const R0=render;render=function(){gpAssign();return R0.apply(this,arguments);};
})();
