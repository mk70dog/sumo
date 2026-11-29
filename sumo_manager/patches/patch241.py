# v237 -> v238:自分の部屋の力士の四股名を変えられる(改名届。ダルマさん「実施」、見本 km238)。
#  実際:改名届は各場所の千秋楽から番付編成会議までに出し、編成会議で承認される(四股名の解説、Weblio 辞書=Wikipedia 2026/05/23 版)。
#        例:2026 年初場所の新番付で伯桜鵬が伯乃富士に改名(デイリー 2025-12-22)。
#  ゲーム:力士の窓の「四股名を変える」→ 改名届の窓(自由に入力・候補 3 つ・師匠の四股名・引退した部屋の先輩の四股名)。
#          届けは次の番付発表(nextCycle)で効く。それまでは「改名予定」で取り消せる。気力 +4、関取は人気 −3(数字は今の悩みごと「四股名の改名」と同じ)。
#          番付表・取組板/星取表・力士の窓に、改名した場所だけ「(旧 ○○)」。絵は旧名でも引けるようにする。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=237;\nconst SAVE='sumoManager237',SAVE236", "const APPV=238;\nconst SAVE='sumoManager238',SAVE237='sumoManager237',SAVE236")
rep('[SAVE236,SAVE235', '[SAVE237,SAVE236,SAVE235')
rep('<title>Grand Sumo Manager v237', '<title>Grand Sumo Manager v238')
JS = r"""<script>/* v238:四股名の改名届 */
(function(){
const fp=f=>typeof forP==='function'?forP(f):f();
function nextB(){return bname(G.bnum+1);}
function active(){const S=new Set();for(const id in G.R){const r=G.R[id];if(r&&!r.ret)S.add(r.n);}return S;}
function okName(r,n){n=String(n||'').trim();if(!n)return '四股名を入れてください。';if(n.length>6)return '6 文字までにしてください。';
 if(!/^[ぁ-ゟ゠-ヿ一-鿿々ノの・]+$/.test(n))return '漢字・ひらがな・カタカナで入れてください。';
 if(n===r.n)return '今の四股名と同じです。';const A=active();if(A.has(n))return '「'+n+'」はいま土俵にいる力士の四股名です。';
 for(const id in G.R){const x=G.R[id];if(x&&x.id!==r.id&&x.kmP&&x.kmP.n===n)return '「'+n+'」はほかの弟子の改名予定に使っています。';}return '';}
function seniors(){const A=active();const L=(G.retired||[]).filter(x=>x&&x.own&&x.n&&!A.has(x.n));L.sort((a,b)=>(a.best==null?999:a.best)-(b.best==null?999:b.best));const out=[];L.forEach(x=>{if(!out.includes(x.n)&&out.length<2)out.push(x.n);});return out;}
function sugg(){const h=me();const L=[];for(let i=0;i<20&&L.length<3;i++){const n=shikona(i<12?h.pre:undefined);if(n&&!L.includes(n))L.push(n);}return L;}
window.kmOpen=function(id){const r=G.R[id];if(!r||r.h!==ME()||r.ret)return;UI.kmS=UI.kmS&&UI.kmS.id===id?UI.kmS:{id:id,L:sugg(),v:''};const S=UI.kmS;if(!S.v)S.v=S.L[0]||'';
 const h=me();const oy=h.o2&&!active().has(h.o2)?h.o2:'';const sn=seniors();const pb=(n,lab)=>'<button class="pc" onclick="kmPut(\''+esc(n)+'\')">'+esc(lab||n)+'</button>';
 openM('<h2>四股名を変える<span class="sub" style="margin-left:10px">'+esc(r.n)+'('+esc(r.rkS||'')+')</span></h2>'+
 '<p class="kaku" style="font-size:13px">改名届は、場所が終わってから番付編成会議までに出し、会議で認められると<b>次の番付から</b>新しい四股名になります。いま出すと「'+esc(nextB())+'」の番付から変わります。</p>'+
 '<label class="kmL">新しい四股名<input id="kmI" class="kmI" value="'+esc(S.v)+'" maxlength="6" oninput="UI.kmS.v=this.value;kmChk()"></label><div id="kmE" class="shu" style="font-size:12px;min-height:16px"></div>'+
 '<div class="kmS"><span class="mute">候補:</span>'+S.L.map(n=>pb(n)).join('')+'<button class="pc" onclick="kmMore()">ほかの候補</button></div>'+
 ((oy||sn.length)?'<div class="kmS"><span class="mute">ゆかりの四股名:</span>'+(oy?pb(oy,'師匠の四股名「'+oy+'」を継ぐ'):'')+sn.map(n=>pb(n,'部屋の先輩「'+n+'」を継ぐ')).join('')+'</div>':'')+
 '<div class="kmS"><span class="mute">冠字(部屋の字):</span><b>'+esc(h.pre||'なし')+'</b>'+(h.pre?'<span class="mute" style="font-size:12px">候補は冠字を使っています</span>':'')+'</div>'+
 '<div class="kmN">・本人の気持ちが少し上がります(気力 +4)。<br>・関取は、名前が知られているぶん、人気が少し下がります。<br>・改名した場所は、番付表・取組板・力士の画面に「(旧 '+esc(r.n)+')」と並べて出ます。'+(r.real?'<br>・実在の力士です。ゲームの中だけの改名になります。':'')+'</div>'+
 '<div class="btns"><button class="btn main" onclick="kmGo('+id+')">改名届を出す</button><button class="btn" onclick="showR('+id+')">やめる</button></div>');
 kmChk();};
window.kmPut=function(n){if(!UI.kmS)return;UI.kmS.v=n;const i=document.getElementById('kmI');if(i)i.value=n;kmChk();};
window.kmMore=function(){if(!UI.kmS)return;UI.kmS.L=sugg();UI.kmS.v=UI.kmS.L[0]||'';kmOpen(UI.kmS.id);};
window.kmChk=function(){const S=UI.kmS;if(!S)return;const r=G.R[S.id];const e=document.getElementById('kmE');if(e)e.textContent=r?okName(r,S.v):'';};
window.kmGo=function(id){const r=G.R[id];const S=UI.kmS;if(!r||!S)return;const n=String(S.v||'').trim();const ng=okName(r,n);if(ng){kmChk();return;}
 r.kmP={n:n,b:G.bnum};UI.kmS=null;addNews(r.n+'の改名届を出しました。'+nextB()+'の番付から「'+n+'」になります。');save();showR(id);};
window.kmCancel=function(id){const r=G.R[id];if(!r||!r.kmP)return;const n=r.kmP.n;delete r.kmP;addNews(r.n+'の改名届(「'+n+'」)を取り下げました。');save();showR(id);};
function apply(r){const n=r.kmP.n;delete r.kmP;if(okName(r,n))return;const o=r.n;r.oldN=(r.oldN||[]).concat([o]);r.n=n;G.names=G.names||{};G.names[n]=1;r.kmB=G.bnum+1;
 r.mor=cl(r.mor+4,0,100);if(r.d<=1)r.pop=cl((r.pop||20)-3,0,100);alias(r);addNews(o+'は「'+n+'」に改名しました('+bname(G.bnum+1)+'の番付から)。');}
function alias(r){try{if(typeof PIMG==='undefined'||PIMG[r.n])return;for(const o of (r.oldN||[]))if(PIMG[o]){PIMG[r.n]=PIMG[o];return;}}catch(e){}}
const nc=nextCycle;nextCycle=function(){try{if(!(typeof anyEv==='function'&&anyEv()))fp(()=>{own().forEach(r=>{if(r.kmP)apply(r);});});}catch(e){console.error(e);}return nc.apply(this,arguments);};
/* 起動時:改名した力士の絵 */
try{if(G&&G.R)for(const id in G.R){const r=G.R[id];if(r&&r.oldN)alias(r);}}catch(e){}
/* 力士の窓:ボタン・改名予定・旧名 */
const sr=showR;showR=function(id){const x=sr.apply(this,arguments);try{const r=G.R[id];const b=document.getElementById('mbox');if(!r||!b)return x;
 let t='';if(r.oldN&&r.oldN.length)t+='<div class="kmo">旧 '+r.oldN.slice().reverse().map(esc).join('・')+'</div>';
 if(r.h===ME()&&!r.ret){t+='<div class="kmrow">'+(r.kmP?'<span class="kmp">改名予定:「'+esc(r.kmP.n)+'」('+esc(nextB())+'の番付から)</span><button class="btn sm" onclick="kmCancel('+id+')">取り下げる</button>':'<button class="btn sm" onclick="UI.kmS=null;kmOpen('+id+')">四股名を変える</button>')+'</div>';}
 if(t){const rk=b.querySelector('.rk.big');if(rk)rk.insertAdjacentHTML('afterend',t);else b.insertAdjacentHTML('afterbegin',t);}}catch(e){console.error(e);}return x;};
/* 番付表・取組板/星取表:改名した場所だけ(旧 ○○) */
function mark(h,sel){try{const L=[];for(const id in G.R){const r=G.R[id];if(r&&!r.ret&&r.kmB===G.bnum&&r.oldN&&r.oldN.length)L.push(r);}if(!L.length)return h;
 const d=document.createElement('div');d.innerHTML=h;const N=new Map(L.map(r=>[r.n,r.oldN[r.oldN.length-1]]));
 d.querySelectorAll(sel).forEach(e=>{const t=e.textContent.trim();if(N.has(t)&&!e.querySelector('.kmold'))e.insertAdjacentHTML('beforeend','<small class="kmold">(旧 '+esc(N.get(t))+')</small>');});return d.innerHTML;}catch(e){return h;}}
const bz=banzukeHTML;banzukeHTML=function(){return mark(bz.apply(this,arguments),'.bz td, .bz td *');};
const bh=bashoHTML;bashoHTML=function(){return mark(bh.apply(this,arguments),'#hsP .nmc b');};
document.head.insertAdjacentHTML('beforeend','<style>.kmL{display:block;font-weight:700;margin:8px 0}.kmI{display:block;margin-top:4px;font-size:22px;padding:6px 10px;width:220px;max-width:100%;font-family:"Hiragino Mincho ProN","Yu Mincho",serif}.kmS{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:6px 0}.kmN{font-size:12px;line-height:1.7;margin:10px 0;padding:8px 10px;border-radius:6px;background:rgba(201,162,74,.12)}.kmrow{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:4px 0}.kmp{font-size:13px;color:#b8860b;font-weight:700}.kmo{font-size:12px;opacity:.8;margin:2px 0}.kmold{font-size:10px;opacity:.75;margin-left:2px;white-space:nowrap}</style>');
})();
</script>"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
