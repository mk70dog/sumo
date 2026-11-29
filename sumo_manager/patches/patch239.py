# v235 -> v236:育て方の設計を変えた直後は「担当の親方の見立て」だけを出し、合い具合の数字は稽古の週を重ねると見えてくる(ダルマさん 案 C「実施」、見本 mt236)。
#  ・変えた直後(稽古 0〜1 週):担当の親方(部屋付き親方、いなければ師匠)のひとこと。数字は ×?.??。見立ての当たりやすさは目利きで決まる(推定)。
#    ほかに目利きのいちばん高い親方(師匠を含む)の見立てがちがうときは、その親方もひとこと。
#  ・稽古 2〜5 週:おおよその数字(×1.1 前後)。6 週か、本場所を 1 つ終えると、はっきりした数字。見立てが当たったかも出す。
#  ・育成ノートで見つけた法則の分は、変えた直後から「わかっている分」として出す。
#  ・伸びへの効き目は今までどおり変えた週から。遅れるのは見えることだけ。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=235;\nconst SAVE='sumoManager235',SAVE234", "const APPV=236;\nconst SAVE='sumoManager236',SAVE235='sumoManager235',SAVE234")
rep('[SAVE234,SAVE233', '[SAVE235,SAVE234,SAVE233')
rep('<title>Grand Sumo Manager v235', '<title>Grand Sumo Manager v236')
JS = r"""<script>/* v236:設計の見立て(親方のひとこと)と、少しずつ見えてくる合い具合。数字はすべて推定 */
(function(){
const fp=f=>typeof forP==='function'?forP(f):f();
function key(r){return [dsM(r),dsP(r),r.wplan==null?1:r.wplan,dsTa(r)].join('|');}
function coachS(r){let c=null;(G.staff||[]).forEach(s=>{if(s.role!=='co'||c)return;const a=coA(s);if((a.t==='one'&&a.r===r.id)||(a.t==='seki'&&r.d<=1)||(a.t==='waka'&&r.d>=2))c=s;});return c;}
function oyW(){const h=me();return {k:'oy',n:'師匠',mk:(h.oy&&h.oy.meki)||10,role:'師匠'};}
function stW(s){return {k:s.sid,n:String(s.n||'').replace(/^元・/,'')+'親方',mk:(s.sk&&s.sk.meki)||10,role:'部屋付き親方'};}
function truth(f){return f>=1.04?1:f<=.9?-1:0;}
/* 目利き 8 で 65%、14 で 80%、20 で 95% 当たる(推定) */
function acc(mk){return Math.max(.5,Math.min(.95,.45+mk*.025));}
const T0={1:['この子には合いそうですな。しばらく続けさせましょう。','悪くない。この子の体と性分なら、これは合うはずです。','これは当たりかもしれん。顔つきが違う。'],
 0:['どうでしょうな…。しばらく様子を見んと何とも。','可もなく不可もなく、といったところか。','合うとも合わんとも、まだ言えませんな。'],
 '-1':['うーん、この子には合わん気がしますな。','無理をさせとるように見える。','この子の良さが消えてしまわんか心配です。']};
const T1={1:['動きが変わってきました。悪くない。','稽古の手応えが出てきました。','四股の踏み方が変わってきた。']
 ,0:['目に見える変化は、まだあまり…。','大きくは変わらんですな。'],'-1':['どうも伸びが鈍い。','稽古に身が入っとらんように見える。']};
const T2={1:['やはり合っとる。この子はこのまま行きましょう。'],0:['大きくは変わらん。ほかの手もあるかもしれません。'],'-1':['この設計は合っとらん。見直しましょう。']};
const pk=a=>a[Math.floor(Math.random()*a.length)];
function opin(w,tv){const ok=Math.random()<acc(w.mk);const v=ok?tv:pk([-1,0,1].filter(x=>x!==tv));return Object.assign({},w,{v:v,t:pk(T0[v])});}
function mkOp(r){const tv=truth(dsF0(r));const c=coachS(r);const main=c?stW(c):oyW();
 const cand=[oyW()].concat((G.staff||[]).filter(s=>s.role==='co').map(stW)).filter(w=>String(w.k)!==String(main.k)).sort((a,b)=>b.mk-a.mk);
 const o=[opin(main,tv)];if(cand.length){const s2=opin(cand[0],tv);if(s2.v!==o[0].v)o.push(s2);}return o;}
function sync(r,week){const k=key(r);if(r.dsK==null){r.dsK=k;r.dsW=9;r.dsO=null;return;}
 if(k!==r.dsK){r.dsK=k;r.dsW=0;r.dsO=mkOp(r);r.dsT1=null;return;}if(week)r.dsW=(r.dsW||0)+1;}
window.dsSync=sync;
function pic(w){try{if(w.k==='oy'){const h=me();const p=typeof piOy==='function'?piOy(h.o2||''):null;if(p)return p;}else{const s=(G.staff||[]).find(x=>x.sid===w.k);const p=s&&typeof piOfS==='function'?piOfS(s):null;if(p)return p;}
 const L=(typeof FACE!=='undefined'&&FACE.oy)||[];return L.length?L[(w.k==='oy'?0:(+w.k||0))%L.length]:null;}catch(e){return null;}}
const rl=(w,i)=>i===0?(w.k==='oy'?'担当':'担当・部屋付き親方'):w.role;
function face(w,role,t){const p=pic(w);return '<div class="mtf">'+(p?'<img src="'+p+'" alt="">':'<div class="mtn">親</div>')+'<div><b>'+esc(w.n)+'</b><small>'+esc(role)+' 目利き '+Math.round(w.mk)+'</small></div></div><div class="mts">「'+esc(t)+'」</div>';}
function known(r){const h=G.heya[r.h];let f=.94,n=0;for(const [w,st] of dsLaws(r)){if(lawSt(h,w.id)!==2)continue;f+=(st>0?w.v:w.bv)*lawK(w.id);n++;}return n?Math.max(.75,Math.min(1.5,f)):null;}
function block(r){sync(r,0);const f=dsF0(r);const W=r.dsW||0;const tv=truth(f);const O=r.dsO;const ph=W>=6?2:W>=2?1:0;
 const bar=(x,bl)=>'<span class="dsbar"><i style="width:'+Math.round((x-.75)/.75*100)+'%'+(bl?';filter:blur(3px);opacity:.5':'')+'"></i></span>';
 let h='<div class="mtw1">';
 if(O&&O.length){const m=O[0];
  if(ph===0){O.forEach((w,i)=>{h+=face(w,rl(w,i),w.t);});}
  else if(ph===1){r.dsT1=r.dsT1||pk(T1[tv]);h+=face(m,rl(m,0),r.dsT1);}
  else{h+=face(m,rl(m,0),T2[tv][0])+'<div class="mtok '+(m.v===tv?'ok':'ng')+'">'+esc(m.n)+'の最初の見立ては'+(m.v===tv?'当たっていました':'外れていました')+'。'+(O[1]?' '+esc(O[1].n)+'の見立ては'+(O[1].v===tv?'当たっていました':'外れていました')+'。':'')+'</div>';}}
 const fx=Math.round(f*100)/100,fa=Math.round(f*10)/10;
 if(ph===0)h+='<div class="dsf">合い具合 <b class="mtq">×?.??</b>'+bar(1.125,1)+'<span class="mute" style="font-size:12px">まだ手応えは見えない(稽古をあと '+(2-W)+' 週重ねると見えてくる)</span></div>';
 else if(ph===1)h+='<div class="dsf">合い具合 <b class="mtg">×'+fa.toFixed(1)+' 前後</b>'+bar(fa)+'<span class="mute" style="font-size:12px">稽古をあと '+(6-W)+' 週か、本場所を終えるとはっきりする</span></div>';
 else h+='<div class="dsf">合い具合 <b class="'+(f>=1.15?'kin':f<1?'shu':'')+'">×'+fx.toFixed(2)+'</b>'+bar(f)+'<span class="mute" style="font-size:12px">0.75〜1.5。体格・性格・出身と設計がかみ合うほど伸びる</span></div>';
 if(ph<2){const k=known(r);if(k!=null)h+='<div class="dsl mute">育成ノートでわかっている分だけなら ×'+k.toFixed(2)+'</div>';}
 return h+'</div>';}
function tf(h,r){try{if(!h||!r||r.h!==ME())return h;const i=h.indexOf('<div class="dsf">');if(i<0)return h;const j=h.indexOf('</div>',i);
  h=h.slice(0,i)+block(r)+h.slice(j+6);
  if((r.dsW||0)<2&&r.dsO){h=h.replace(/<div class="dsl mute">(まだわからない手応え|何かが合っていない)[^<]*<\/div>/,'').replace(/<div class="dsl ng">合っていない法則があると[^<]*<\/div>/,'');}}catch(e){console.error(e);}return h;}
/* 力士の画面(stHTML)の中の「育て方の設計」を差し替える */
const sh0=stHTML;stHTML=function(r){return tf(sh0.apply(this,arguments),r);};
if(typeof window.dsHTML==='function'){const d0=window.dsHTML;window.dsHTML=function(r){return tf(d0.apply(this,arguments),r);};}
/* 稽古の週:変わっていなければ 1 週進める */
const dw=doWeek;doWeek=function(){const tr=G&&G.phase==='train';const res=dw.apply(this,arguments);try{if(tr)fp(()=>{own().forEach(r=>sync(r,1));});}catch(e){console.error(e);}return res;};
/* 本場所を終えたら、1 週でも稽古した設計ははっきりする */
const eb=endBasho;endBasho=function(){const res=eb.apply(this,arguments);try{fp(()=>{own().forEach(r=>{if(r.dsK!=null&&(r.dsW||0)>=1)r.dsW=Math.max(r.dsW,6);});});}catch(e){console.error(e);}return res;};
document.head.insertAdjacentHTML('beforeend','<style>.mtw1{margin:10px 0 4px}.mtf{display:flex;gap:8px;align-items:center;margin-top:6px}.mtf img{width:44px;height:44px;border-radius:50%;object-fit:cover;object-position:top;border:2px solid #c9a24a}.mtn{width:44px;height:44px;border-radius:50%;background:#7a1f1f;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800}.mtf b{display:block;font-size:14px}.mtf small{font-size:11px;opacity:.75}.mts{font-size:13px;margin:2px 0 4px 52px;line-height:1.5}.mtok{font-size:12px;margin:0 0 4px 52px}.mtok.ok{color:#7fbf8c}.mtok.ng{color:#e0806a}.dsf b.mtq{color:#999;letter-spacing:1px}.dsf b.mtg{color:#e6d39a}</style>');
})();
</script>"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
