<script>/* v511 本場所の見せ方(見本 bs1〜bs3。ダルマさん 12-18「本場所のわかりやすい 盛り上がる見せ方を検討する 重要」→「全部入れて後で確認する」)。おまかせ二人相撲のとき。
 A「スカウト組の土俵」:本場所タブのいちばん上。ふたりのスカウトした弟子(各 6 人まで)。スカウト組の白星の対抗戦、星(幕下以下 7・関取 15)、
   今日の結果、明日の一番(相手・勝ち目=取組を 40 回ためした数・推定)、大一番の札(omMB の見せ場+「全勝なら十両」「スカウト組の直接対決」)。
   ▶ 土俵で見る・作戦、▶▶ 次の場所まで(abGo:見せ場の一番で止まる)。結果を伏せる設定では、まだ見ていない結果は「?」。
 B 大一番の予告(明日の取組に札があるとき、赤い帯)と結果の大きな札(勝ち越し・全勝・全勝で十両が確実)。
 C 千秋楽のあと「来場所の番付予想」(推定。幕下 15 枚目以内の 7 戦全勝は十両昇進の内規 Sportiva 2015、幕下上位 15 枚目以内は十両の可能性)。 */
(function(){
const E=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const on=()=>typeof omkOn==='function'&&omkOn()&&G&&G.mp&&G.mp.gh>0;
const WIN={'○':1,'□':1},LOSE={'●':1,'■':1};
function num(r){const m=String(r.rkS||'').match(/(\d+)/);return m?+m[1]:(/筆頭/.test(r.rkS||'')?1:99);}
function scouts(h){const sb=sbOf();return Object.values(G.R).filter(r=>r&&r.h===h&&!r.ret&&sbIk(sb,r.id)).sort((a,b)=>(a.pos||9999)-(b.pos||9999));}
function hid(id,y){if(typeof fzC!=='function'||!y||y.o==null)return false;const w=WIN[y.r];return !!fzC({w:w?id:y.o,l:w?y.o:id});}
function oppOf(id){const B=G.B;const p=(B&&B.cur||[]).find(x=>x[0]===id||x[1]===id);return p?G.R[p[0]===id?p[1]:p[0]]:null;}
function chance(a,o){const B=G.B;UI.skW=UI.skW||{};const k=G.bnum+'-'+B.day+'-'+a.id+'-'+o.id;if(UI.skW[k]!=null)return UI.skW[k];let w=0;const N=40;G._adSim=1;
 try{const t=(B.tac||{})[a.id]||a.tac||null;for(let i=0;i<N;i++){const f=fight(a,o,{day:B.day+1,big:false,tA:t,tB:null,nar:false});if(f.w===a)w++;}}catch(e){}finally{delete G._adSim;}return UI.skW[k]=Math.round(w/N*100);}
function wd(x){return x>=70?['有利','g']:x>=57?['やや有利','g']:x>=44?['五分','m']:x>=31?['やや不利','b']:['不利','b'];}
function tagOf(a,o,c){if(!o||!c)return '';const sb=sbOf();if(o&&isPH(o.h)&&o.h!==a.h&&sbIk(sb,o.id))return 'スカウト組の直接対決';
 {const R=G.B&&G.B.rec[a.id];if(R&&(R.res||[]).some(y=>y&&hid(a.id,y)))return '';}/* まだ見ていない結果があるときは、成績がわかる札は出さない */
 if(a.d===2&&num(a)<=15&&c.l===0&&c.w===6&&c.nb===7)return '全勝なら十両';
 try{return typeof omMB==='function'?omMB(a,o,{w:c.w,l:c.l,ab:c.ab,nb:c.nb},G.B.day+1):'';}catch(e){return '';}}
function row(r,me){const B=G.B,c=B&&B.rec[r.id];if(!c)return '';const res=(c.res||[]).filter(Boolean);const nb=c.nb||(r.d<=1?15:7);
 let w=0,l=0;const st=[];for(let i=0;i<nb;i++){const y=res[i];if(!y){st.push('');continue;}if(hid(r.id,y)){st.push('q');continue;}if(WIN[y.r]){w++;st.push('w');}else if(LOSE[y.r]){l++;st.push('l');}else st.push('y');}
 const day=B.day||0;const y=c.res&&c.res[day-1];let today='';
 if(day>=1&&y&&y.o!=null){const o=G.R[y.o];today=hid(r.id,y)?'今日:対 '+E(o?o.n:'')+'・結果は土俵で':'今日:'+(WIN[y.r]?'○':'●')+' '+E(y.k||'')+' 対 '+E(o?o.n:'');}
 const o=day<15&&!c.ky?oppOf(r.id):null;let tm='',tag='',meter='';
 if(o){tag=tagOf(r,o,{w:c.w,l:c.l,ab:c.ab,nb:nb});tm='明日:対 <b>'+E(o.n)+'</b>('+E(o.rkS||'')+')';if(me){const x=chance(r,o);const m=wd(x);meter='<span class="mt '+m[1]+'">'+m[0]+' '+x+'%</span>';}}
 else if(day<15)tm=c.ky?'休場':'明日は取組なし';
 const ix=(UI.dhO||[]).findIndex(b=>b&&(b.w===r.id||b.l===r.id));
 return '<div class="r'+(tag?' big':'')+'">'+(tag?'<span class="tag">'+E(tag)+'</span>':'')+'<div class="top"><span class="nm">'+E(r.n)+'</span><span class="rk">'+E(r.rkS||'')+'・'+(st.includes('q')?'見ていない一番あり':w+'勝'+l+'敗')+'</span></div>'+
  '<div class="stars">'+st.map(k=>'<i class="'+k+'"></i>').join('')+'</div><div class="line">'+(today?today+'<br>':'')+tm+meter+'</div>'+
  '<div class="bt">'+(ix>=0&&day>=1?'<button onclick="dhOpen(\'o\','+ix+')">▶ 土俵で見る</button>':'')+(me&&o&&typeof osTac==='function'?'<button onclick="osTac('+r.id+')">作戦</button>':'')+'</div></div>';}
function score(h){const B=G.B;let n=0,q=0;scouts(h).forEach(r=>{const c=B.rec[r.id];if(!c)return;(c.res||[]).forEach(y=>{if(!y||y.o==null)return;if(hid(r.id,y))q++;else if(WIN[y.r])n++;});});return n+(q?'<em> +? '+q+'</em>':'');}
window.skBand=function(){if(!on()||G.phase!=='basho'||!G.B)return '';const gh=G.mp.gh,me=ME();const P=[0,gh];
 const col=h=>{const L=scouts(h).filter(r=>G.B.rec[r.id]).slice(0,6);return '<div class="col'+(h===me?' me':'')+'"><h4>'+E(sbNm(h))+'部屋'+(h===me?'(あなた)':'')+'</h4>'+(L.length?L.map(r=>row(r,h===me)).join(''):'<div class="mute">まだ本場所に出ているスカウトした弟子はいません。新弟子は入門の次の場所から(前相撲)。</div>')+'</div>';};
 let yk='';G.B&&(G.B.day||0)<15&&scouts(me).forEach(r=>{if(yk)return;const c=G.B.rec[r.id];const o=c&&!c.ky?oppOf(r.id):null;if(!o)return;const t=tagOf(r,o,{w:c.w,l:c.l,ab:c.ab,nb:c.nb||7});if(t)yk='<div class="yokoku"><b>明日は大一番</b>「'+E(t)+'」 <span class="nm">'+E(r.n)+'</span>('+E(r.rkS||'')+(((c.res||[]).some(y=>y&&hid(r.id,y)))?'':'・'+c.w+'勝'+c.l+'敗')+')対 <span class="nm">'+E(o.n)+'</span>('+E(o.rkS||'')+')</div>';});
 return yk+'<div class="sk2"><div class="hd"><b>スカウト組の土俵</b><span class="mute">ふたりがスカウトした弟子だけ</span><span class="day">'+E(bname(G.bnum))+' '+((G.B.day||0)?G.B.day+'日目まで':'初日の前')+'</span></div>'+
  '<div class="score">'+P.map((h,i)=>(i?'<div class="vs">スカウト組<br>対抗戦</div>':'')+'<div class="s'+(h===me?' me':'')+'"><b>'+score(h)+'</b><small>'+E(sbNm(h))+'部屋'+(h===me?'(あなた)':'')+'の白星</small></div>').join('')+'</div>'+
  '<div class="grid">'+P.map(col).join('')+'</div><div class="nav"><button class="btn main" onclick="abGo()">▶▶ 進める(見せ場の一番で止まる)</button><span class="mute">結果を伏せる設定のときは、まだ見ていない結果は ? です。</span></div></div>';};
/* B:結果の大きな札(自分のスカウトした弟子) */
function bigCheck(){if(!on()||!G.B)return;const B=G.B,day=B.day||0;if(!day)return;const H=G.heya[ME()];H.skBn=H.skBn||{};let best=null;
 scouts(ME()).forEach(r=>{const c=B.rec[r.id];const y=c&&c.res&&c.res[day-1];if(!y||!WIN[y.r]||hid(r.id,y))return;const nb=c.nb||7,half=Math.floor(nb/2);let t=null,p=0;
  if(c.w===nb){t=r.d===2&&num(r)<=15?['全勝で十両昇進が確実','幕下 '+num(r)+' 枚目で '+nb+' 戦全勝。'+'来場所の番付発表で決まります']:[nb+' 戦全勝!','負けなしで場所を終えました'];p=3;}
  else if(c.w===half+1){t=['勝ち越し!',c.w+'勝'+c.l+'敗。来場所は番付が上がります'];p=1;if(r.d===2&&num(r)<=5){t=['勝ち越し!十両が見えた',c.w+'勝'+c.l+'敗・幕下 '+num(r)+' 枚目'];p=2;}}
  if(!t)return;const k=G.bnum+'-'+r.id+'-'+c.w;if(H.skBn[k])return;if(!best||p>best.p)best={p:p,k:k,r:r,t:t,day:day};});
 if(!best)return;H.skBn[best.k]=1;const d=document.createElement('div');d.className='bigban';d.onclick=()=>d.remove();
 d.innerHTML='<div class="k">'+E(bname(G.bnum))+' '+best.day+'日目</div><b>'+E(best.r.n)+' '+E(best.t[0])+'</b><div class="s">'+E(best.t[1])+'</div><div class="x">押すと閉じます</div>';document.body.appendChild(d);setTimeout(()=>{try{d.remove();}catch(e){}},6000);}
/* C:番付予想 */
function guess(r,x){const n=num(r),w=x.w,l=x.l,nb=w+l+(x.ab||0)||7,kk=w>nb/2;
 if(r.d===2){if(n<=15&&w===7)return ['up','十両(新十両)濃厚','幕下 15 枚目以内の 7 戦全勝'];if(n<=3&&kk)return ['up','十両の当落線(上がりやすい)','幕下上位で勝ち越し'];if(n<=10&&w>=6)return ['hot','十両の当落線','十両から落ちる人の数しだい'];return kk?['','番付が上がる',w+'勝'+l+'敗']:['dn','番付が下がる',w+'勝'+l+'敗'];}
 if(r.d===1){if(n<=3&&w>=9)return ['up','新入幕の当落線',w+'勝'+l+'敗'];if(w>=11&&n<=8)return ['up','新入幕の見込み',w+'勝'+l+'敗'];if(!kk&&n>=10)return ['dn','幕下に落ちる恐れ',w+'勝'+l+'敗'];return kk?['','十両の中で上がる',w+'勝'+l+'敗']:['dn','十両の中で下がる',w+'勝'+l+'敗'];}
 if(r.d===0)return kk?['up','幕内で番付が上がる',w+'勝'+l+'敗']:['dn','幕内で番付が下がる',w+'勝'+l+'敗'];
 if(w===nb)return ['up','大きく上がる(各段の優勝争い)','全勝'];return kk?['','番付が上がる',w+'勝'+l+'敗']:['dn','番付が下がる',w+'勝'+l+'敗'];}
window.skYoso=function(){if(!on())return;const L=[];[0,G.mp.gh].forEach(h=>scouts(h).forEach(r=>{const x=(r.hist||[]).slice(-1)[0];if(!x||x.b!==G.bnum)return;const g=guess(r,x);L.push([h,r,g]);}));
 if(!L.length){alertM('来場所の番付予想','この場所に出たスカウトした弟子はいません。');return;}
 openM('<div class="bzy"><h3>来場所の番付予想('+E(bname(G.bnum))+'のあと)</h3><table>'+L.map(([h,r,g])=>'<tr><td class="nm">'+E(r.n)+'<small> '+E(sbNm(h))+'</small></td><td>'+E(r.rkS||'')+' → <span class="'+g[0]+'">'+E(g[1])+'</span></td><td class="mute">'+E(g[2])+'</td></tr>').join('')+'</table><div class="mute" style="margin-top:8px">予想です(推定)。決まるのは番付編成会議(番付発表の日)。幕下 15 枚目以内の 7 戦全勝は十両昇進の内規。</div><div class="btns" style="margin-top:10px"><button class="btn main" onclick="closeM()">閉じる</button></div></div>');};
function yosoAuto(){if(!on()||G.phase==='basho')return;const H=G.heya[ME()];if(H.skY===G.bnum)return;if(!scouts(ME()).some(r=>{const x=(r.hist||[]).slice(-1)[0];return x&&x.b===G.bnum;}))return;
 if(typeof modalOn==='function'&&modalOn())return;H.skY=G.bnum;setTimeout(()=>{try{skYoso();}catch(e){}},200);}
/* 本場所タブに差し込む・スカウト比べに予想のボタン */
const R0=render;render=function(){const x=R0.apply(this,arguments);try{if(G&&!UI.title&&on()){
  if(UI.view==='basho'&&G.phase==='basho'){const app=document.getElementById('app');const t=app.querySelector('.abgo')||app.querySelector('.osband')||[...app.children].find(e=>e.classList&&e.classList.contains('pn'));
   if(t&&!app.querySelector('.sk2')){const d=document.createElement('div');d.innerHTML=skBand();[...d.children].forEach(c=>t.parentNode.insertBefore(c,t));}bigCheck();}
  if(UI.view==='home'&&G.phase!=='basho'){const b=document.querySelector('.skb .hd');if(b&&!b.querySelector('.skyb')&&scouts(ME()).some(r=>{const x=(r.hist||[]).slice(-1)[0];return x&&x.b===G.bnum;}))b.insertAdjacentHTML('beforeend','<button class="btn sm skyb" onclick="skYoso()">来場所の番付予想</button>');}
  yosoAuto();}}catch(e){console.error(e);}return x;};
const st=document.createElement('style');st.textContent=
'.sk2{border:1px solid #c9a24a;border-radius:12px;background:#120e08;padding:12px 14px;margin:0 0 12px;color:#eadfc6}.sk2 .hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.sk2 .hd b{font-size:18px;color:#f6d77a}.sk2 .hd .mute{font-size:12px;color:#a99d84}.sk2 .hd .day{margin-left:auto;font-size:13px;color:#a99d84}'+
'.sk2 .score{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;margin:10px 0;background:#1d160c;border-radius:10px;padding:8px 12px}.sk2 .score .s{text-align:center}.sk2 .score .s b{display:block;font-size:30px;color:#f6d77a;line-height:1.1}.sk2 .score .s.me b{color:#8fb8f0}.sk2 .score .s b em{font-size:14px;font-style:normal;color:#e0b44a}.sk2 .score .s small{color:#a99d84;font-size:12px}.sk2 .score .vs{font-size:13px;color:#a99d84;text-align:center}'+
'.sk2 .grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:600px){.sk2 .grid{grid-template-columns:1fr}}.sk2 .col h4{margin:0 0 6px;font-size:14px;color:#c9b98f}.sk2 .col.me h4{color:#8fb8f0}.sk2 .mute{color:#a99d84;font-size:12px}'+
'.sk2 .r{border:1px solid #4a3d2a;border-radius:9px;padding:8px 10px;margin-bottom:8px;background:#1a140c;position:relative}.sk2 .r.big{border:2px solid #d9534f;background:linear-gradient(90deg,#3a1210,#1a140c)}'+
'.sk2 .r .top{display:flex;align-items:baseline;gap:8px;padding-right:110px}.sk2 .r .nm{font-family:var(--shiko,serif);font-weight:700;font-size:18px;color:#f3e7c9}.sk2 .r .rk{font-size:12px;color:#a99d84}'+
'.sk2 .stars{display:flex;flex-wrap:wrap;gap:4px;margin:5px 0}.sk2 .stars i{width:16px;height:16px;border-radius:50%;border:1.5px solid #8a7d66;display:inline-block;box-sizing:border-box}.sk2 .stars i.w{background:#f3e7c9;border-color:#f3e7c9}.sk2 .stars i.l{background:#111;border-color:#f3e7c9}.sk2 .stars i.y{border-style:dotted}.sk2 .stars i.q{border-color:#e0b44a;background:#3a2c0c}'+
'.sk2 .r .line{font-size:12.5px;color:#e8d9b0;line-height:1.6}.sk2 .r .line b{color:#f6d77a}.sk2 .r .tag{position:absolute;right:8px;top:8px;font-size:12px;font-weight:700;padding:2px 8px;border-radius:10px;background:#d9534f;color:#fff;max-width:45%;text-align:right}'+
'.sk2 .r .bt{display:flex;gap:6px;margin-top:6px}.sk2 .r .bt button{font-size:12.5px;padding:4px 10px;border-radius:8px;border:1px solid #c9a24a;background:#2a2010;color:#f3d27a;font-family:inherit;cursor:pointer}'+
'.sk2 .mt{display:inline-block;font-size:11.5px;padding:1px 8px;border-radius:9px;margin-left:6px}.sk2 .mt.g{background:#24361f;color:#9fd18b}.sk2 .mt.m{background:#33301d;color:#e0d08b}.sk2 .mt.b{background:#3a1d1d;color:#f0a0a0}'+
'.sk2 .nav{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:4px}'+
'.yokoku{border:2px solid #d9534f;border-radius:12px;background:linear-gradient(90deg,#3a1210,#120e08);color:#f3e7c9;padding:10px 14px;margin:0 0 12px}.yokoku b{color:#ff8a80;font-size:17px}.yokoku .nm{font-family:var(--shiko,serif);font-size:18px;color:#fff}'+
'.bigban{position:fixed;left:50%;top:40%;transform:translate(-50%,-50%);z-index:9999;width:min(560px,92vw);text-align:center;border:3px solid #e0b44a;border-radius:16px;background:radial-gradient(circle at 50% 30%,#4a3410,#120e08);padding:20px 24px;color:#f6d77a;box-shadow:0 0 60px #e0b44a55;cursor:pointer;animation:bbIn .4s ease-out}'+
'@keyframes bbIn{from{transform:translate(-50%,-50%) scale(.6);opacity:0}to{transform:translate(-50%,-50%) scale(1);opacity:1}}.bigban .k{font-size:14px;color:#e8d9b0}.bigban b{display:block;font-size:34px;margin:8px 0;font-family:var(--shiko,serif)}.bigban .s{font-size:15px;color:#fff}.bigban .x{font-size:11px;color:#a99d84;margin-top:8px}'+
'.bzy{color:#eadfc6}.bzy h3{margin:0 0 8px;color:#f6d77a}.bzy table{width:100%;border-collapse:collapse;font-size:14px}.bzy td{padding:6px 8px;border-top:1px solid #3a3020}.bzy .nm{font-family:var(--shiko,serif);font-weight:700}.bzy .nm small{font-family:inherit;font-weight:400;color:#a99d84}.bzy .up{color:#8fd18b;font-weight:700}.bzy .hot{color:#ff8a80;font-weight:700}.bzy .dn{color:#c9a0a0}.bzy .mute{color:#a99d84;font-size:12px}';
document.head.appendChild(st);
})();
</script>
