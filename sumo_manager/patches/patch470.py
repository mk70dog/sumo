# v467 今週の会話を窓に(見本 会話_見本3。ダルマさん「重なって見えにくい 別の表示に変更」→「見本 3:窓でまとめて読む」)
# ・絵の上の吹き出し(cvPlace)は出さない。「今週やること」に「💬 今週の会話 N 件」ボタン。押すと窓でまとめて読む(親方は左・相手は右)。
#   まだ読んでいない週は金の点。閉じると読んだことにする(G.cvW)。部屋の人カードの「今週の会話を聞く」も同じ窓。
# ・親方の悩みごと:下の欄は出さない(悩みごとは窓で答える)。ボタンの字「▼ 押すと答える場所へ」→「押すと開きます」。
#   evJump は、下の欄が見えないときは前から窓を開く(v446 のしくみ)。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=466;", "const APPV=467;")
rep("const SAVE='sumoManager466',SAVE465", "const SAVE='sumoManager467',SAVE466='sumoManager466',SAVE465")
rep('[SAVE465,SAVE464,SAVE463', '[SAVE466,SAVE465,SAVE464,SAVE463')
rep("<title>It's a Sumo World v466", "<title>It's a Sumo World v467")
rep("<small>▼ 押すと答える場所へ</small>","<small>押すと開きます</small>")
rep(" if(nay){nay.classList.add('hm7n');g.after(nay);}"," if(nay){nay.classList.add('hm7n');nay.style.display='none';}")
JS=r"""<style>/* v467 今週の会話の窓 */
html body #app .cvwb{display:inline-flex;align-items:center;gap:6px;background:rgb(18,32,58)!important;color:#f6d77a!important;border:1px solid #3f6fb8!important;border-radius:6px;padding:3px 10px;font-size:13px;cursor:pointer;margin-left:6px;position:relative;white-space:nowrap}
html body #app .cvwb.nw::after{content:'';position:absolute;top:-4px;right:-4px;width:10px;height:10px;border-radius:50%;background:#e0b44a;box-shadow:0 0 0 2px #0f0d0b}
.cvwin h2{margin:0 0 12px}.cvwin h2 small{font-size:13px;color:#9c8f78;margin-left:8px;font-weight:400}
.cvwin .ln{display:flex;gap:10px;align-items:flex-end;margin:0 0 10px}
.cvwin .ln.r{flex-direction:row-reverse}
.cvwin .fc{flex:none;width:52px;height:52px;overflow:hidden;border-radius:6px;background:#e9dcbd;display:flex;align-items:center;justify-content:center}
.cvwin .fc img{width:100%;height:100%;object-fit:contain}
.cvwin .fc .dpff{min-height:0!important;height:100%!important;width:30px!important;font-size:13px!important;padding:3px 0!important;margin:0 auto!important;overflow:hidden}
.cvwin .bb{background:#f4ead4;color:#2a2117;border-radius:12px;padding:8px 12px;font-size:15px;max-width:78%;line-height:1.5}
.cvwin .ln.r .bb{background:#1f3355;color:#f3e7c8}
.cvwin .bb b{display:block;font-size:11px;opacity:.7;font-weight:400}
</style>
<script>/* v467 今週の会話を窓で読む */
(function(){
window.cvPlace=function(){const o=document.getElementById('cvbub');if(o)o.remove();};
function cvWinHTML(){const L=cvWeek();if(!L.length)return '';
 const face=x=>{try{return dpFace(x.k,x.lb)}catch(e){return ''}};
 const ph=G.phase==='train'?'稽古 第'+G.wk+'週':G.phase==='basho'?'本場所':'場所のあと';
 return '<div class="cvwin"><h2>今週の部屋の会話<small>'+esc(bname(G.bnum))+'・'+ph+'</small></h2>'+L.map(x=>'<div class="ln'+(x.r?' r':'')+'"><div class="fc">'+face(x)+'</div><div class="bb"><b>'+esc(x.who)+'</b>'+esc(x.t)+'</div></div>').join('')+'<div class="btns" style="justify-content:flex-end"><button class="btn" onclick="cvWinClose()">閉じる</button></div></div>';}
function cvWin(){const h=cvWinHTML();if(!h){alertM&&alertM('今週の会話','今週は、まだ話がありません。');return;}openM(h);const mb=document.getElementById('mbox');if(mb)mb.scrollTop=0;}
function cvWinClose(){try{G.cvW=cvKey();save();}catch(e){}closeM();render();}
window.cvWin=cvWin;window.cvWinClose=cvWinClose;
window.cvReopen=function(){cvWin();};
function addBtn(){if(UI.view!=='home')return;const t=document.querySelector('#app .hbtop');if(!t||t.querySelector('.cvwb'))return;
 let L=[];try{L=cvWeek();}catch(e){}if(!L.length)return;
 const b=document.createElement('span');b.className='cvwb'+((G.cvW||'')!==cvKey()?' nw':'');b.setAttribute('role','button');b.textContent='💬 今週の会話 '+L.length+' 件';b.onclick=cvWin;
 const ev=t.querySelector('.hbev');if(ev)ev.after(b);else{const r=t.querySelector('.hbln')||t.querySelector('.hbp')||t;r.appendChild(b);}}
const R0=window.render;window.render=function(){const x=R0.apply(this,arguments);try{addBtn();cvPlace();}catch(e){console.error(e)}return x;};
})();
</script>
</body>"""
rep("</body>",JS)
open(dst,'w',encoding='utf-8').write(s)
