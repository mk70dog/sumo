# v236 -> v237:新弟子の候補にチェックを付けられる(ダルマさん「実施」、見本 ck237)。
#  ・札の上に「☐ チェック」ボタン。押すと「✓ チェック中」と金色の枠。もう一度押すと外れる。p.ck に保存。
#  ・チェックした候補は上にまとめて並ぶ。「すべて/✓ チェックだけ」の切り替え(UI.ckOnly)。
#  ・チェックした候補によその部屋が声をかけた・候補から外れた(よその部屋へ入門など)ときは部屋日誌で知らせる。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=236;\nconst SAVE='sumoManager236',SAVE235", "const APPV=237;\nconst SAVE='sumoManager237',SAVE236='sumoManager236',SAVE235")
rep('[SAVE235,SAVE234', '[SAVE236,SAVE235,SAVE234')
rep('<title>Grand Sumo Manager v236', '<title>Grand Sumo Manager v237')
JS = r"""<script>/* v237:新弟子の候補にチェック */
(function(){
const fp=f=>typeof forP==='function'?forP(f):f();
const sh=scoutHTML;scoutHTML=function(){const P=(G.pros||[]).slice();let h=sh.apply(this,arguments);try{
 const d=document.createElement('div');d.innerHTML=h;const W=d.querySelector('.cards.sc');if(!W)return h;
 const cards=[...W.querySelectorAll(':scope > .card')];const n=P.filter(p=>p.ck).length;if(!n)UI.ckOnly=0;
 cards.forEach((c,i)=>{const p=P[i];if(!p)return;const inf=c.querySelector('.info');
  if(inf)inf.insertAdjacentHTML('afterbegin','<div class="ckrow"><button class="ckb'+(p.ck?' on':'')+'" onclick="ckTog(\''+p.cid+'\')">'+(p.ck?'✓ チェック中':'☐ チェック')+'</button></div>');
  if(p.ck)c.classList.add('ckd');else if(UI.ckOnly)c.remove();});
 cards.filter((c,i)=>P[i]&&P[i].ck).reverse().forEach(c=>W.prepend(c));
 if(P.length)W.insertAdjacentHTML('beforebegin','<div class="ckbar"><button class="'+(UI.ckOnly?'':'on')+'" onclick="ckOnly(0)">すべて '+P.length+'</button><button class="'+(UI.ckOnly?'on':'')+'" onclick="ckOnly(1)"'+(n?'':' disabled')+'>✓ チェックだけ '+n+'</button><span class="mute" style="font-size:12px">チェックした候補は上に並び、よその部屋が動いたら部屋日誌で知らせます</span></div>');
 return d.innerHTML;}catch(e){console.error(e);return h;}};
function keep(f){const b=document.querySelector('#pv .pvb');const y=b?b.scrollTop:window.scrollY;f();const b2=document.querySelector('#pv .pvb');if(b2)b2.scrollTop=y;else window.scrollTo(0,y);}
window.ckTog=function(cid){const p=(G.pros||[]).find(x=>String(x.cid)===String(cid));if(!p)return;if(p.ck)delete p.ck;else{p.ck=1;p.ckR=p.riv||0;}save();keep(render);};
window.ckOnly=function(v){UI.ckOnly=v?1:0;keep(render);};
/* 知らせ:チェックした候補の動き */
function snap(){const m={};(G.pros||[]).forEach(p=>{if(p.ck)m[p.cid]={n:p.n,rid:p.r&&p.r.id,riv:p.riv||0};});return m;}
function check(m){(G.pros||[]).forEach(p=>{const o=m[p.cid];if(!o||!p.ck)return;const rv=p.riv||0;if(rv>o.riv&&rv>(p.ckR||0)){p.ckR=rv;addNews('チェックしていた候補の'+p.n+'に、よその部屋が声をかけ始めました(ほかに '+rv+' 部屋)。');}});
 for(const cid in m){if((G.pros||[]).some(p=>String(p.cid)===String(cid)))continue;const o=m[cid];const r=o.rid!=null?G.R[o.rid]:null;if(r&&r.h===ME())continue;
  addNews('チェックしていた候補の'+o.n+'は、候補から外れました'+(r&&r.h!=null&&G.heya[r.h]?'('+G.heya[r.h].n+'部屋に入門)':'(よその部屋へ入門・進学など)')+'。');}}
['doWeek','nextCycle','advanceDay'].forEach(fn=>{const f0=window[fn];if(typeof f0!=='function')return;window[fn]=function(){let m={};try{fp(()=>{m=snap();});}catch(e){}const r=f0.apply(this,arguments);try{fp(()=>check(m));}catch(e){console.error(e);}return r;};});
document.head.insertAdjacentHTML('beforeend','<style>.ckrow{margin:-2px 0 4px;text-align:right}.ckb{font-size:12px;padding:3px 10px;border-radius:12px;border:1px solid #c9a24a;background:#fff;color:#7a5a10;font-weight:700;cursor:pointer}.ckb.on{background:#c9a24a;color:#fff}.cards.sc .card.ckd{box-shadow:0 0 0 3px #c9a24a inset}.ckbar{display:flex;gap:6px;align-items:center;margin:6px 0 8px;flex-wrap:wrap}.ckbar button{padding:4px 12px;border:1px solid #cdbf9f;border-radius:14px;background:#fff;color:#2b2118;font-size:13px;font-weight:600;cursor:pointer}.ckbar button.on{background:#7a1f1f;color:#fff;border-color:#7a1f1f}.ckbar button:disabled{opacity:.45;cursor:default}</style>');
})();
</script>"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)

# 追加(ダルマさん「取組板・星取表が下すぎて見にくい」):v234 の欄を、今日の結果のすぐ下(結果がない日は場所の見出しのすぐ下)へ。見出しに「▼ 取組板・星取表」のボタン。
s = open(dst, encoding='utf-8').read()
rep("return h+panel();}catch(e){console.error(e);return h;}};",
    "const P=panel();let i=h.search(/<div class=\"pn\"><h2>(\\d+日目|千秋楽)の結果/);let at=-1;if(i>=0)at=h.indexOf('<div class=\"pn\">',i+10);else{const j=h.indexOf('<div class=\"pn\">');at=j>=0?h.indexOf('<div class=\"pn\">',j+10):-1;}"
    "let out=at>=0?h.slice(0,at)+P+h.slice(at):h+P;const b=out.indexOf('<div class=\"btns\">');if(b>=0)out=out.slice(0,b+18)+'<button class=\"btn\" onclick=\"hsJump()\">▼ 取組板・星取表</button>'+out.slice(b+18);return out;}catch(e){console.error(e);return h;}};"
    "window.hsJump=function(){const e=document.getElementById('hsP');if(e)e.scrollIntoView({behavior:'smooth',block:'start'});};")
open(dst, 'w', encoding='utf-8').write(s)
print('ok2', dst)
