(function(){
const css=`
.hsw{--ink:#2b2118;--pap:#f6efe0;--ln:#cdbf9f;font-family:inherit}
.hsw .hstab{display:flex;gap:6px;margin:4px 0 8px;flex-wrap:wrap}
.hsw .hstab b{padding:4px 12px;border:1px solid var(--ln);border-radius:14px;background:#fff;font-weight:600;font-size:13px}
.hsw .hstab b.on{background:#7a1f1f;color:#fff;border-color:#7a1f1f}
.hsn{display:grid;grid-template-columns:1fr 92px 1fr;gap:0;background:var(--pap);border:2px solid var(--ink);color:var(--ink)}
.hsn .sd{min-width:0}
.hsn .hd{display:grid;grid-template-columns:30px 82px 34px 1fr;border-bottom:2px solid var(--ink);font-size:11px;font-weight:700;background:#efe4cc}
.hsn .hd>span{padding:2px 3px}.hsn .hd .dd{padding:2px 0!important}.hsn .hd .dd span{padding:0}.hsside{display:none}
.hsn .dd{display:grid;grid-template-columns:repeat(15,1fr);text-align:center}
.hsn .row{display:grid;grid-template-columns:30px 82px 34px 1fr;border-bottom:1px solid var(--ln);min-height:58px}
.hsn .row.me{background:#fff4cf}
.hsn .rk{writing-mode:vertical-rl;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;border-right:1px solid var(--ln);letter-spacing:1px}
.hsn .nmc{padding:3px 4px;border-right:1px solid var(--ln);display:flex;flex-direction:column;justify-content:center}
.hsn .nmc b{font-size:16px;line-height:1.15;font-family:"Hiragino Mincho ProN","Yu Mincho",serif}
.hsn .nmc small{font-size:9.5px;color:#6b5b45;line-height:1.2}
.hsn .me .nmc b{color:#8a5a00}
.hsn .sc{display:flex;flex-direction:column;align-items:center;justify-content:center;border-right:1px solid var(--ln);font-weight:700;font-size:14px;line-height:1.1}
.hsn .sc i{font-style:normal;font-size:10px}
.hsn .sc .kk{color:#b8860b}.hsn .sc .mk{color:#333}
.hsn .ds{display:grid;grid-template-columns:repeat(15,1fr)}
.hsn .c{display:flex;flex-direction:column;align-items:center;border-right:1px dotted #d9ceb3;padding-top:2px;min-width:0}
.hsn .c .st{font-size:13px;line-height:1}
.hsn .c .on{writing-mode:vertical-rl;font-size:10px;line-height:1;margin-top:2px;letter-spacing:-.5px;font-family:"Hiragino Mincho ProN","Yu Mincho",serif}
.hsn .c.fu .st{font-size:12px}
.hsn .c.ky .st{font-size:11px;color:#7a1f1f}
.hsn .mid{border-left:2px solid var(--ink);border-right:2px solid var(--ink);display:flex;flex-direction:column;align-items:center;padding:6px 2px;text-align:center;background:#fbf6ea}
.hsn .mid .t{font-size:12px;font-weight:700;border:1px solid var(--ink);padding:1px 6px;margin:6px 0 2px}
.hsn .mid .big{writing-mode:vertical-rl;font-size:30px;font-weight:800;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;margin:4px 0;letter-spacing:4px}
.hsn .mid .s{font-size:11px;line-height:1.35}
.hsleg{font-size:11px;color:#6b5b45;margin-top:6px}
/* TV board */
.hsb{background:linear-gradient(#2a1d14,#120c08);border-radius:10px;padding:12px 10px 10px;color:#fff;position:relative}
.hsb .lab{position:absolute;right:10px;top:12px;bottom:10px;width:54px;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.hsb .lab .dv{background:#fff;color:#111;writing-mode:vertical-rl;font-size:26px;font-weight:800;padding:10px 6px;border-radius:3px;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;margin:auto 0}
.hsb .lab .ew{background:#fff;color:#c0392b;font-weight:800;font-size:18px;padding:3px 6px;border-radius:3px}
.hsb .cols{display:flex;flex-direction:row-reverse;gap:5px;margin-right:62px;overflow-x:auto;padding-bottom:4px}
.hsb .col{flex:0 0 52px;display:flex;flex-direction:column;align-items:stretch;gap:3px}
.hsb .rec{background:#ddd;color:#111;text-align:center;font-weight:700;font-size:13px;border-radius:2px;padding:1px 0}
.hsb .rec.kk{background:#e74c3c;color:#fff}
.hsb .nm{background:#f2f2f2;color:#111;writing-mode:vertical-rl;font-weight:900;font-size:22px;height:132px;display:flex;align-items:center;justify-content:center;border-radius:2px;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;letter-spacing:1px;overflow:hidden}
.hsb .nm.l4{font-size:18px}.hsb .nm.l5{font-size:15px}
.hsb .nm.w{background:#f39c12}
.hsb .nm.me{box-shadow:0 0 0 3px #ffd700 inset}
.hsb .km{background:#fff;color:#111;writing-mode:vertical-rl;font-size:11.5px;font-weight:700;height:80px;display:flex;align-items:center;justify-content:center;border-radius:2px;line-height:1.15}
.hsb .km.fz{background:#555;color:#ccc}
.hsdays{display:flex;gap:3px;flex-wrap:wrap;margin:4px 0 8px}
.hsdays b{width:28px;text-align:center;padding:3px 0;border:1px solid #cdbf9f;border-radius:4px;font-size:12px;background:#fff}
.hsdays b.on{background:#7a1f1f;color:#fff}
.hsdays b.no{color:#bbb}
@media (max-width:600px){
 .hsn{grid-template-columns:1fr}
 .hsn .mid{display:none}
 .hsside{display:flex}.hsn .sd.w{display:none}
 .hsn .row{grid-template-columns:26px 74px 32px 1fr}
 .hsn .hd{grid-template-columns:26px 74px 32px 1fr}
 .hsn .c .on{font-size:9px}
 .hsb .col{flex-basis:44px}.hsb .nm{font-size:19px;height:118px}.hsb .lab{width:44px}.hsb .lab .dv{font-size:20px}.hsb .cols{margin-right:50px}
}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const sh=n=>n.slice(0,2);
const rkV=r=>{const m=/^([東西])(.*)$/.exec(r.rk||'');let s=m?m[2]:r.rkS;s=s.replace(/前頭(\d+)/,'$1').replace(/十両(\d+)/,'$1');return s.replace('筆頭','1');};
function recUpTo(id,day){const c=G.B.rec[id];let w=0,l=0,a=0;for(let i=0;i<day;i++){const x=c.res[i];if(!x)continue;if(x.r==='○'||x.r==='□')w++;else if(x.r==='●'||x.r==='■')l++;else if(x.r==='や')a++;}return {w,l,a};}
window.hsNews=function(d,side){const B=G.B;const ids=divIds(d).slice().sort((a,b)=>G.R[a].pos-G.R[b].pos);
 const E=ids.filter(i=>G.R[i].side==='東'),W=ids.filter(i=>G.R[i].side!=='東');
 const half=8;
 const row=id=>{const r=G.R[id],c=B.rec[id];const t=recUpTo(id,B.day);const done=t.w+t.l+t.a>=15;
  const mk=t.w>=half?'☆':t.l>=half?'★':'';
  return '<div class="row'+(r.h===ME()?' me':'')+'"><div class="rk">'+esc(rkV(r))+'</div><div class="nmc"><b>'+esc(r.n)+'</b><small>'+esc(G.heya[r.h].n)+' '+Math.floor(r.age)+'</small></div><div class="sc"><span class="'+(t.w>=half?'kk':'')+'">'+t.w+'</span><i>'+(mk||'－')+'</i><span>'+(t.l+t.a)+'</span></div><div class="ds">'+
   Array.from({length:15},(_,i)=>{const x=c.res[i];if(!x)return '<div class="c"></div>';if(x.r==='や')return '<div class="c ky"><span class="st">や</span></div>';
    const o=G.R[x.o];return '<div class="c'+(x.r==='□'||x.r==='■'?' fu':'')+'"><span class="st">'+x.r+'</span><span class="on">'+esc(o?sh(o.n):'')+'</span></div>';}).join('')+'</div></div>';};
 const hd=lab=>'<div class="hd"><span>'+lab+'</span><span>四股名</span><span>勝敗</span><span class="dd">'+['初','2','3','4','5','6','7','8','9','10','11','12','13','14','千'].map(x=>'<span>'+x+'</span>').join('')+'</span></div>';
 const lead=ids.slice().sort((a,b)=>B.rec[b].w-B.rec[a].w||B.rec[a].l-B.rec[b].l)[0];const L=G.R[lead],lc=recUpTo(lead,B.day);
 const mid='<div class="mid"><div class="t">'+(B.day>=15?'優勝':'トップ')+'</div><div class="big">'+esc(L.n)+'</div><div class="s">'+lc.w+'勝'+lc.l+'敗<br>'+esc(L.rkS)+'</div><div class="t">'+B.day+'日目</div><div class="s">終了</div></div>';
 return '<div class="hsw"><div class="hstab"><b class="'+(d===0?'on':'')+'">幕内</b><b class="'+(d===1?'on':'')+'">十両</b><b>幕下以下(部屋の力士だけ)</b></div><div class="hstab hsside"><b class="on">東</b><b>西</b><span style="font-size:12px;color:#7a6a50;align-self:center">トップ '+esc(L.n)+' '+lc.w+'勝'+lc.l+'敗</span></div><div class="hsn"><div class="sd">'+hd('東')+E.map(row).join('')+'</div>'+mid+'<div class="sd w">'+hd('西')+W.map(row).join('')+'</div></div><div class="hsleg">○勝ち ●負け □不戦勝 ■不戦敗 や休場 ☆勝ち越し ★負け越し ・星の下は相手の四股名の頭 2 文字 ・金色の行は部屋の力士 ・四股名を押すと力士の画面</div></div>';};
window.hsBoard=function(d,day){const B=G.B;const ids=divIds(d).slice().sort((a,b)=>G.R[a].pos-G.R[b].pos);const seen={};const bo=[];
 ids.forEach(id=>{if(seen[id])return;const x=B.rec[id].res[day-1];if(!x||x.r==='や'||x.o==null)return;const o=x.o;seen[id]=seen[o]=1;const r=G.R[id],q=G.R[o];
  const e=r.side==='東'?r:q,w=e===r?q:r;const ex=B.rec[e.id].res[day-1];bo.push({e,w,ew:ex.r==='○'||ex.r==='□',k:ex.k,fu:ex.r==='□'||ex.r==='■',top:Math.min(r.pos,q.pos)});});
 bo.sort((a,b)=>b.top-a.top);
 const nm=(r,win)=>{const L=r.n.length;return '<div class="nm'+(win?' w':'')+(r.h===ME()?' me':'')+(L>=5?' l5':L>=4?' l4':'')+'">'+esc(r.n)+'</div>';};
 const rc=r=>{const t=recUpTo(r.id,day);return '<div class="rec'+(t.w>=8?' kk':'')+'">'+t.w+'-'+(t.l+t.a)+'</div>';};
 const days='<div class="hsdays">'+Array.from({length:15},(_,i)=>'<b class="'+(i+1===day?'on':i+1>B.day?'no':'')+'">'+(i===0?'初':i===14?'千':i+1)+'</b>').join('')+'</div>';
 return '<div class="hsw"><div class="hstab"><b class="'+(d===0?'on':'')+'">幕内</b><b class="'+(d===1?'on':'')+'">十両</b></div>'+days+'<div class="hsb"><div class="lab"><span class="ew">西</span><span class="dv">'+(d===0?'幕内':'十両')+'</span><span class="ew">東</span></div><div class="cols">'+
  bo.map(b=>'<div class="col">'+rc(b.w)+nm(b.w,!b.ew)+'<div class="km'+(b.fu?' fz':'')+'">'+esc(b.k)+'</div>'+nm(b.e,b.ew)+rc(b.e)+'</div>').join('')+'</div></div><div class="hsleg">右から取組順(結びの一番が左端)・オレンジが勝った力士・数字はその日までの勝ち-負け(赤は勝ち越し)・金の枠は部屋の力士・日にちを押すとその日の板</div></div>';};
})();
