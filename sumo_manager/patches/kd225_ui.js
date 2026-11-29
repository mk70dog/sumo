/* v222 力士の画面に「兄弟子・弟弟子」「付け人」の行 */
(function(){
function rel(r){if(!r||!isPH(r.h))return '';const L=[];inP(r.h,()=>{(me().kyo||[]).forEach(p=>{const a=G.R[p.a],b=G.R[p.b];if(!a||!b||a.ret||b.ret)return;
 if(p.a===r.id)L.push('弟弟子 <b>'+esc(b.n)+'</b>('+(p.k==='kz'?'絆:胸を出して伸ばす':'張り合い:2 人とも気力が上がる')+')');
 if(p.b===r.id)L.push('兄弟子 <b>'+esc(a.n)+'</b>('+(p.k==='kz'?'絆:胸を借りてよく伸びる':'張り合い:2 人とも気力が上がる')+')');});});
 if(r.tkS!=null&&r.d>1){const s=G.R[r.tkS];if(s&&!s.ret&&s.d<=1)L.push('付け人 <b>'+esc(s.n)+'</b> 関の付け人を '+(r.tkN||0)+' 週'+((r.tkN||0)>=24?'(絆)':''));}
 if(r.d<=1){const t=Object.values(G.R).filter(x=>!x.ret&&x.h===r.h&&x.tkS===r.id&&x.d>1).sort((a,b)=>(b.tkN||0)-(a.tkN||0));if(t.length)L.push('付け人 '+t.map(x=>'<b>'+esc(x.n)+'</b>('+(x.tkN||0)+' 週'+((x.tkN||0)>=24?'・絆':'')+')').join('・'));}
 return L.length?'<div class="kyor"><h3>部屋の中の人間関係</h3>'+L.map(x=>'<div>'+x+'</div>').join('')+'</div>':'';}
const st0=stHTML;stHTML=function(r){let a='';try{a=rel(r);}catch(e){console.error(e);}return st0.apply(this,arguments)+a;};
document.head.insertAdjacentHTML('beforeend','<style>.kyor{margin:8px 0;padding:8px 10px;border-left:3px solid var(--kin);background:rgba(201,162,74,.06)}.kyor h3{margin:0 0 4px;font-size:15px}.kyor div{font-size:14px;margin:2px 0}</style>');
})();
