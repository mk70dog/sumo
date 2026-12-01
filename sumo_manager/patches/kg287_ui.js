<script>/* v284 本場所の画面:けがの知らせ(見本 kg1)と明日の一番(見本 ad1)。
   ダルマさん「場所中 所属力士 所属注目力士 が怪我をしたことがわかりにくい 原因などもわかるように」
   「場所中の力士へのアドバイスなど色々わかりやすくできるようにする」→ 案 →「実施」→ 見本 →「kg1 ad1」。
   ・けが:取組でけがをした(悪化した)部屋の力士を、その一番を見終わったところで知らせの札に出す。原因はけがの計算に実際に入っているものだけ
     (負けた側・激しい相撲・疲れ・古傷・30 歳こえ・175kg こえ)。関取・幕下・注目選手・中くらい以上は 1 人ずつ、ほかは人数だけ。休場させるボタン。
     けがの記録(r.ij)に原因と取組を残す。
   ・明日の一番:作戦の選ぶ箱を、勝ち目つきの 6 つのボタンに。勝ち目は本体の fight() を 200 回試して数える(その日ごとに覚えておく)。
     親方のおすすめ(おまかせより 3 ポイント以上よいとき。変化はおすすめしない)、効いていることの印、過ごし方。 */
(function(){
/* ---------- けが ---------- */
const fg0=fight;fight=function(A,B,ctx){const f=fg0.apply(this,arguments);try{if(G&&!G._adSim&&f&&f.w&&f.l)G._lastF={w:f.w.id,l:f.l.id,k:f.k,hard:!!f.hard};}catch(e){}return f;};
function kgCauses(r,src){const L=[];const F=G._lastF;const bout=/取組/.test(src);
 if(bout&&F&&(F.w===r.id||F.l===r.id)){if(F.l===r.id)L.push('負けた一番('+F.k+')で痛めた');if(F.hard)L.push('激しい相撲だった');}
 else if(src==='稽古'&&r.it>=2)L.push('強めの稽古が続いた');
 if(r.fat>=50)L.push('疲れがたまっていた(疲れ '+Math.round(r.fat)+')');
 if(r.inj&&r.old&&r.old[r.inj.p])L.push('古傷の'+r.inj.p+'をまた痛めた');else if(injProne(r)>1.1)L.push('古傷が多く、けがをしやすい体');
 if(r.age>30)L.push(Math.floor(r.age)+' 歳で、体に無理がきかない');if(r.w>175)L.push('体が重く('+Math.round(r.w)+'kg)、足腰に負担がかかる');
 if(!L.length)L.push('取組の中のはずみ(だれにでも起きる)');return L.slice(0,3);}
const ij0=injure0;injure0=function(r,src){const res=ij0.apply(this,arguments);try{if(r&&r.inj){r._injC=kgCauses(r,src);const e=r.ij&&r.ij[0];if(e&&e.b===G.bnum&&!e.c){e.c=r._injC;e.src=src;}}}catch(e){}return res;};
const IPW={任:'おまかせ',休:'けがは休場',強:'重傷以外は出場'};
const adv0=advanceDay;advanceDay=function(){const B0=G&&G.B;const pre={};if(B0)own().forEach(r=>{pre[r.id]=r.inj?r.inj.s:0;});const day=B0?B0.day+1:0;
 const res=adv0.apply(this,arguments);
 try{if(B0&&day){const q=UI.kgQ=UI.kgQ||[];own().forEach(r=>{const s0=pre[r.id];if(s0==null||!r.inj)return;if(r.inj.s<=s0&&s0>0)return;if(s0===0&&r.inj.s===0)return;
   const B=G.B,rec=(B?B.rec[r.id]:null)||(G.lastB&&G.lastB.rec[r.id]);const x=rec&&rec.res[day-1];
   q.push({rid:r.id,b:G.bnum,day:day,p:r.inj.p,s:r.inj.s,wk:Math.ceil(r.inj.wk),agg:s0>0,c:s0>0?['けがを押して出ていて、取組の中で悪化した']:(r._injC||[]),o:x&&x.o!=null?x.o:null,r:x?x.r:'',k:x?x.k:''});});
  if(UI.kgQ.length)setTimeout(kgCheck,50);}}catch(e){try{sysLog('けがの知らせ',e);}catch(z){}}
 return res;};
function kgMain(n){const r=G.R[n.rid];return r&&(r.d<=2||(typeof isOshi==='function'&&isOshi(r))||n.s>=2);}
function kgReady(){if(!UI.kgQ||!UI.kgQ.length||UI.title||!G)return false;const m=document.getElementById('mdl');if(m&&m.classList.contains('on'))return false;
 const fs=document.getElementById('fsov');if(fs&&getComputedStyle(fs).display!=='none')return false;
 /* 結果を伏せている(取組を見ていない)ときは、その一番を見るまで待つ */
 return UI.kgQ.every(n=>{const k=(UI.bouts||[]).find(b=>b&&(b.w===n.rid||b.l===n.rid));if(!k||typeof fzK!=='function')return true;const el=document.querySelector('[data-k="'+fzK(k)+'"]');return !(el&&el.classList.contains('fuse'));});}
window.kgCheck=function(){try{if(!kgReady())return;const Q=UI.kgQ.filter(n=>n.b===G.bnum||!G.B);UI.kgQ=[];if(!Q.length)return;const M=Q.filter(kgMain),S=Q.filter(n=>!kgMain(n));if(!M.length&&!S.length)return;
 const one=n=>{const r=G.R[n.rid];const o=n.o!=null?G.R[n.o]:null;const B=G.B;const c=B&&B.rec[r.id];const ky=c?c.ky:true;
  return '<div class="kgm"><div class="kgn"><b>'+esc(r.n)+'</b>('+esc(r.rkS||r.rk)+')'+(typeof isOshi==='function'&&isOshi(r)?' <span class="ost">★</span>':'')+'</div><table class="kgt">'+
   '<tr><th>取組</th><td>'+n.day+'日目 '+(o?'対 '+esc(o.n)+(n.k?'('+esc(n.k)+'で'+(n.r==='○'?'勝ち':'負け')+')':''):'')+'</td></tr>'+
   '<tr><th>けが</th><td><b class="shu">'+esc(n.p)+'・'+SEV[n.s]+'</b>'+(n.agg?'(悪化)':'')+' 全治およそ '+n.wk+' 週</td></tr>'+
   '<tr><th>おもな原因</th><td>'+n.c.map(x=>'・'+esc(x)).join('<br>')+'</td></tr>'+
   '<tr><th>明日から</th><td>'+(!B?'場所は終わりました。治療に専念します':ky?'<b>休場</b>します(けがの方針:'+(IPW[r.injPol||'任']||'おまかせ')+')':'出場を続けます(けがの方針:'+(IPW[r.injPol||'任']||'おまかせ')+')')+'</td></tr></table>'+
   (B&&!ky&&B.day<15?'<div class="btns"><button class="btn main" onclick="kgKyu('+r.id+',this)">休場させる</button><span class="mute" style="font-size:12px">押さなければ出場を続けます</span></div>':'')+'</div>';};
 openM('<h2 class="kgh">けがの知らせ<small>'+(M[0]||S[0]).day+'日目</small></h2>'+M.slice(0,4).map(one).join('')+(M.length>4?'<p class="mute">ほかに '+(M.length-4)+' 人(部屋の星取表に印があります)</p>':'')+
  (S.length?'<p class="kaku" style="font-size:13px">ほかに、'+S.map(n=>esc(G.R[n.rid].n)+'('+esc(n.p)+'・'+SEV[n.s]+')').join('、')+'がけがをしました。</p>':'')+
  '<p class="mute" style="font-size:11px">原因は、ゲームのけがの計算に入っているもの(負けた側・激しい相撲・疲れ・古傷・年齢・体重)から出しています。</p><div class="btns"><button class="btn" onclick="closeM()">わかった</button></div>');}catch(e){try{sysLog('けがの知らせ',e);}catch(z){}}};
window.kgKyu=function(id,el){const r=G.R[id];if(!r||!G.B)return;goKyujo(r,G.B.day);addNews(r.n+'('+r.rk+')が'+(G.B.day+1)+'日目から休場しました(けがのため)。');save();if(el){el.parentNode.innerHTML='<b class="shu">休場にしました</b>';}};
const r0=render0;render0=function(){r0.apply(this,arguments);if(UI.kgQ&&UI.kgQ.length)setTimeout(kgCheck,80);};
['fzShow','fzAll'].forEach(n=>{const f=window[n];if(typeof f==='function')window[n]=function(){const x=f.apply(this,arguments);setTimeout(kgCheck,80);return x;};});
{const cm=closeM;closeM=function(){const x=cm.apply(this,arguments);if(UI.kgQ&&UI.kgQ.length)setTimeout(kgCheck,120);return x;};window.closeM=closeM;}
/* ---------- 明日の一番 ---------- */
const TN={任:'おまかせ',真:'真っ向から',張:'張り差しで組みに行く',O:'押しに徹する',Y:'四つに組む',変:'変化'};
const TD={任:'本人のいつもの相撲',真:'正面から当たる',張:'当たりは少し弱いが、組みやすい',O:'突き押しの形に持ち込む',Y:'まわしを取って組む形に持ち込む',変:'相手の踏み込みが鋭いほど決まる。外れると大きく不利。評判が少し下がる'};
const TT={任:['任','任'],真:['真','任'],張:['張','Y'],O:['任','O'],Y:['任','Y'],変:['変','任']};
const wd=x=>x>=70?['有利','g']:x>=57?['やや有利','g']:x>=44?['五分','m']:x>=31?['やや不利','b']:['不利','b'];
function adSim(a,o){const B=G.B;const k=G.bnum+'-'+(B.day+1)+'-'+a.id+'-'+o.id;UI.adC=UI.adC||{};if(UI.adC[k])return UI.adC[k];const R={};G._adSim=1;
 try{for(const t in TT){let w=0;const N=200;for(let i=0;i<N;i++){const f=fight(a,o,{day:B.day+1,big:false,tA:{ta:TT[t][0],kumi:TT[t][1]},tB:null,nar:false});if(f.w===a)w++;}R[t]=Math.round(w/N*100);}}finally{delete G._adSim;}
 let best='任';['真','張','O','Y'].forEach(t=>{if(R[t]>=R[best]+3&&R[t]>R[best])best=t;});R.best=best;UI.adC[k]=R;return R;}
function adCur(a){const t=(G.B.tac[a.id])||a.tac||{};const ta=t.ta||'任',ku=t.kumi||'任';for(const k in TT)if(TT[k][0]===ta&&TT[k][1]===ku)return k;return null;}
function adChips(a,o){const L=[];const add=(p,t,d)=>L.push('<span class="'+(p?'p':'n')+'" title="'+esc(d)+'">'+(p?'+':'−')+esc(t)+'</span>');
 try{if(advOn(a,o))add(1,'兄弟子の助言','同じ相手に勝っている兄弟子から、攻め方を聞いた');}catch(e){}
 try{if(kenB(a)>=.12)add(1,'研究','相手の相撲を研究している');}catch(e){}
 try{if(nigate(a,o))add(0,'苦手意識','この相手に負けが込んでいる');}catch(e){}
 try{const v=aikuchi(a,o);if(v>0)add(1,'相性がよい','なぜか取りやすい相手');else if(v<0)add(0,'相性が悪い','なぜか取りにくい相手');}catch(e){}
 const dw=(a.w||150)-(o.w||150);if(dw>=15)add(1,'体重で勝る','相手より '+Math.round(dw)+'kg 重い');else if(dw<=-15)add(0,'体重で劣る','相手より '+Math.round(-dw)+'kg 軽い');
 if(a.cond>=65)add(1,'好調','調子 '+condWord(a));else if(a.cond<40)add(0,'不調','調子 '+condWord(a));
 if(a.fat>=55)add(0,'疲れ',fatWord(a));if(a.inj)add(0,'けが',a.inj.p+'・'+SEV[a.inj.s]);
 return L.join('');}
function adBlock(id){const B=G.B;const a=G.R[id];if(!B||!a)return '';const p=(B.cur||[]).find(x=>x[0]===id||x[1]===id);if(!p)return '';const o=G.R[p[0]===id?p[1]:p[0]];
 const R=adSim(a,o);const cur=adCur(a)||'任';const bs=R.best;const st=styleName(o);
 const meter=x=>{const w=wd(x);return '<span class="adm '+w[1]+'"><b>'+w[0]+'</b><small>勝ち目 およそ '+x+'%</small></span>';};
 const bc=typeof bcDef==='function'?bcDef(a):null;
 return '<div class="adc"><div class="adt"><span class="mute" style="font-size:13px">いまの作戦:<b>'+TN[cur]+'</b></span>'+meter(R[cur])+'</div>'+
  '<div class="ado">'+(bs==='任'?'親方「相手は'+esc(st)+'。いつもの相撲でいい」':'親方「相手は'+esc(st)+'。'+TN[bs]+'でいけ」<span class="mute">(おまかせ '+R['任']+'% → '+R[bs]+'%)</span>')+
   (cur!==bs?'<button class="btn sm main" onclick="adSet('+id+',\''+bs+'\')">おすすめにする</button>':'<span class="mute" style="margin-left:auto;font-size:12px">おすすめの作戦です</span>')+'</div>'+
  '<div class="adk">'+adChips(a,o)+'</div><div class="adg">'+Object.keys(TT).map(k=>'<button class="adb'+(k===cur?' on':'')+'" onclick="adSet('+id+',\''+k+'\')"><b>'+TN[k]+(k===bs&&bs!=='任'?' <em>おすすめ</em>':'')+'</b><small>'+TD[k]+'</small><span class="'+wd(R[k])[1]+'">'+wd(R[k])[0]+' '+R[k]+'%</span></button>').join('')+'</div>'+
  (bc?'<div class="adp"><b>過ごし方</b> 朝稽古 '+Object.keys(BCA).map(x=>'<button class="pc'+(bc.a===x?' on':'')+'" onclick="bcSetR('+id+',\'a\',\''+x+'\')">'+BCA[x]+'</button>').join('')+' 午後 '+Object.keys(BCP).map(x=>'<button class="pc'+(bc.p===x?' on':'')+'" onclick="bcSetR('+id+',\'p\',\''+x+'\')">'+BCP[x]+'</button>').join('')+(a.fat>=55?'<span class="shu" style="font-size:12px">疲れています。休ませたほうがよさそうです</span>':'')+'</div>':'')+
  '<p class="mute" style="font-size:11px;margin:6px 0 0">勝ち目は、ゲームの中の取組の計算を 200 回ためして数えたもの(毎回少し変わります)。</p></div>';}
window.adSet=function(id,k){const B=G.B,a=G.R[id];if(!B||!a||!TT[k])return;B.tac[id]=Object.assign({},B.tac[id]||a.tac||{},{ta:TT[k][0],kumi:TT[k][1]});save();render();};
window.adRecAll=function(){const B=G.B;if(!B)return;(B.cur||[]).forEach(p=>{[p[0],p[1]].forEach(id=>{const a=G.R[id];if(!a||a.h!==ME())return;const o=G.R[p[0]===id?p[1]:p[0]];const R=adSim(a,o);B.tac[id]=Object.assign({},B.tac[id]||a.tac||{},{ta:TT[R.best][0],kumi:TT[R.best][1]});});});save();render();};
const bh0=bashoHTML;bashoHTML=function(){let h=bh0.apply(this,arguments);try{if(G.phase!=='basho'||!G.B)return h;
 h=h.replace(/<div class="btns" style="margin-top:4px"><select onchange="setBT\((\d+),'ta',this\.value\)">/g,(m,id)=>adBlock(+id)+'<div class="btns" style="display:none"><select onchange="setBT('+id+',\'ta\',this.value)">');
 h=h.replace('<span class="sub">部屋の力士・作戦を決められます</span></h2>','<span class="sub">部屋の力士・作戦を決められます</span></h2><div class="btns" style="margin:2px 0 6px"><button class="btn sm main" onclick="adRecAll()">全員おすすめの作戦にする</button></div>');}catch(e){try{sysLog('明日の一番',e);}catch(z){}}return h;};
document.head.insertAdjacentHTML('beforeend','<style id="kg287">.kgh{color:#c0503a}.kgh small{font-size:12px;margin-left:8px;opacity:.7;font-weight:normal}.kgm{border:2px solid #c0503a;border-radius:10px;padding:8px 12px;margin:8px 0}.kgn{font-size:18px;margin-bottom:4px}.kgt{width:100%;font-size:14px;border-collapse:collapse}.kgt th{text-align:left;width:6em;vertical-align:top;opacity:.75;font-weight:normal;padding:3px}.kgt td{padding:3px}'+
 '.adc{border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin-top:6px}.adt{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.adm{display:inline-flex;flex-direction:column;align-items:center;border-radius:8px;padding:3px 12px;margin-left:auto}.adm b{font-size:17px}.adm small{font-size:11px}.adm.g{background:rgba(111,174,124,.25);color:#3f8a52}.adm.m{background:rgba(201,162,74,.25);color:#9a7a20}.adm.b{background:rgba(192,80,58,.2);color:#b0402a}'+
 'body[class*=sk-urushi] .adm.g{color:#8fd19c}body[class*=sk-urushi] .adm.m{color:#e0c16a}body[class*=sk-urushi] .adm.b{color:#ff8a70}'+
 '.ado{margin:6px 0;padding:6px 10px;border-left:4px solid #c9a24a;background:rgba(201,162,74,.1);display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:14px}.ado .btn{margin-left:auto}.adk{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}.adk span{font-size:12px;border-radius:10px;padding:1px 8px;color:#fff}.adk .p{background:#3f7a4b}.adk .n{background:#9a3524}'+
 '.adg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.adb{text-align:left;border:1px solid var(--line);border-radius:8px;padding:6px 8px;background:transparent;color:inherit;cursor:pointer}.adb b{display:block;font-size:14px}.adb em{font-style:normal;font-size:10px;background:#c9a24a;color:#1a140c;border-radius:6px;padding:0 4px}.adb small{display:block;font-size:11px;opacity:.75}.adb span{font-size:12px;font-weight:bold}.adb span.g{color:#3f8a52}.adb span.m{color:#9a7a20}.adb span.b{color:#b0402a}'+
 'body[class*=sk-urushi] .adb span.g{color:#8fd19c}body[class*=sk-urushi] .adb span.m{color:#e0c16a}body[class*=sk-urushi] .adb span.b{color:#ff8a70}.adb.on{border:2px solid #c9a24a;background:rgba(201,162,74,.12)}'+
 '.adp{margin-top:6px;font-size:13px;display:flex;gap:6px;align-items:center;flex-wrap:wrap}.adp .pc{border:1px solid var(--line);border-radius:14px;padding:3px 10px;background:transparent;color:inherit;font-size:13px}.adp .pc.on{background:#c9a24a;color:#1a140c;border-color:#c9a24a}@media(max-width:820px){.adg{grid-template-columns:1fr 1fr}}</style>');
})();
</script>
