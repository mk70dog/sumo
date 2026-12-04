/* v365 新弟子集めの作り直し 第1弾:画面(見本 scr1 の名簿〈目盛り〉+ scr2 の話し合い〈会話〉・入門会見) */
(function(){
const CSS='<style id="mmcss">.srt{display:flex;gap:8px;margin:0 0 10px}.srt button{flex:1;padding:8px;border:1px solid #c9a24a;background:#1d1a16;color:#e8dcc0;border-radius:8px;font-size:14px;cursor:pointer}.srt button.on{background:#c9a24a;color:#1a1408;font-weight:700}'+
'.mm{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:10px}.mmc{border:1px solid #ffffff2a;border-radius:10px;padding:10px 12px;background:#ffffff08}.mmc.of{border-style:dashed}'+
'.mmc h4{margin:0;font-size:17px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}.mmc h4 small{font-size:12px;opacity:.75;font-weight:400}.mmc .yr{font-size:12px;padding:1px 6px;border-radius:4px;background:#c9a24a33;color:#e8c46a}'+
'.mmc .row{display:flex;justify-content:space-between;gap:6px;font-size:13px;margin-top:4px}.mmc .grow{color:#8fc98f}.mmc .down{color:#e07a62}'+
'.mmc .en{margin-top:6px;font-size:12px}.mmc .enb{position:relative;height:10px;border-radius:5px;background:#ffffff18;overflow:hidden;margin:3px 0}.mmc .enb i{position:absolute;top:0;bottom:0;left:0;background:#d8b35a}.mmc .enb i.rv{background:#7fb0d8;opacity:.8}.mmc .rvl{display:flex;justify-content:space-between;opacity:.85;gap:6px}'+
'.mmc .nw{margin-top:6px;font-size:12px;border-left:3px solid #c9a24a;padding-left:6px;opacity:.9}.mmc .acts{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.mmc .acts button{font-size:12px;padding:5px 8px;border-radius:6px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;cursor:pointer}.mmc .acts button:disabled{opacity:.4}.mmc .acts button small{opacity:.7;margin-left:3px}'+
'.mmh{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0}.mmh .hp{border:1px solid #ffffff2a;border-radius:10px;padding:8px;text-align:center;font-size:13px}.mmh .f{font-size:26px}.mmh .g{height:8px;border-radius:4px;background:#ffffff18;overflow:hidden;margin:4px 0}.mmh .g i{display:block;height:100%;background:#8fc98f;transition:width .3s}.mmh .w{display:inline-block;font-size:11px;padding:1px 5px;margin:2px;border-radius:3px;border:1px solid #c9a24a88}'+
'.mmp{display:grid;grid-template-columns:1fr 1fr;gap:6px}.mmp button{text-align:left;font-size:13px;padding:7px 9px;border-radius:8px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;cursor:pointer}.mmp button.on{background:#c9a24a33;border-color:#f3c64a}.mmp button small{display:block;font-size:11px;opacity:.75;margin-top:2px}.mmp button .k{color:#e07a62}'+
'.mmt{max-height:260px;overflow:auto;margin:8px 0}.mmt .q{margin:6px 0;padding:7px 10px;border-radius:10px;background:#ffffff10;font-size:13px}.mmt .q b{color:#e8c46a}.mmt .q.me{background:#c9a24a22;margin-left:40px}'+
'.mmhap{text-align:center}.mmhap .t1{font-size:14px;opacity:.85}.mmhap .t2{font-size:32px;letter-spacing:.15em;margin:10px 0;color:#f3c64a;font-family:Dela,serif}.mmhap .t2.lose{color:#9fb3c8}.mmhap .qq{margin:10px auto;max-width:520px;text-align:left;padding:8px 10px;border-radius:10px;background:#ffffff10;font-size:14px}'+
'.mmhap .why{font-size:13px;margin:8px auto;max-width:520px;text-align:left;border-top:1px dashed #ffffff33;padding-top:6px}.mmhap .rl{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin:8px 0;font-size:12px}.mmhap .rl span{padding:3px 8px;border-radius:6px;border:1px solid #ffffff33}.mmhap .rl .win{border-color:#f3c64a;color:#f3c64a}'+
'@media (max-width:600px){.mmh{gap:4px}.mmh .hp{padding:5px;font-size:12px}.mmh .f{font-size:20px}.mmh .w{font-size:10px;margin:1px}.mmt .q.me{margin-left:16px}.mmp{grid-template-columns:1fr}.mm{grid-template-columns:1fr}}</style>';
document.head.insertAdjacentHTML('beforeend',CSS);
const oyn=()=>{try{return me().n+'親方';}catch(e){return '親方';}};
function enBar(m){const rv=m.rv.slice().sort((a,b)=>b.v-a.v);const top=rv[0];
 return '<div class="en">縁の深さ<div class="enb"><i style="width:'+Math.round(m.en)+'%"></i></div>'+(top?'<div class="enb"><i class="rv" style="width:'+Math.round(top.v)+'%"></i></div>':'')+
  '<div class="rvl"><span>'+esc(me().n)+' '+Math.round(m.en)+'</span><span>'+(rv.length?rv.map(x=>esc(G.heya[x.h].n)+' '+Math.round(x.v)).join('・'):'ほかの部屋は来ていない')+'</span></div></div>';}
function left(m){if(m.skip>G.bnum)return '大学を出るまで あと '+Math.ceil((m.skip-G.bnum)/6)+' 年';const y=m.gr<=3?3-m.gr:6-m.gr;return y<=0?'今年の春に卒業':'卒業まで あと '+y+' 年';}
function card(m,off){const p=m.p,r=p.r;const g=gradeOf(p);
 let h='<div class="mmc'+(off?' of':'')+'"><h4>'+esc(p.n)+' <span class="yr">'+mmGrName(m.gr,m)+'</span><small>'+esc(r.home||'')+'</small>'+(g?'<span class="yr">素質 '+g+'</span>':'')+'</h4>'+
  '<div class="row"><span>体:'+r.ht+'cm・'+r.w+'kg</span><span>'+left(m)+'</span></div>';
 if(off)return h+'<div class="row"><span>'+(m.p.star?'地元で評判の子':'大会で見かけた子')+'。'+(m.rv.length?'ほかの部屋も目を付けている':'まだ、どこの部屋も声をかけていない')+'</span></div><div class="acts"><button onclick="mmAddUI(\''+m.id+'\')">見守りの名簿に入れる</button></div></div>';
 const nw=m.hist[0];
 h+=enBar(m)+(m.mom?'<div class="row"><span class="down">母親が入門に反対している</span></div>':'')+(m.sp>=50?'<div class="row"><span class="down">ほかの競技にも気持ちが向いている</span></div>':'')+
  (nw?'<div class="nw">'+esc(bnameS(nw.b))+':'+esc(nw.t)+'</div>':'')+'<div class="acts">';
 const yr=Math.floor((G.bnum-1)/6);
 Object.keys(MM_ACT).forEach(k=>{const A=MM_ACT[k];const dis=(A.y&&m.act[k+'Y']===yr)||m.act[k]===G.bnum||G.money<A.c;
  h+='<button '+(dis?'disabled':'')+' onclick="mmActUI(\''+m.id+'\',\''+k+'\')">'+A.t+'<small>'+(A.c?A.c+' 万円':A.away?'親方が 1 週留守':'無料')+(A.y?'・年 1 回':'')+'</small></button>';});
 return h+'<button onclick="mmDropUI(\''+m.id+'\')">名簿から外す</button></div></div>';}
function gradeOf(p){try{if(p.ep==null)return '';const e=p.ep;return e>=16?'S':e>=14.5?'A':e>=13?'B':e>=11.5?'C':'D';}catch(e){return '';}}
function bnameS(b){try{return bname(b);}catch(e){return '';}}
function mimiHTML(){mmInit();let h='<div class="pn"><h2>見守りの名簿<span class="sub">何年も先の入門を見すえて、縁を深める('+G.mimi.length+'/6 人)</span></h2>'+
 '<p class="mute" style="font-size:12px;margin:0 0 8px">中学・高校の有望な子に早くから目を付けます。毎年、背が伸びたり、ほかの競技に気持ちが移ったりします。卒業の年の初場所のあと、縁が深ければ本人・父・監督と話し合います。</p>';
 h+=G.mimi.length?'<div class="mm">'+G.mimi.map(m=>card(m,0)).join('')+'</div>':'<p class="kaku">まだ誰もいません。下の「気になる子」から名簿に入れます。</p>';
 h+='</div><div class="pn"><h2>気になる子<span class="sub">大会や地元のうわさで見かけた子(場所ごとに入れ替わる)</span></h2>'+(G.mimiOf.length?'<div class="mm">'+G.mimiOf.map(m=>card(m,1)).join('')+'</div>':'<p class="kaku">今は、目に留まった子はいません。</p>')+'</div>';
 if(G.mmQ&&G.mmQ.length)h+='';return h;}
const sh=scoutHTML;
scoutHTML=function(){mmInit();const t=UI.scT==='mm';const bar='<div class="srt"><button class="'+(t?'':'on')+'" onclick="UI.scT=\'\';render()">今年の候補</button><button class="'+(t?'on':'')+'" onclick="UI.scT=\'mm\';render()">見守りの名簿 <small>'+G.mimi.length+'</small></button></div>';
 if(t)return bar+mimiHTML();return bar+sh.apply(this,arguments);};
window.mmAddUI=function(id){const m=mmAdd(id);if(/6 人/.test(m))alertM('名簿がいっぱい',m);save();render();};
window.mmDropUI=function(id){mmDrop(id);save();render();};
window.mmActUI=function(id,k){const m=mmAct(id,k);if(!/深まり/.test(m))alertM('できません',m);save();render();};
/* 話し合い(会話の形) */
let PK=[];
function talkHTML(e){const m=(G.mimi||[]).find(x=>x.id===e.mid);if(!m)return '<p>相手がいません。</p><button class="btn main" onclick="closeM()">OK</button>';
 const f=mmFeel(m,PK);const face=v=>v>=65?'🙂':v>=45?'😐':'😟';
 const ppl=[['本人',f.self,[m.wants.self]],['父',f.dad,[m.wants.dad].concat(m.mom?['母親も反対']:[])],['監督',f.coach,[m.wants.coach]]].map(x=>'<div class="hp"><div class="f">'+face(x[1])+'</div><b>'+x[0]+'</b><div class="g"><i style="width:'+x[1]+'%"></i></div>'+x[2].map(w=>'<span class="w">'+esc(w)+'</span>').join('')+'</div>').join('');
 const talk='<div class="mmt"><div class="q"><b>父</b>'+esc(MM_LINE[m.wants.dad]||'')+'</div>'+(m.mom?'<div class="q"><b>母</b>「相撲の世界は、やっぱり心配で…」</div>':'')+'<div class="q"><b>本人</b>'+esc(MM_LINE[m.wants.self]||'')+'</div><div class="q"><b>監督</b>'+esc(MM_LINE[m.wants.coach]||'')+'</div>'+
  (m.rv.length?'<div class="q"><b>監督</b>「'+m.rv.map(x=>esc(G.heya[x.h].n)).join('・')+'部屋さんからも、お話をいただいていましてね」</div>':'')+
  '<div class="q me"><b>'+esc(oyn())+'</b>'+(PK.length?PK.map(k=>esc(MM_PROM.find(x=>x.k===k).t)).join(' '):'「……」(何と答えるか)')+'</div></div>';
 const btn=MM_PROM.filter(x=>x.k!=='none').map(x=>{const on=PK.indexOf(x.k)>=0;const dis=x.k==='wait'&&m.skip;return dis?'':'<button class="'+(on?'on':'')+'" onclick="mmPk(\''+e.id+'\',\''+x.k+'\')">'+esc(x.t)+'<small>'+esc(x.ar?x.ar+'・':'')+esc(x.h)+(x.k==='sek3'?' <span class="k">守れないと不満</span>':'')+'</small></button>';}).join('');
 return '<h2>話し合い:'+esc(m.p.n)+'('+mmGrName(m.gr,m)+'・'+esc(m.p.r.home||'')+')</h2>'+talk+'<div class="mmh">'+ppl+'</div><h3 style="margin:6px 0">親方の言葉(2 つまで)<span class="sub">約束は覚えられています</span></h3><div class="mmp">'+btn+'</div>'+
  '<div class="btns" style="margin-top:8px"><button class="btn main" onclick="mmTalkGo(\''+e.id+'\')">'+(PK.length?'これで話をまとめる':'約束はせずに話をまとめる')+'</button><button class="btn" onclick="closeM()">あとで</button></div>';}
window.mmPk=function(id,k){const i=PK.indexOf(k);if(i>=0)PK.splice(i,1);else{if(PK.length>=2)PK.shift();PK.push(k);}const e=G.ev.find(x=>x.id===id);if(e)openM(talkHTML(e));};
window.mmTalkOpen=function(id){PK=[];const e=G.ev.find(x=>x.id===id);if(e)openM(talkHTML(e));};
window.mmTalkGo=function(id){const ks=PK.length?PK.slice():['none'];PK=[];G.mmQ=[];resolveEv(id,ks);save();closeM();render();mmShowNext();};
/* 入門会見 */
function hapHTML(o){const head={me:me().n+'部屋',lose:(o.to||'ほかの')+'部屋',wait:'学校を出てから',school:'高校へ進学',none:'大学へ進学',test:'検査で不合格'}[o.res]||'';
 const rl=(o.list||[]).length>1?'<div class="rl">'+o.list.map(x=>'<span class="'+(x.w?'win':'')+'">'+esc(x.n)+(x.w?' ◎':'')+'</span>').join('')+'</div>':'';
 let why='';if(o.res==='me'){why=(o.sn?'四股名は「'+esc(o.sn)+'」。':'')+((o.yak||[]).length?'<br><span class="mute">約束 '+o.yak.map(y=>esc(y.t)+'(期限 '+esc(bnameS(y.until))+')').join('・')+' は覚えられています。守れないと本人と家族の不満に。</span>':'');}
 if(o.res==='lose'&&o.why)why='<span class="mute">'+esc(o.why)+'</span>';
 return '<div class="mmhap"><div class="t1">'+(o.res==='me'||o.res==='lose'?'入門会見の会場で、'+esc(o.n)+'くんがマイクの前に座りました。':esc(o.n)+'くんの進む道が決まりました。')+'</div><div class="qq">'+esc(o.q||'')+'</div><div class="t2'+(o.res==='me'?'':' lose')+'">'+esc(head)+'</div>'+rl+(why?'<div class="why">'+why+'</div>':'')+'<div class="btns"><button class="btn main" onclick="closeM();mmShowNext()">OK</button></div></div>';}
window.mmShowNext=function(){if(!G.mmQ||!G.mmQ.length)return;const o=G.mmQ.shift();save();openM(hapHTML(o));};
/* 場所後の出来事:話し合いは専用の画面で */
const _doEv=window.doEv||doEv;
doEv=window.doEv=function(id,i){const e=G.ev.find(x=>x.id===id);if(e&&e.k==='mmTalk'){mmTalkOpen(id);return;}return _doEv(id,i);};
EVT.mmTalk.c=e=>['話し合いの席につく'];
const _rd=render;render=function(){const x=_rd.apply(this,arguments);try{if(G&&!UI.title&&G.mmQ&&G.mmQ.length&&!document.getElementById('mdl').classList.contains('on'))mmShowNext();}catch(e){}return x;};
})();
