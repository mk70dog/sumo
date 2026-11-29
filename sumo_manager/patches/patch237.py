# v233 -> v234:本場所に「取組板」(テレビ中継の形)と「星取表」(新聞の形)を足す(ダルマさん「実施」、見本 hs234)。
# あわせて、場所の途中の休場で次の日の取組が消え、相手の取組がなくなる不具合を直す(実際は前日に決まった取組は不戦勝・不戦敗)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=233;\nconst SAVE='sumoManager233',SAVE232", "const APPV=234;\nconst SAVE='sumoManager234',SAVE233='sumoManager233',SAVE232")
rep('[SAVE232,SAVE231', '[SAVE233,SAVE232,SAVE231')
rep('<title>Grand Sumo Manager v233', '<title>Grand Sumo Manager v234')

# 休場:前日までに決まった(=明日の)取組は残して不戦勝・不戦敗に。まだ決まっていない先の取組からは外し、組み直す。
rep("""function goKyujo(r,day){const B=G.B;const c=B.rec[r.id];if(c.ky)return;c.ky=true;
 const paired=new Set();B.cur.forEach(p=>{paired.add(p[0]);paired.add(p[1]);});
 c.days.forEach(x=>{if(x>day&&!c.res[x-1]&&!(x===day+1&&paired.has(r.id)))c.res[x-1]={r:'や'};});
 B.next=B.next.filter(p=>p[0]!==r.id&&p[1]!==r.id);
}""",
"""function goKyujo(r,day){const B=G.B;const c=B.rec[r.id];if(c.ky)return;c.ky=true;
 const has=p=>p[0]===r.id||p[1]===r.id;const inD=!!G._inDay;const curD=inD?day:day+1,nxD=curD+1;
 (B.cur||[]).forEach(p=>{p.day=curD;});(B.next||[]).forEach(p=>{p.day=nxD;});
 if(!inD&&day<=0){B.cur=[];B.next=[];B.cur=makePairs(1);B.next=makePairs(2);c.days.forEach(x=>{if(!c.res[x-1])c.res[x-1]={r:'や'};});return;}
 const ann=(curD===day+1&&(B.cur||[]).some(has))||(nxD===day+1&&(B.next||[]).some(has));
 c.days.forEach(x=>{if(x>day&&!c.res[x-1]&&!(x===day+1&&ann))c.res[x-1]={r:'や'};});
 if(nxD>day+1&&(B.next||[]).some(has)&&nxD<=15){B.next=[];B.next=makePairs(nxD);}
}
{const ad0=advanceDay;advanceDay=function(){G._inDay=1;try{return ad0.apply(this,arguments);}finally{delete G._inDay;}};}""")

JS = r"""<script>/* v234:取組板(テレビの形)と星取表(新聞の形) */
(function(){
const CSS=`
.hsw{--hk:#2b2118;--hp:#f6efe0;--hl:#cdbf9f}
.hsw .hstab{display:flex;gap:6px;margin:4px 0 8px;flex-wrap:wrap;align-items:center}
.hsw .hstab b{padding:4px 12px;border:1px solid var(--hl);border-radius:14px;background:#fff;color:#2b2118;font-weight:600;font-size:13px;cursor:pointer}
.hsw .hstab b.on{background:#7a1f1f;color:#fff;border-color:#7a1f1f}
.hsw .hstab .hsnote{font-size:12px;color:var(--mute,#7a6a50)}
.hsw .hsbig b{font-size:14px;padding:6px 16px}
.hsn{display:grid;grid-template-columns:1fr 92px 1fr;background:var(--hp);border:2px solid var(--hk);color:var(--hk)}
.hsn.one{grid-template-columns:1fr}
.hsn .sd{min-width:0}
.hsn .hd{display:grid;grid-template-columns:30px 82px 34px 1fr;border-bottom:2px solid var(--hk);font-size:11px;font-weight:700;background:#efe4cc}
.hsn .hd>span{padding:2px 3px}.hsn .hd .dd{display:grid;grid-template-columns:repeat(15,1fr);text-align:center;padding:2px 0}
.hsn .row{display:grid;grid-template-columns:30px 82px 34px 1fr;border-bottom:1px solid var(--hl);min-height:58px}
.hsn .row.me{background:#fff4cf}
.hsn .rk{writing-mode:vertical-rl;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;border-right:1px solid var(--hl);letter-spacing:1px}
.hsn .nmc{padding:3px 4px;border-right:1px solid var(--hl);display:flex;flex-direction:column;justify-content:center;cursor:pointer;min-width:0}
.hsn .nmc b{font-size:16px;line-height:1.15;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;white-space:nowrap;overflow:hidden;text-overflow:clip}
.hsn .nmc small{font-size:9.5px;color:#6b5b45;line-height:1.2;white-space:nowrap;overflow:hidden}
.hsn .me .nmc b{color:#8a5a00}
.hsn .sc{display:flex;flex-direction:column;align-items:center;justify-content:center;border-right:1px solid var(--hl);font-weight:700;font-size:14px;line-height:1.1}
.hsn .sc i{font-style:normal;font-size:10px}.hsn .sc .kk{color:#b8860b}
.hsn .ds{display:grid;grid-template-columns:repeat(15,1fr)}
.hsn .c{display:flex;flex-direction:column;align-items:center;border-right:1px dotted #d9ceb3;padding-top:2px;min-width:0;overflow:hidden}
.hsn .c .st{font-size:13px;line-height:1}
.hsn .c .on{writing-mode:vertical-rl;font-size:10px;line-height:1;margin-top:2px;letter-spacing:-.5px;font-family:"Hiragino Mincho ProN","Yu Mincho",serif}
.hsn .c.ky .st{font-size:11px;color:#7a1f1f}
.hsn .c.td{background:rgba(201,162,74,.13)}
.hsn .mid{border-left:2px solid var(--hk);border-right:2px solid var(--hk);display:flex;flex-direction:column;align-items:center;padding:6px 2px;text-align:center;background:#fbf6ea}
.hsn .mid .t{font-size:12px;font-weight:700;border:1px solid var(--hk);padding:1px 6px;margin:8px 0 2px}
.hsn .mid .big{writing-mode:vertical-rl;font-size:30px;font-weight:800;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;margin:4px 0;letter-spacing:4px}
.hsn .mid .mn{writing-mode:vertical-rl;font-size:17px;font-weight:700;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;margin:2px 0}
.hsn .mid .s{font-size:11px;line-height:1.35}
.hsleg{font-size:11px;color:#6b5b45;margin-top:6px;line-height:1.5}
.hsb{background:linear-gradient(#2a1d14,#120c08);border-radius:10px;padding:12px 10px 10px;color:#fff;position:relative}
.hsb .lab{position:absolute;right:10px;top:12px;bottom:10px;width:54px;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.hsb .lab .dv{background:#fff;color:#111;writing-mode:vertical-rl;font-size:26px;font-weight:800;padding:10px 6px;border-radius:3px;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;margin:auto 0}
.hsb .lab .ew{background:#fff;color:#c0392b;font-weight:800;font-size:18px;padding:3px 6px;border-radius:3px}
.hsb .cols{display:flex;flex-direction:row-reverse;gap:5px;margin-right:62px;overflow-x:auto;padding-bottom:4px}
.hsb .col{flex:0 0 52px;display:flex;flex-direction:column;align-items:stretch;gap:3px}
.hsb .rec{background:#ddd;color:#111;text-align:center;font-weight:700;font-size:13px;border-radius:2px;padding:1px 0}
.hsb .rec.kk{background:#e74c3c;color:#fff}
.hsb .nm{background:#f2f2f2;color:#111;writing-mode:vertical-rl;font-weight:900;font-size:22px;height:132px;display:flex;align-items:center;justify-content:center;border-radius:2px;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;letter-spacing:1px;overflow:hidden;cursor:pointer}
.hsb .nm.l4{font-size:18px}.hsb .nm.l5{font-size:15px}
.hsb .nm.w{background:#f39c12}
.hsb .nm.me{box-shadow:0 0 0 3px #ffd700 inset}
.hsb .km{background:#fff;color:#111;writing-mode:vertical-rl;font-size:11.5px;font-weight:700;height:80px;display:flex;align-items:center;justify-content:center;border-radius:2px;line-height:1.15}
.hsb .km.fz{background:#555;color:#ddd}
.hsb .none{color:#bbb;font-size:13px;padding:30px 10px;margin-right:62px;text-align:center}
.hsdays{display:flex;gap:3px;flex-wrap:wrap;margin:4px 0 8px}
.hsdays b{width:28px;text-align:center;padding:3px 0;border:1px solid #cdbf9f;border-radius:4px;font-size:12px;background:#fff;color:#2b2118;cursor:pointer}
.hsdays b.on{background:#7a1f1f;color:#fff}
.hsdays b.no{color:#bbb;cursor:default}
.hsside{display:none!important}
@media (max-width:600px){
 .hsn{grid-template-columns:1fr}.hsn .mid{display:none}
 .hsn .row,.hsn .hd{grid-template-columns:26px 74px 32px 1fr}
 .hsn .c .on{font-size:9px}
 .hsside{display:flex!important}
 .hsn.sE .sd.w,.hsn.sW .sd.e{display:none}
 .hsb .col{flex-basis:44px}.hsb .nm{font-size:19px;height:118px}.hsb .lab{width:44px}.hsb .lab .dv{font-size:20px}.hsb .cols,.hsb .none{margin-right:50px}
}`;
document.head.insertAdjacentHTML('beforeend','<style>'+CSS+'</style>');
const DL=['初','2','3','4','5','6','7','8','9','10','11','12','13','14','千'];
function S(){UI.hs=UI.hs||{v:'board',d:0,day:0,side:'東'};return UI.hs;}
/* 場所中は G.B、千秋楽を取ったあと「場所を締める」までは G.lastB */
function src(){if(G&&G.phase==='basho'&&G.B&&G.B.rec)return G.B;if(G&&G.phase==='post'&&UI.fzEnd&&G.lastB&&G.lastB.rec)return {day:15,rec:G.lastB.rec};return null;}
const sh=n=>String(n||'').slice(0,2);
function rkV(r){const m=/^[東西](.*)$/.exec(r.rk||'');let s=m?m[1]:(r.rkS||'');s=s.replace(/^前頭筆頭/,'1').replace(/^前頭(\d+)/,'$1').replace(/^十両筆頭/,'1').replace(/^十両(\d+)/,'$1').replace(/^幕下(\d+)/,'幕$1').replace(/^三段目(\d+)/,'三$1').replace(/^序二段(\d+)/,'二$1').replace(/^序ノ口(\d+)/,'口$1');return s;}
function upTo(B,id,day){const c=B.rec[id];let w=0,l=0,a=0;if(!c)return {w,l,a};for(let i=0;i<day;i++){const x=c.res[i];if(!x)continue;if(x.r==='○'||x.r==='□')w++;else if(x.r==='●'||x.r==='■')l++;else if(x.r==='や')a++;}return {w,l,a};}
function sideOf(r){return r.side||(/^西/.test(r.rk||'')?'西':'東');}
function row(B,id){const r=G.R[id],c=B.rec[id];if(!r||!c)return '';const nb=c.nb||15;const half=Math.floor(nb/2)+1;const t=upTo(B,id,B.day);
 const mk=t.w>=half?'☆':(t.l+t.a)>=half?'★':'';
 return '<div class="row'+(r.h===ME()?' me':'')+'"><div class="rk">'+esc(rkV(r))+'</div><div class="nmc" onclick="showR('+id+')"><b>'+esc(r.n)+'</b><small>'+esc(G.heya[r.h]?G.heya[r.h].n:'')+' '+Math.floor(r.age||0)+'</small></div><div class="sc"><span class="'+(t.w>=half?'kk':'')+'">'+t.w+'</span><i>'+(mk||'－')+'</i><span>'+(t.l+t.a)+'</span></div><div class="ds">'+
  Array.from({length:15},(_,i)=>{const x=c.res[i];const td=i+1===B.day?' td':'';if(!x)return '<div class="c'+td+'"></div>';if(x.r==='や')return '<div class="c ky'+td+'"><span class="st">や</span></div>';
   const o=G.R[x.o];return '<div class="c'+td+'"><span class="st">'+x.r+'</span><span class="on">'+esc(o?sh(o.n):'')+'</span></div>';}).join('')+'</div></div>';}
function hd(lab){return '<div class="hd"><span>'+lab+'</span><span>四股名</span><span>勝敗</span><span class="dd">'+DL.map(x=>'<span>'+x+'</span>').join('')+'</span></div>';}
function top(B,d){const ids=divIds(d);if(!ids.length)return null;const yu=ids.find(id=>B.rec[id]&&B.rec[id].yu);if(yu!=null)return {id:yu,yu:1};
 const s=ids.slice().sort((a,b)=>upTo(B,b,B.day).w-upTo(B,a,B.day).w||upTo(B,a,B.day).l-upTo(B,b,B.day).l);return {id:s[0],yu:0};}
function news(B){const st=S();const d=st.d;
 if(d===9){const L=own().filter(r=>r.d>=2&&B.rec[r.id]).sort((a,b)=>a.pos-b.pos);
  return '<div class="hsn one"><div class="sd">'+hd('番付')+(L.length?L.map(r=>row(B,r.id)).join(''):'<p class="kaku mute" style="padding:8px">幕下以下の部屋の力士はいません。</p>')+'</div></div>';}
 const ids=divIds(d).slice().sort((a,b)=>G.R[a].pos-G.R[b].pos);
 const E=ids.filter(i=>sideOf(G.R[i])==='東'),W=ids.filter(i=>sideOf(G.R[i])!=='東');
 const T=top(B,d),T2=top(B,d?0:1);let mid='';
 if(T){const r=G.R[T.id],t=upTo(B,T.id,B.day);mid='<div class="mid"><div class="t">'+(T.yu?'優勝':'トップ')+'</div><div class="big">'+esc(r.n)+'</div><div class="s">'+t.w+'勝'+(t.l+t.a)+'敗<br>'+esc(r.rkS||'')+'</div>';
  if(T2){const q=G.R[T2.id],u=upTo(B,T2.id,B.day);mid+='<div class="t">'+(d?'幕内':'十両')+(T2.yu?' 優勝':' トップ')+'</div><div class="mn">'+esc(q.n)+'</div><div class="s">'+u.w+'勝'+(u.l+u.a)+'敗</div>';}
  mid+='<div class="t">'+(B.day?DL[B.day-1]+(B.day===15?'':'日目'):'初日前')+'</div><div class="s">'+(B.day?'終了':'')+'</div></div>';}
 const tl=T?'トップ '+esc(G.R[T.id].n)+' '+upTo(B,T.id,B.day).w+'勝'+(upTo(B,T.id,B.day).l+upTo(B,T.id,B.day).a)+'敗':'';
 return '<div class="hstab hsside"><b class="'+(st.side==='東'?'on':'')+'" onclick="hsSet(\'side\',\'東\')">東</b><b class="'+(st.side!=='東'?'on':'')+'" onclick="hsSet(\'side\',\'西\')">西</b><span class="hsnote">'+tl+'</span></div>'+
  '<div class="hsn '+(st.side==='東'?'sE':'sW')+'"><div class="sd e">'+hd('東')+E.map(id=>row(B,id)).join('')+'</div>'+mid+'<div class="sd w">'+hd('西')+W.map(id=>row(B,id)).join('')+'</div></div>';}
function board(B){const st=S();const d=st.d>1?0:st.d;const day=Math.min(B.day,Math.max(1,st.day||B.day));
 const ids=divIds(d).slice().sort((a,b)=>G.R[a].pos-G.R[b].pos);const seen={};const bo=[];
 ids.forEach(id=>{if(seen[id])return;const c=B.rec[id];const x=c&&c.res[day-1];if(!x||x.r==='や'||x.o==null)return;const o=x.o;seen[id]=seen[o]=1;const r=G.R[id],q=G.R[o];if(!q)return;
  let e=r,w=q;if(sideOf(r)===sideOf(q)){if(q.pos<r.pos){e=q;w=r;}}else if(sideOf(r)!=='東'){e=q;w=r;}
  const ex=B.rec[e.id].res[day-1];bo.push({e,w,ew:ex.r==='○'||ex.r==='□',k:ex.k,fu:ex.r==='□'||ex.r==='■',top:Math.min(r.pos,q.pos)});});
 bo.sort((a,b)=>b.top-a.top);
 const nm=(r,win)=>{const L=r.n.length;return '<div class="nm'+(win?' w':'')+(r.h===ME()?' me':'')+(L>=5?' l5':L>=4?' l4':'')+'" onclick="showR('+r.id+')">'+esc(r.n)+'</div>';};
 const rc=r=>{const t=upTo(B,r.id,day);const half=Math.floor((B.rec[r.id].nb||15)/2)+1;return '<div class="rec'+(t.w>=half?' kk':'')+'">'+t.w+'-'+(t.l+t.a)+'</div>';};
 const days='<div class="hsdays">'+DL.map((x,i)=>'<b class="'+(i+1===day?'on':i+1>B.day?'no':'')+'"'+(i+1<=B.day?' onclick="hsSet(\'day\','+(i+1)+')"':'')+'>'+x+'</b>').join('')+'</div>';
 return days+'<div class="hsb"><div class="lab"><span class="ew">西</span><span class="dv">'+DN[d]+'</span><span class="ew">東</span></div>'+(bo.length?'<div class="cols">'+
  bo.map(b=>'<div class="col">'+rc(b.w)+nm(b.w,!b.ew)+'<div class="km'+(b.fu?' fz':'')+'">'+esc(b.k||'')+'</div>'+nm(b.e,b.ew)+rc(b.e)+'</div>').join('')+'</div>':'<div class="none">この日の取組はありません。</div>')+'</div>';}
function inner(){const B=src();if(!B)return '';const st=S();
 if(st.v==='board'&&!B.day)st.v='news';
 let h='<div class="hstab hsbig"><b class="'+(st.v==='board'?'on':'')+'" onclick="hsSet(\'v\',\'board\')">取組板</b><b class="'+(st.v==='news'?'on':'')+'" onclick="hsSet(\'v\',\'news\')">星取表(新聞の形)</b></div>';
 h+='<div class="hstab"><b class="'+(st.d===0?'on':'')+'" onclick="hsSet(\'d\',0)">幕内</b><b class="'+(st.d===1?'on':'')+'" onclick="hsSet(\'d\',1)">十両</b>'+(st.v==='news'?'<b class="'+(st.d===9?'on':'')+'" onclick="hsSet(\'d\',9)">幕下以下(部屋の力士)</b>':'')+'</div>';
 if(st.v==='board'){if(st.d===9)st.d=0;h+=board(B)+'<div class="hsleg">右から取組の順(左端が結びの一番)。オレンジが勝った力士、数字はその日までの勝ち-負け(赤は勝ち越し)、金の枠は部屋の力士。日にちを押すとその日の板。幕内は横に動かすと結びまで見られます。</div>';}
 else h+=news(B)+'<div class="hsleg">○勝ち ●負け □不戦勝 ■不戦敗 や休場 ☆勝ち越し ★負け越し。星の下は相手の四股名の頭 2 文字。金色の行は部屋の力士、四股名を押すと力士の画面。</div>';
 return h;}
function panel(){const B=src();if(!B)return '';return '<div class="pn hsw" id="hsP"><h2>取組板・星取表<span class="sub">'+(B.day?(B.day===15?'千秋楽':B.day+'日目')+'まで':'初日前')+'</span></h2><div id="hsI">'+inner()+'</div></div>';}
window.hsSet=function(k,v){const st=S();st[k]=v;if(k==='d'&&v===9)st.v='news';const el=document.getElementById('hsI');if(el)el.innerHTML=inner();};
window.hsPanelHTML=panel;
const bh=bashoHTML;bashoHTML=function(){const h=bh.apply(this,arguments);try{const B=src();if(!B)return h;
  /* 日が進んだら、板は最新の日に戻す */
  const st=S();if(st._d!==B.day){st._d=B.day;st.day=B.day;}
  return h+panel();}catch(e){console.error(e);return h;}};
})();
</script>"""
rep('</body>\n</html>', JS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
