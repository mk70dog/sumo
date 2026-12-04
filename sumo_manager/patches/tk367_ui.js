/* v364 親方の徳と弟子の心:画面(見本 tk1+tk2 の両方。ダルマさん「どちらもいい」)
 ・上の帯:評判の横に「徳」「心」の小さな目盛り(tk1)。
 ・部屋の画面のいちばん上:親方の天秤(tk2)。不満の大きい弟子と、あとで返ってくるかもしれないこと。
 ・出来事の選択肢:ボタンの中に、ことばの見通し(tk1)と 徳↑ 心↓(tk2)。数字は出さない。
 ・力士の札:不満 ●○○(tk2)。記録タブのいちばん上:親方の歩み。 */
(function(){
 const st=document.createElement('style');st.textContent=
 '.tkm{display:inline-flex;align-items:center;gap:4px;margin:0 4px;font-size:12px;vertical-align:middle;white-space:nowrap}.tkm b{font-weight:600}'+
 '.tkm .g{display:inline-block;width:34px;height:8px;border-radius:4px;background:#ffffff22;overflow:hidden}.tkm .g i{display:block;height:100%;background:#d8b35a}.tkm .g.h i{background:#7fb0d8}'+
 '.btn.sm.tkc{display:inline-flex;flex-direction:column;align-items:flex-start;text-align:left}.evh{display:block;font-size:11px;opacity:.78;margin-top:3px;font-weight:400;letter-spacing:0}'+
 '.tkar{font-size:11px;margin-left:6px;white-space:nowrap}.tkar .u{color:#e0a94a}.tkar .d{color:#7fb0d8}'+
 '.fu{display:inline-block;font-size:11px;padding:0 5px;border-radius:3px;border:1px solid #c0503c;color:#e07a62;margin-left:6px;white-space:nowrap}.fu.m{border-color:#a8873e;color:#d8b35a}'+
 '.tkp{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:center}.tkl{margin:6px 0 0;padding:0;list-style:none;font-size:13px}.tkl li{padding:5px 0;border-bottom:1px dashed #ffffff22}.tkl small{opacity:.7}'+
 '.ayu{list-style:none;margin:0;padding:0;font-size:13px}.ayu li{padding:6px 0;border-bottom:1px solid #ffffff18}.ayu .r{display:block;margin-top:2px;font-size:12px}.ayu .r.bad{color:#e07a62}.ayu .r.good{color:#8fc98f}.ayu .r.wait{opacity:.65}'+
 '@media (max-width:600px){.tkp{grid-template-columns:1fr}.tkp svg{margin:0 auto}}';
 document.head.appendChild(st);
 function scale(t,k){const a=cl((t-k)/100*28,-14,14);return '<svg viewBox="0 0 200 110" width="170"><g stroke="#d8b35a" stroke-width="2" fill="none"><line x1="100" y1="20" x2="100" y2="98"/><line x1="70" y1="100" x2="130" y2="100"/><g transform="rotate('+(-a)+' 100 22)"><line x1="30" y1="22" x2="170" y2="22"/><line x1="30" y1="22" x2="18" y2="58"/><line x1="30" y1="22" x2="42" y2="58"/><path d="M14 58 h32 a16 8 0 0 1 -32 0z" fill="#d8b35a33"/><line x1="170" y1="22" x2="158" y2="58"/><line x1="170" y1="22" x2="182" y2="58"/><path d="M154 58 h32 a16 8 0 0 1 -32 0z" fill="#7fb0d833" stroke="#7fb0d8"/><text x="30" y="88" fill="#d8b35a" stroke="none" font-size="13" text-anchor="middle">徳</text><text x="170" y="88" fill="#7fb0d8" stroke="none" font-size="13" text-anchor="middle">弟子の心</text></g></g></svg>';}
 function word(t,k){const d=t-k;if(d>15)return '外の顔を立てすぎています。弟子たちに不満が出始めています。';if(d<-15)return '弟子思いですが、後援者や一門の付き合いがおろそかになっています。';if(t<40&&k<40)return '外からも内からも、頼りなく見られています。';if(t>=60&&k>=60)return '外の信用も、弟子の心も、どちらもつかんでいます。';return '今のところ、つり合いは取れています。';}
 function panel(){tkInit();const t=Math.round(G.toku),k=tkHeart();
  const bad=own().filter(r=>(r.fu||0)>=40).sort((a,b)=>b.fu-a.fu).slice(0,3);
  const wait=G.ayu.filter(a=>G.kari.some(x=>x.lid&&x.lid===a.lk)).slice(0,4);
  let h='<div class="pn tkpan"><h2>親方の天秤<span class="sub">外の信用と、部屋の中の心</span></h2><div class="tkp"><div>'+scale(t,k)+'</div><div><div style="font-size:13px">徳(角界・後援者からの信用) <b>'+t+'</b></div><div style="font-size:13px">弟子の心(部屋の中で慕われている) <b>'+k+'</b></div><div class="mute" style="font-size:12px;margin-top:4px">'+word(t,k)+'</div></div></div>';
  if(bad.length)h+='<h3 style="margin-top:10px">不満をためている弟子</h3><ul class="tkl">'+bad.map(r=>'<li>'+esc(r.n)+(r.fuW?'<small>('+esc(r.fuW)+')</small>':'')+'</li>').join('')+'</ul>';
  if(wait.length)h+='<h3 style="margin-top:10px">あとで返ってくるかもしれないこと</h3><ul class="tkl">'+wait.map(a=>'<li>'+esc(a.t)+'<small>('+(G.bnum-a.b?G.bnum-a.b+' 場所前':'今場所')+')</small></li>').join('')+'</ul>';
  return h+'</div>';}
 function hint(e,i){const X=(TK_EVT[e.k]&&TK_EVT[e.k].x)||TKX[e.k];const x=X&&X[i];if(!x)return '';
  const ar=(x.ar||'').split(' ').filter(Boolean).map(s=>s==='どっちつかず'?'<span class="d">どっちつかず</span>':s.replace('↑','<span class="u">↑</span>').replace('↓','<span class="d">↓</span>').replace('±','<span class="d">±</span>')).join(' ');
  return (ar?'<span class="tkar">'+ar+'</span>':'')+(x.h?'<span class="evh">'+esc(x.h)+'</span>':'');}
 const RH=homeHTML;
 homeHTML=function(){let h=RH();try{tkInit();
   h=h.replace(/class="btn sm( ai)?" onclick="doEv\('(\w+)',(\d+)\)">([\s\S]*?)<\/button>/g,(m,ai,id,i,t)=>{const e=G.ev.find(x=>x.id===id);if(!e)return m;const hh=hint(e,+i);if(!hh)return m;return 'class="btn sm'+(ai||'')+' tkc" onclick="doEv(\''+id+'\','+i+')">'+t+hh+'</button>';});
   h=panel()+h;}catch(err){}return h;};
 const RC=cardHTML;
 cardHTML=function(r,p){let h=RC(r,p);try{const f=r.fu||0;if(f<35||r.h!==ME())return h;const n=f>=75?3:f>=55?2:1;
   return h.replace(/(<div class="rk">[^<]*)<\/div>/,'$1<span class="fu'+(n<2?' m':'')+'">不満 '+'●'.repeat(n)+'○'.repeat(3-n)+'</span></div>');}catch(err){return h;}};
 const RK=kirokuHTML;
 kirokuHTML=function(){let a='';try{tkInit();a=panel().replace('pn tkpan','pn');if(G.ayu.length){a+='<div class="pn"><h2>親方の歩み<span class="sub">大きな決断と、そのあと返ってきたこと</span></h2><ul class="ayu">'+G.ayu.slice(0,20).map(x=>'<li>'+bname(x.b)+':'+esc(x.t)+(x.r.length?x.r.map(y=>'<span class="r '+y.c+'">→ '+bname(y.b)+':'+esc(y.t)+'</span>').join(''):'<span class="r wait">→ まだ何も起きていない</span>')+'</li>').join('')+'</ul></div>';}}catch(err){}return a+RK();};
 const RR=render;
 render=function(){RR.apply(this,arguments);try{if(typeof G==='undefined'||!G||!G.heya)return;const tp=document.querySelector('.tkpan');const L=document.querySelector('.hm2l');if(tp&&L&&tp.parentNode!==L)L.insertBefore(tp,L.firstChild);const s=document.querySelector('.stat');if(!s||s.querySelector('.tkm'))return;tkInit();
   const el=[...s.children].find(x=>/評判/.test(x.textContent));const m=document.createElement('span');m.className='tkm';
   m.innerHTML='<b>徳</b><span class="g"><i style="width:'+Math.round(G.toku)+'%"></i></span><b>心</b><span class="g h"><i style="width:'+tkHeart()+'%"></i></span>';s.insertBefore(m,el?el.nextSibling:null);}catch(err){}};
})();
