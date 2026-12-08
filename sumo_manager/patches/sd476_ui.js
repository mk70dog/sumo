/* v473 親方・部屋付き親方の外出を「日数」で(ダルマさん「見に行くと一週間稽古が見れなくなるが見直しが必要では? 1 人に会いに行くと 2〜3 日など」→ 案 → 見本 sd1・sd2 →「実施」)。
 稽古は週 6 日、外に出られるのは週 4 日まで(推定)。近場(関東)1 日・ほかの国内 2 日・遠方(北海道・沖縄・海外)3 日(推定)。
 稽古への響きは留守の日数 ÷ 6 週ぶん(6 日で前の 1 週の留守と同じ)。3 日以上留守の週は、親方が直接見る弟子が 1 人に。
 手がかりの「確かめに行く」は、親方・部屋付き親方・マネージャーから選ぶ(目利きは親方と部屋付き親方だけ。マネージャーは人脈でうわさが本当かだけ)。 */
(function(){
 const OYMAX=4,COMAX=4;
 const KANTO=/東京|神奈川|埼玉|千葉|茨城|栃木|群馬/;
 window.vDaysH=function(home,fr){home=String(home||'');if(fr||/北海道|沖縄/.test(home))return 3;if(KANTO.test(home))return 1;return 2;};
 window.vDays=function(p){const r=p&&p.r||{};return vDaysH(r.home,r.fr);};
 window.vDaysL=function(d){return d===1?'近場 1 日':d===3?'遠方 3 日':'2 日';};
 window.oyD=function(){return (G.tmp&&G.tmp.oyD)||0;};
 window.coD=function(sid){return (G.tmp&&G.tmp.coD&&G.tmp.coD[sid])||0;};
 window.oyLeft=function(){return Math.max(0,OYMAX-oyD());};
 window.coLeft=function(sid){return Math.max(0,COMAX-coD(sid));};
 window.oyAw=function(){return (G.tmp&&G.tmp.away||0)+oyD()/6;};
 window.coAw=function(){const c=G.tmp&&G.tmp.coD||{};let s=0;for(const k in c)s+=c[k];const n=Math.max(1,(G.staff||[]).filter(x=>x.role==='co').length);return (G.tmp&&G.tmp.coAway||0)+s/6/n;};
 window.addOyD=function(d,why){G.tmp=G.tmp||{};G.tmp.oyD=(G.tmp.oyD||0)+d;(G.tmp.oyL=G.tmp.oyL||[]).push([why,d]);};
 window.addCoD=function(sid,d,why){G.tmp=G.tmp||{};G.tmp.coD=G.tmp.coD||{};G.tmp.coD[sid]=(G.tmp.coD[sid]||0)+d;(G.tmp.coL=G.tmp.coL||[]).push([sid,why,d]);};
 /* 会いに行く:日数が足りるか(親方・部屋付き親方それぞれ) */
 const tp0=trackPros;trackPros=function(cid,who){const p=G.pros.find(x=>x.cid===cid);if(p&&G.phase==='train'&&p.lastV!==vWk()){const d=vDays(p);const k=who==null?'oy':who;
   if(String(k)==='oy'){if(d>oyLeft())return '今週は親方はもう外に出られません(あと '+oyLeft()+' 日・この子は '+vDaysL(d)+')。来週また行けます。';}
   else if(coLeft(k)<d)return '今週はこの親方はもう外に出られません(あと '+coLeft(k)+' 日)。';}
  const r=tp0.apply(this,arguments);
  try{if(p&&G.phase==='train'&&p.lastV===vWk()&&!p._dd){p._dd=vWk();const d=vDays(p);const k=who==null?'oy':who;if(String(k)==='oy')addOyD(d,p.n+'に会いに行く');else{const s=G.staff.find(x=>String(x.sid)===String(k));addCoD(k,d,p.n+'に会いに行く('+(s?s.n:'部屋付き親方')+')');}}
   else if(p&&p._dd!==vWk())p._dd=null;}catch(e){}
  return r;};
 /* 手がかりを確かめに行く:誰が行くかを選ぶ */
 const mg=()=>(G.staff||[]).filter(s=>s.role==='sc').sort((a,b)=>(b.sk.net||0)-(a.sk.net||0))[0];
 const MGC=5;
 window.mmKakeUI=function(id){const k=(G.kake||[]).find(x=>x.id===id);if(!k)return;const d=vDaysH(k.m.p.r.home,k.m.p.r.fr);const tr=G.phase==='train';
  const opt=(on,ttl,tag,desc,fn)=>'<button class="btn" style="text-align:left;padding:10px 14px;display:block;width:100%" '+(on?'':'disabled ')+'onclick="'+fn+'"><b style="font-size:16px">'+ttl+'</b> <small style="color:#e7b94a;margin-left:8px">'+tag+'</small><div style="font-size:12px;opacity:.8;margin-top:3px">'+desc+'</div></button>';
  let h='<h2>手がかりを確かめに行く</h2><p class="kaku" style="font-size:14px">'+esc(k.tx)+'('+esc(k.src)+')</p><div style="display:grid;gap:8px">';
  const om=me().oy.meki||10;
  h+=opt(!tr||oyLeft()>=d,'親方',(tr?vDaysL(d)+'・留守(あと '+oyLeft()+' 日)':'場所中'),'うわさが本当か・どれくらいの子か、両方わかる(目利き '+om+')。'+(tr?'留守の日は稽古が少し手薄に(−'+(Math.round(d/6*4*10)/10)+'%)':''),"mmKakeGo2('"+id+"','oy')");
  (G.staff||[]).filter(s=>s.role==='co').forEach(s=>{const mk=s.sk.meki||8;h+=opt(!tr||coLeft(s.sid)>=d,'部屋付き親方 '+esc(s.n),(tr?vDaysL(d)+'・留守(あと '+coLeft(s.sid)+' 日)':'場所中'),'目利き '+mk+' で両方わかる。親方は部屋に残る。この親方の指導が少し減る',"mmKakeGo2('"+id+"','"+s.sid+"')");});
  const M=mg();h+=opt(!!M&&G.money>=MGC,M?'マネージャー '+esc(M.n):'マネージャー',M?MGC+' 万円・親方は留守にならない':'いません',M?'人脈 '+(M.sk.net||0)+' で、うわさが本当かだけ調べる。力の見立ては「?」のまま(あとで親方が親に会いに行くとわかる)':'マネージャーを雇うと頼めます',"mmKakeGo2('"+id+"','mg')");
  h+='</div><div class="btns" style="margin-top:10px"><button class="btn" onclick="closeM()">あとで</button></div>';openM(h);};
 window.mmKakeGo2=function(id,who){const k=(G.kake||[]).find(x=>x.id===id);if(!k){closeM();return;}const m=k.m,d=vDaysH(m.p.r.home,m.p.r.fr),tr=G.phase==='train';
  let pDet,nm,dud=!!m.dud;
  if(who==='oy'){if(tr&&oyLeft()<d)return;pDet=.55+(me().oy.meki||10)*.025;nm='親方';if(tr)addOyD(d,'手がかりを確かめに('+m.p.r.home+')');}
  else if(who==='mg'){const M=mg();if(!M||G.money<MGC)return;G.money-=MGC;pDet=.25+(M.sk.net||0)*.03;nm='マネージャー '+M.n;}
  else{const s=G.staff.find(x=>String(x.sid)===String(who));if(!s)return;if(tr&&coLeft(s.sid)<d)return;pDet=.45+(s.sk.meki||8)*.025;nm=s.n;if(tr)addCoD(s.sid,d,'手がかりを確かめに('+s.n+')');}
  pDet=Math.min(.97,pDet);
  if(dud&&k.s!=='sch'&&Math.random()<pDet){G.kake=G.kake.filter(x=>x!==k);addNews('手がかり:'+nm+'が'+k.src+'の話を確かめに行き、うわさほどの子ではないと見抜きました。');save();render();closeM();alertM('うわさほどではなかった',nm+'が確かめに行きましたが、うわさほどの子ではありませんでした。早めにわかったので、時間をむだにせずにすみました。');return;}
  m.dud=0;const o=mmKakeGo(id);m.dud=dud;if(!o){closeM();return;}
  if(o.ok){if(who==='mg')m.nosee=1;else if(who==='oy')m.en=Math.min(100,m.en+2);m.hist[0].t+='('+nm+'が確かめた)';}
  save();render();closeM();alertM(o.ok?'手がかりの子に会えた':'空振り',o.t+(o.ok&&who==='mg'?'力の見立ては「?」です。親方が親に会いに行くとわかります。':''));};
 /* 今週の親方の予定(新弟子タブの上) */
 window.sdBand=function(){if(!G||G.phase!=='train')return '';const od=Math.min(6,Math.ceil(oyD())),aw=G.tmp&&G.tmp.away||0;
  let dots='';for(let i=0;i<6;i++){const out=aw>0||i<od;dots+='<i class="'+(out?'o':'')+'">'+(out?'外':'稽')+'</i>';}
  const L=(G.tmp&&G.tmp.oyL||[]).map(x=>esc(x[0])+'('+x[1]+' 日)');const loss=Math.round(4*Math.min(3,oyAw())*10)/10;
  const co=(G.staff||[]).filter(s=>s.role==='co').map(s=>esc(s.n)+':あと '+coLeft(s.sid)+' 日');
  return '<div class="pn sdb"><b class="t">今週の親方の予定</b><span class="d">'+dots+'</span><span class="l">'+(aw>0?'今週は親方は部屋を空けています':'外に出られるのは <b>あと '+oyLeft()+' 日</b>(週 '+OYMAX+' 日まで)')+'</span>'+
   '<span class="s">'+(L.length?L.join('・')+'・稽古の伸び −'+loss+'%':'まだ外に出ていません。会いに行く日数:近場(関東)1 日・ほかの国内 2 日・遠方(北海道・沖縄・海外)3 日')+(co.length?'。部屋付き親方 '+co.join('・'):'')+'</span></div>';};
 const sc0=scoutHTML;scoutHTML=function(){const h=sc0.apply(this,arguments);try{const b=sdBand();if(!b)return h;return b+h;}catch(e){return h;}};
 document.head.insertAdjacentHTML('beforeend','<style>.sdb{padding:10px 14px!important;display:flex;align-items:center;gap:8px 14px;flex-wrap:wrap}.sdb .t{color:#e7b94a;font-size:15px}.sdb .d{display:inline-flex;gap:4px}.sdb .d i{width:30px;height:22px;border-radius:5px;display:inline-flex;align-items:center;justify-content:center;font-style:normal;font-size:11px;background:#2a3648;color:#9cc3f0}.sdb .d i.o{background:#c9a24a;color:#1d1a16}.sdb .l{font-size:14px}.sdb .l b{font-size:17px;color:#f2d27a}.sdb .s{font-size:12px;opacity:.75;flex-basis:100%}</style>');
})();
