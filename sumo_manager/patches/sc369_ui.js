/* v366 新弟子集め 第2弾:画面(見本 scr4:子ごとに担当・手がかり・学校とのつながり・話し合いの同席・体験入門) */
(function(){
document.head.insertAdjacentHTML('beforeend','<style id="mm2css">.mmc .tg{display:inline-block;font-size:11px;padding:1px 6px;border-radius:4px;border:1px solid #c9a24a88;margin:4px 3px 0 0}.mmc .tg.ok{border-color:#8fc98f;color:#8fc98f}.mmc .tg.ng{border-color:#e07a62;color:#e07a62}'+
'.mmc .who{display:flex;align-items:center;gap:8px;margin-top:6px;padding:6px 8px;border-radius:8px;background:#c9a24a14;font-size:12px}.mmc .who .av{width:30px;height:30px;border-radius:50%;background:#3a3226;display:flex;align-items:center;justify-content:center;font-size:14px;border:1px solid #c9a24a88;flex:none}.mmc .who b{color:#e8c46a}.mmc .who .ch{margin-left:auto;white-space:nowrap;flex:none}.mmc .who.none{background:#e07a6214}'+
'.mmpk{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px 0}.mmpk button{text-align:left;padding:8px 10px;border-radius:10px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;font-size:13px;display:flex;gap:8px;align-items:flex-start;cursor:pointer}.mmpk button:disabled{opacity:.4}.mmpk button.on{background:#c9a24a33;border-color:#f3c64a}.mmpk .av{width:34px;height:34px;border-radius:50%;background:#3a3226;display:flex;align-items:center;justify-content:center;flex:none;border:1px solid #c9a24a88}.mmpk small{display:block;font-size:11px;opacity:.85;margin-top:2px}.mmpk .gd{color:#8fc98f}.mmpk .bd{color:#e07a62}'+
'.mmkk{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}.mmkc{border:1px dashed #c9a24a99;border-radius:10px;padding:10px;background:#c9a24a0a;position:relative}.mmkc .src{font-size:11px;opacity:.8;padding-right:60px}.mmkc .tx{font-size:14px;margin:6px 0}.mmkc .q{font-size:12px;opacity:.85}.mmkc .st{position:absolute;right:8px;top:8px;font-size:11px;padding:1px 6px;border-radius:4px;background:#ffffff14}.mmkc button{margin-top:6px;font-size:12px;padding:5px 8px;border-radius:6px;border:1px solid #c9a24a99;background:#1d1a16;color:#e8dcc0;cursor:pointer}'+
'.mmsch{width:100%;border-collapse:collapse;font-size:13px}.mmsch td,.mmsch th{padding:6px;border-bottom:1px solid #ffffff1a;text-align:left}.mmsch .bar{display:inline-block;width:70px;height:8px;border-radius:4px;background:#ffffff18;vertical-align:middle;overflow:hidden;margin-right:4px}.mmsch .bar i{display:block;height:100%;background:#d8b35a}'+
'.mmtk{border:1px solid #ffffff2a;border-radius:10px;padding:10px}.mmtk .day{display:flex;gap:8px;margin:5px 0;font-size:13px}.mmtk .day b{flex:none;width:52px;color:#e8c46a}.mmtk .ev{border-left:3px solid #8fc98f;padding-left:6px}.mmtk .ev.ng{border-color:#e07a62}.mmtags{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.mmtags span{font-size:12px;padding:3px 7px;border-radius:6px;border:1px solid #ffffff2a}'+
'@media (max-width:600px){.mmpk{grid-template-columns:1fr}}</style>');
const AV={mg:'📋',co:'🥋',ok:'👘',dz:'🧑'};
const bn=b=>{try{return bname(b);}catch(e){return '';}};
function grade(p){if(p.ep==null)return '';const e=p.ep;return e>=16?'S':e>=14.5?'A':e>=13?'B':e>=11.5?'C':'D';}
function enBar(m){const rv=m.rv.slice().sort((a,b)=>b.v-a.v);const top=rv[0];
 return '<div class="en">縁の深さ<div class="enb"><i style="width:'+Math.round(m.en)+'%"></i></div>'+(top?'<div class="enb"><i class="rv" style="width:'+Math.round(top.v)+'%"></i></div>':'')+
  '<div class="rvl"><span>'+esc(me().n)+' '+Math.round(m.en)+'</span><span>'+(rv.length?rv.map(x=>esc(G.heya[x.h].n)+' '+Math.round(x.v)).join('・'):'ほかの部屋は来ていない')+'</span></div></div>';}
function left(m){if(m.skip>G.bnum)return '大学を出るまで あと '+Math.ceil((m.skip-G.bnum)/6)+' 年';const y=m.gr<=3?3-m.gr:6-m.gr;return y<=0?'今年の春に卒業':'卒業まで あと '+y+' 年';}
function tags(m){const t=[];const o=own();const kin=o.find(r=>r.home===m.p.r.home);if(kin)t.push(['同じ'+m.p.r.home+'の弟子('+kin.n+')がいる','ok']);
 if(m.p.r.hs&&o.some(r=>r.hs===m.p.r.hs))t.push(['同じ学校の先輩がいる','ok']);if(m.tan&&m.tan.t==='co'){const s=G.staff.find(x=>x.sid===m.tan.id);const k=MM_STY[m.p.r.sty]||'yot';if(s&&s.sk[k]>=Math.max(s.sk.osh,s.sk.yot,s.sk.waz)-1)t.push(['取り口が担当と合う','ok']);}
 if(m.mom)t.push(['母親が反対','ng']);if(m.sp>=50)t.push(['ほかの競技にも気持ちが','ng']);return t.map(x=>'<span class="tg '+x[1]+'">'+esc(x[0])+'</span>').join('');}
function card(m,off){const p=m.p,r=p.r,g=grade(p);
 let h='<div class="mmc'+(off?' of':'')+'"><h4>'+esc(p.n)+' <span class="yr">'+mmGrName(m.gr,m)+'</span><small>'+esc(r.home||'')+'</small>'+(g?'<span class="yr">素質 '+g+'</span>':'')+'</h4>'+
  '<div class="row"><span>体:'+r.ht+'cm・'+r.w+'kg</span><span>'+left(m)+'</span></div>';
 if(off)return h+'<div class="row"><span>'+esc((m.hist[0]||{}).t||'大会で見かけた子')+'。'+(m.rv.length?'ほかの部屋も目を付けている':'まだ、どこの部屋も声をかけていない')+'</span></div><div class="acts"><button onclick="mmAddUI(\''+m.id+'\')">見守りの名簿に入れる</button></div></div>';
 const nw=m.hist[0];h+='<div>'+tags(m)+'</div>'+enBar(m)+(nw?'<div class="nw">'+esc(bn(nw.b))+':'+esc(nw.t)+'</div>':'');
 const t=m.tan&&mmTanOK(m.tan)?m.tan:null;const L=t?mmTanList(m).find(x=>x.t===t.t&&x.id===t.id):null;
 h+=t?'<div class="who"><span class="av">'+AV[t.t]+'</span><div><b>担当:'+esc(mmTanName(t))+'</b><br>'+esc(L?L.d:'')+(L?' → <span class="grow">'+esc(L.g)+'</span>':'')+(L&&L.b?' <span class="down">'+esc(L.b)+'</span>':'')+'</div><button class="ch btn sm" onclick="mmTanUI(\''+m.id+'\')">替える</button></div>'
  :'<div class="who none"><span class="av">?</span><div><b>担当がいません</b><br>担当を決めると、毎場所ひとりでに縁を深めます</div><button class="ch btn sm" onclick="mmTanUI(\''+m.id+'\')">決める</button></div>';
 const yr=Math.floor((G.bnum-1)/6);const tkDis=!mmSummer()||m.act.tkY===yr||G.money<5;
 h+='<div class="acts"><button '+(tkDis?'disabled':'')+' onclick="mmTaikenUI(\''+m.id+'\')">体験入門に招く<small>'+(mmSummer()?'5 万円・3 日':'夏だけ')+'</small></button>';
 ['oya','kyo'].forEach(k=>{const A=MM_ACT[k];if(!A)return;const dis=m.act[k]===G.bnum||G.money<A.c;h+='<button '+(dis?'disabled':'')+' onclick="mmActUI(\''+m.id+'\',\''+k+'\')">'+(k==='oya'?'親方が会いに行く':A.t)+'<small>'+(A.c?A.c+' 万円':'親方が 1 週留守')+'</small></button>';});
 return h+'<button onclick="mmDropUI(\''+m.id+'\')">名簿から外す</button></div></div>';}
function kakeHTML(){const K=G.kake||[];const lb={mg:'うわさ',dz:'弟子の話',ok:'うわさ',sch:'学校から'};const ic={mg:'📋',dz:'🧑',ok:'👘',sch:'🏫'};
 return '<div class="pn"><h2>手がかり<span class="sub">うわさは確かめるまで中身がはっきりしない。誰から来たかで当たりやすさが違う</span></h2>'+(K.length?'<div class="mmkk">'+K.map(k=>'<div class="mmkc"><span class="st">'+lb[k.s]+'</span><div class="src">'+ic[k.s]+' '+esc(k.src)+'</div><div class="tx">'+esc(k.tx)+'</div><div class="q">'+esc(k.q)+'</div><button onclick="mmKakeUI(\''+k.id+'\')">確かめに行く</button></div>').join('')+'</div>':'<p class="kaku">今は手がかりはありません。マネージャーの人脈、弟子の地元、おかみさん、つながりの深い学校から、ときどき話が来ます。</p>')+'</div>';}
function schHTML(){const R=G.rel||{};const L=Object.keys(R).filter(n=>schOf(n)).map(n=>({n:n,v:R[n],ob:alumni(ME(),n)})).filter(x=>x.v>=25||x.ob).sort((a,b)=>b.v-a.v).slice(0,8);
 return '<div class="pn"><h2>学校とのつながり<span class="sub">縁が縁を呼ぶ。名簿から入門した子・活躍した子の学校から、次の子の話が来やすい(40 以上)</span></h2>'+(L.length?'<table class="mmsch"><tr><th>学校</th><th>つながり</th><th>うちの OB</th></tr>'+L.map(x=>'<tr><td>'+esc(schLabel(x.n))+'</td><td><span class="bar"><i style="width:'+Math.min(100,x.v)+'%"></i></span>'+Math.round(x.v)+'</td><td>'+(x.ob?x.ob+' 人':'なし')+'</td></tr>').join('')+'</table>':'<p class="kaku">まだ、つながりの深い学校はありません。</p>')+'</div>';}
function mimi2(){mmInit();return '<div class="pn"><h2>見守りの名簿<span class="sub">子ごとに担当を決めて任せる。親方は大事な場面だけ('+G.mimi.length+'/6 人)</span></h2>'+
 '<p class="mute" style="font-size:12px;margin:0 0 8px">担当(マネージャー・部屋付き親方・おかみさん・弟子)が毎場所ひとりでに縁を深めます。1 人が受け持てるのは 2 人まで。卒業の年の初場所のあと、縁が深ければ話し合いです。</p>'+
 (G.mimi.length?'<div class="mm">'+G.mimi.map(m=>card(m,0)).join('')+'</div>':'<p class="kaku">まだ誰もいません。手がかりを確かめると「気になる子」に入ります。</p>')+'</div>'+
 kakeHTML()+(G.mimiOf.length?'<div class="pn"><h2>気になる子<span class="sub">手がかりを確かめて見つけた子(しばらくすると消える)</span></h2><div class="mm">'+G.mimiOf.map(m=>card(m,1)).join('')+'</div></div>':'')+schHTML();}
const sh=scoutHTML;
scoutHTML=function(){if(UI.scT!=='mm')return sh.apply(this,arguments);mmInit();return '<div class="srt"><button onclick="UI.scT=\'\';render()">今年の候補</button><button class="on" onclick="UI.scT=\'mm\';render()">見守りの名簿 <small>'+G.mimi.length+'</small></button></div>'+mimi2();};
/* 担当を選ぶ */
window.mmTanUI=function(mid){const m=G.mimi.find(x=>x.id===mid);if(!m)return;const L=mmTanList(m);
 openM('<h2>担当を決める:'+esc(m.p.n)+'</h2><p class="kaku" style="font-size:13px">誰に任せるかで、縁の深まり方が変わります。1 人が受け持てるのは 2 人まで。</p><div class="mmpk">'+L.map(x=>{const on=m.tan&&m.tan.t===x.t&&m.tan.id===x.id;return '<button class="'+(on?'on':'')+'" '+(x.full?'disabled':'')+' onclick="mmTanSet(\''+mid+'\',\''+x.t+'\','+x.id+')"><span class="av">'+AV[x.t]+'</span><span><b>'+esc(x.n)+'</b><small>'+esc(x.d)+'</small><small class="gd">'+esc(x.g)+'</small>'+(x.b?'<small class="bd">'+esc(x.b)+'</small>':'')+(x.full?'<small class="bd">もう 2 人受け持っている</small>':'')+'</span></button>';}).join('')+'</div><div class="btns">'+(m.tan?'<button class="btn" onclick="mmTanSet(\''+mid+'\',\'\',0)">担当を外す</button>':'')+'<button class="btn" onclick="closeM()">閉じる</button></div>');};
window.mmTanSet=function(mid,t,id){const r=mmSetTan(mid,t,id);save();closeM();render();if(!/しました/.test(r))alertM('担当',r);};
window.mmTaikenUI=function(mid){const o=mmTaiken(mid);if(!o)return;if(o.err){alertM('体験入門',o.err);return;}save();render();
 openM('<h2>体験入門:'+esc(o.n)+'('+esc(o.gr)+')・夏休みの 3 日間</h2><p class="kaku" style="font-size:13px">部屋に泊まって、朝稽古とちゃんこを体験しました。部屋の雰囲気と弟子たちの振る舞いが、そのまま伝わります。</p><div class="mmtk">'+o.days.map((d,i)=>'<div class="day"><b>'+(i+1)+' 日目</b><span class="ev'+(d.g?'':' ng')+'">'+esc(d.t)+'</span></div>').join('')+'</div>'+
  '<div class="mmtags"><span>部屋の雰囲気 '+o.at+'</span><span>不満の大きい弟子 '+o.bad+' 人</span><span>同郷・同じ学校の先輩 '+o.kin+' 人</span><span>費用 5 万円</span></div><p class="mute" style="font-size:12px">縁 '+(o.v>=0?'+':'')+o.v+'</p><div class="btns"><button class="btn main" onclick="closeM()">OK</button></div>');};
window.mmKakeUI=function(id){const o=mmKakeGo(id);if(!o)return;save();render();alertM(o.ok?'手がかりの子に会えた':'空振り',o.t);};
/* 話し合い:誰を連れて行くか → 言葉(2 つまで) */
let PK=[];
function feelBox(m){const f=mmFeel(m,PK);const face=v=>v>=65?'🙂':v>=45?'😐':'😟';
 return '<div class="mmh">'+[['本人',f.self,[m.wants.self]],['父',f.dad,[m.wants.dad].concat(m.mom?['母親も反対']:[])],['監督',f.coach,[m.wants.coach]]].map(x=>'<div class="hp"><div class="f">'+face(x[1])+'</div><b>'+x[0]+'</b><div class="g"><i style="width:'+x[1]+'%"></i></div>'+x[2].map(w=>'<span class="w">'+esc(w)+'</span>').join('')+'</div>').join('')+'</div>';}
function talk2(e){const m=(G.mimi||[]).find(x=>x.id===e.mid);if(!m)return '<p>相手がいません。</p><button class="btn main" onclick="closeM()">OK</button>';
 const head='<h2>話し合い:'+esc(m.p.n)+'('+mmGrName(m.gr,m)+'・'+esc(m.p.r.home||'')+')</h2>';
 if(m.comp==null){return head+'<p class="kaku" style="font-size:13px">誰を連れて行くかを決めてから、話し合いの席につきます。</p><div class="mmpk">'+Object.keys(MM_COMP).map(k=>{const c=MM_COMP[k];const ok=mmCompOK(k);return '<button '+(ok?'':'disabled')+' onclick="mmCompUI(\''+e.id+'\',\''+k+'\')"><span class="av">'+(k?AV[k]:'👴')+'</span><span><b>'+(k?'親方+'+c.n:c.n)+'</b><small class="gd">'+esc(c.h)+'</small>'+(ok?'':'<small class="bd">いません</small>')+'</span></button>';}).join('')+'</div>'+feelBox(m)+'<div class="btns"><button class="btn" onclick="closeM()">あとで</button></div>';}
 const cn=m.comp==='ok'?'おかみさん':m.comp==='co'?(m.compN||'部屋付き親方'):m.comp==='dz'?(m.compN||'先輩'):'';
 let q='<div class="mmt"><div class="q"><b>父</b>'+esc(MM_LINE[m.wants.dad]||'')+'</div>'+(m.mom?'<div class="q"><b>母</b>「相撲の世界は、やっぱり心配で…」</div>':'')+'<div class="q"><b>本人</b>'+esc(MM_LINE[m.wants.self]||'')+'</div><div class="q"><b>監督</b>'+esc(MM_LINE[m.wants.coach]||'')+'</div>';
 if(m.comp==='ok')q+='<div class="q me"><b>おかみさん</b>「うちの子たちは、私がご飯も体調も毎日見ています。いつでも様子を見に来てください」</div>'+(m.mom?'<div class="q"><b>母</b>「……それなら、少し安心です」</div>':'');
 if(m.comp==='co')q+='<div class="q me"><b>'+esc(cn)+'</b>「この子の相撲なら、まず'+({押:'押しを徹底的に',右:'右四つの形を',左:'左四つの形を',技:'技の切れを'})[m.p.r.sty]+'磨きます」</div><div class="q"><b>監督</b>「なるほど、具体的ですね」</div>';
 if(m.comp==='dz')q+=m.slip?'<div class="q me"><b>'+esc(cn)+'</b>'+esc(m.slipW)+'</div><div class="q"><b>本人</b>「……そうなんですか」(顔がくもった)</div>':'<div class="q me"><b>'+esc(cn)+'</b>「部屋のみんな、いい人ばかりだよ。一緒に強くなろう」</div><div class="q"><b>本人</b>「はい!」</div>';
 if(m.rv.length)q+='<div class="q"><b>監督</b>「'+m.rv.map(x=>esc(G.heya[x.h].n)).join('・')+'部屋さんからも、お話をいただいていましてね」</div>';
 q+='<div class="q me"><b>'+esc(me().n)+'親方</b>'+(PK.length?PK.map(k=>esc(MM_PROM.find(x=>x.k===k).t)).join(' '):'「……」(何と答えるか)')+'</div></div>';
 const btn=MM_PROM.filter(x=>x.k!=='none').map(x=>{const on=PK.indexOf(x.k)>=0;if(x.k==='wait'&&m.skip)return '';return '<button class="'+(on?'on':'')+'" onclick="mmPk2(\''+e.id+'\',\''+x.k+'\')">'+esc(x.t)+'<small>'+esc(x.ar?x.ar+'・':'')+esc(x.h)+(x.k==='sek3'?' <span class="k">守れないと不満</span>':'')+'</small></button>';}).join('');
 return head+q+feelBox(m)+'<h3 style="margin:6px 0">親方の言葉(2 つまで)<span class="sub">約束は覚えられています</span></h3><div class="mmp">'+btn+'</div><div class="btns" style="margin-top:8px"><button class="btn main" onclick="mmTalkGo2(\''+e.id+'\')">'+(PK.length?'これで話をまとめる':'約束はせずに話をまとめる')+'</button><button class="btn" onclick="closeM()">あとで</button></div>';}
window.mmCompUI=function(id,k){const e=G.ev.find(x=>x.id===id);if(!e)return;mmComp(e.mid,k);save();openM(talk2(e));};
window.mmPk2=function(id,k){const i=PK.indexOf(k);if(i>=0)PK.splice(i,1);else{if(PK.length>=2)PK.shift();PK.push(k);}const e=G.ev.find(x=>x.id===id);if(e)openM(talk2(e));};
window.mmTalkOpen=function(id){PK=[];const e=G.ev.find(x=>x.id===id);if(!e)return;const m=(G.mimi||[]).find(x=>x.id===e.mid);if(m&&e.opened!==1){m.comp=null;e.opened=1;}openM(talk2(e));};
window.mmTalkGo2=function(id){const ks=PK.length?PK.slice():['none'];PK=[];G.mmQ=[];resolveEv(id,ks);save();closeM();render();mmShowNext();};
})();
