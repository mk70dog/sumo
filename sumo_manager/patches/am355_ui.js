/* v352 新弟子の候補(ダルマさん「新弟子 大学生なのにまげをゆっている」「2相撲で同じ同姓同名で同じ大学同じ出身地だが身長体重画像が違う 同一人物なの?」→「実施」)
   ①大会で上位の選手を候補にするとき、二人相撲ではプレイヤーごとに prosFromAma で作り直していた(身長・体重・素質がくじで別々)。
     1 回だけ作って(prosCopy で写す)、どちらのプレイヤーでも同じ体・素質・遅咲きにする。見立て・他部屋の関心はプレイヤーごと。
   ②どちらかの部屋(ほかの部屋も)に入門が決まったら、ほかのプレイヤーの候補一覧から消す(prosDedup。同じ r.id か同じ大会の選手 r.amaId)。
     見に行ったことのある候補なら、部屋日誌に「候補だった○○は、△△部屋への入門を決めました」。
   ③候補の絵は人ごとに決まる「入門したて(ざんばら)」の絵(名前と出身地から決める)。2 台で同じ絵になり、まげの絵は出ない。
     部屋の弟子と同じ顔になることがある(入門のとき、重なれば vpAssign が別の人に替える)。モンゴル以外の外国出身は今までの絵。 */
function prosCopy(p0){try{if(typeof blInit==='function')blInit(p0);}catch(e){}const p=JSON.parse(JSON.stringify(p0));p.r.h=ME();return p;}
function prosDedup(){if(!G||!G.R)return;const ids=new Set(),am={};
 for(const id in G.R){const r=G.R[id];if(!r||r.h==null||r.h<0)continue;ids.add(String(r.id));if(r.amaId!=null)am[r.amaId]=r;}
 forP(()=>{if(!G.pros)return;G.pros=G.pros.filter(p=>{if(!p||!p.r)return true;const r=ids.has(String(p.r.id))?G.R[p.r.id]:(p.r.amaId!=null?am[p.r.amaId]:null);if(!r)return true;
  if(r.h===ME())return false;
  if(p.v>=1)try{addNews('候補だった'+p.n+'('+(p.sch?schLabel(p.sch):p.kind)+')は、'+G.heya[r.h].n+'部屋への入門を決めました。四股名は「'+r.n+'」。');}catch(e){}
  return false;});});}
{const r0=render0;render0=function(){try{if(!UI.title)prosDedup();}catch(e){}return r0.apply(this,arguments);};}
{const d0=doWeek;doWeek=function(){const x=d0.apply(this,arguments);try{prosDedup();}catch(e){}return x;};}
(function(){const JP=[0,1,2,3,4,5,6,7,8,9],MN=[10,11];
 function kindP(p){const r=p.r;if(r.fr)return (typeof frReg==='function'&&frReg(r)==='mn')?'mn':null;return 'jp';}
 window.scPic=function(p){if(!p||!p.r)return null;let src=null;
  try{if(typeof VARI!=='undefined'){const k=kindP(p);if(k){const P=k==='mn'?MN:JP;const h=String(p.n+'|'+(p.r.home||'')).split('').reduce((a,c)=>(a*31+c.charCodeAt(0))>>>0,7);
   p.r.vp=P[h%P.length];if(VARI[p.r.vp])src=VARI[p.r.vp][0];}}}catch(e){}
  if(!src)try{src=genPic(p.r);}catch(e){}return src;};})();
