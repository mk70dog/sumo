/* v498 目利きは経験で上がる:部屋付き親方と海外視察にも広げる(ダルマさん「親方・部屋付き親方は新弟子に会いにいく・海外視察に行く経験を積むことで目利きのスキルが上がる?」→ 親方の会いに行くだけだった(v419)→ 案 →「実施」)。
 部屋付き親方:会いに行くたびに経験 0.15、たまって 1 になると目利き +1(上限 18)。親方と同じ。
 海外視察:戻ったときに、行った人(親方/部屋付き親方)に経験 0.5(5 日で大会・道場を回り、多くの子を見るので会いに行く 3〜4 回分)。量は推定。 */
(function(){
 const coOf=sid=>(G.staff||[]).find(s=>s.role==='co'&&String(s.sid)===String(sid));
 function addMk(who,x,why){try{
  if(who==='oy'){const o=me().oy;if((o.meki||0)>=18)return;o.mkX=(o.mkX||0)+x;while(o.mkX>=1&&o.meki<18){o.mkX-=1;o.meki=Math.min(18,(o.meki||0)+1);addNews(why+'うちに、'+(typeof oyN==='function'?oyN():'親方')+'の見る目が肥えてきました(目利き '+o.meki+')。');}return;}
  const s=coOf(who);if(!s||!s.sk)return;if((s.sk.meki||0)>=18)return;s.mkX=(s.mkX||0)+x;while(s.mkX>=1&&s.sk.meki<18){s.mkX-=1;s.sk.meki=Math.min(18,(s.sk.meki||0)+1);addNews(why+'うちに、部屋付き親方の'+s.n+'の見る目が肥えてきました(目利き '+s.sk.meki+')。');}
 }catch(e){console.error(e);}}
 window.mkAdd=addMk;
 /* 部屋付き親方が会いに行く(親方は v419 のまま) */
 const T0=trackPros;trackPros=function(cid,who){const p=G.pros.find(x=>x.cid===cid);const v0=p?(p.vc||0):0;const r=T0.apply(this,arguments);
  try{if(who!=null&&String(who)!=='oy'&&coOf(who)&&p&&(p.vc||0)>v0)addMk(String(who),.15,'新弟子を見て回る');}catch(e){}return r;};
 /* 海外視察:戻ったとき */
 ['doWeek','nextCycle'].forEach(fn=>{const f0=window[fn];if(typeof f0!=='function')return;window[fn]=function(){const T=G&&G.fsT?{w:G.fsT.w,cn:G.fsT.cn}:null;const r=f0.apply(this,arguments);
  try{if(T&&!G.fsT)addMk(String(T.w)==='oy'?'oy':String(T.w),.5,T.cn+'で多くの子を見てきた');}catch(e){console.error(e);}return r;};});
})();
