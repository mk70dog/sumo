/* 力士タブの見本(A 錦絵札 / B 名鑑 / C 立ち札)。今の札を読んで並べ替えるだけ */
window.rkSample=function(V){
 const css={
 A:`.rgw .cards{display:grid!important;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
 .rgw .card.xa{display:flex;flex-direction:column;padding:0;background:linear-gradient(180deg,#1b1712,#0f0d0a);border:1px solid #c9a24a;box-shadow:inset 0 0 0 3px #0f0d0a,inset 0 0 0 4px #c9a24a55,0 6px 16px #000a;border-radius:6px;overflow:hidden;cursor:pointer}
 .xa .hd{background:linear-gradient(90deg,rgb(18,32,58),rgb(28,48,84));color:#f6d77a;font:700 13px var(--min,serif);letter-spacing:.12em;padding:6px 12px;display:flex;justify-content:space-between;border-bottom:1px solid #c9a24a}
 .xa .hd small{color:#c8d3ea;letter-spacing:0;font-weight:400}
 .xa .bd{display:flex;gap:10px;padding:10px 12px 8px}
 .xa .pic{flex:0 0 84px;height:170px;border:2px solid #c9a24a;border-radius:3px;background:#2a241c center top/cover no-repeat;box-shadow:0 3px 8px #0008}
 .xa .rt{flex:1;min-width:0}
 .xa .nm{font-family:Dela,sans-serif;font-size:26px;color:#f3e7c9;line-height:1.1;text-shadow:0 2px 0 #000;white-space:nowrap}
 .xa .pf{font-size:11.5px;color:#b9ad93;margin:3px 0 4px}
 .xa .cm{font-size:11.5px;color:#e6c46a;margin-bottom:6px;line-height:1.4}.xa .cm *{background:none!important;padding:0!important}
 .xa .sts{display:grid!important;grid-template-columns:30px 1fr 40px;gap:3px 6px;align-items:center;font-size:11px;color:#b9ad93}
 .xa .sts .bar,.xa .sts .gg{height:5px!important;background:#2c271f!important;border-radius:3px}
 .xa .ft{border-top:1px dashed #c9a24a44;margin:0 12px;padding:5px 0 8px;font-size:11.5px;color:#9b8f77;display:flex;justify-content:space-between}
 .xa .ft b{color:#e9dcc0;font-weight:700}`,
 B:`.rgw .cards{display:flex!important;flex-direction:column;gap:0}
 .rgw .card.xb{display:grid;grid-template-columns:62px 150px 1fr 300px 90px;align-items:center;gap:14px;padding:10px 14px;background:linear-gradient(90deg,#16130f,#110f0c);border:0;border-bottom:1px solid #c9a24a33;border-radius:0;cursor:pointer;position:relative}
 .rgw .card.xb:first-child{border-top:1px solid #c9a24a66}.rgw .card.xb:hover{background:#1d1912}
 .rgw .card.xb:before{content:"";position:absolute;left:0;top:8px;bottom:8px;width:3px;background:#3f6fb8;border-radius:2px}
 .xb .pic{width:56px;height:56px;border-radius:50%;border:2px solid #c9a24a;background:#2a241c center 8%/180% no-repeat;box-shadow:0 0 0 3px #0f0d0a}
 .xb .id .rk{display:inline-block;background:rgb(18,32,58);color:#f6d77a;border:1px solid #3f6fb8;border-radius:3px;font-size:11.5px;padding:1px 8px;letter-spacing:.06em}
 .xb .id .nm{font-family:Dela,sans-serif;font-size:24px;color:#f3e7c9;line-height:1.25;white-space:nowrap}
 .xb .mid{font-size:12px;color:#b9ad93;min-width:0}.xb .mid .cm{color:#e6c46a;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 .xb .sts{display:grid!important;grid-template-columns:repeat(5,1fr);grid-auto-flow:column;grid-template-rows:auto auto auto;gap:2px 8px;font-size:10.5px;color:#9b8f77;text-align:center}
 .xb .sts>span:nth-child(3n+3){color:#f3e7c9;font-size:13px;font-weight:700}
 .xb .sts .bar,.xb .sts .gg{height:4px!important;background:#2c271f!important;border-radius:2px}
 .xb .ft{text-align:right;font-size:11px;color:#9b8f77}.xb .ft b{display:block;font-size:16px;color:#e9dcc0}
 @media(max-width:760px){.rgw .card.xb{grid-template-columns:52px 1fr;gap:8px 12px}.xb .pic{width:48px;height:48px}.xb .mid,.xb .ft{grid-column:2}.xb .sts{grid-column:1/-1}.xb .ft{text-align:left}.xb .ft b{display:inline;margin-left:6px;font-size:13px}}`,
 C:`.rgw .cards{display:grid!important;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
 .rgw .card.xc{padding:0;display:flex;flex-direction:column;background:#100e0b;border:1px solid #c9a24a99;border-radius:8px;overflow:hidden;cursor:pointer;box-shadow:0 8px 20px #000b}
 .xc .pic{height:250px;background:#2a241c center 12%/cover no-repeat;position:relative}
 .xc .pic:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,#100e0bdd 82%,#100e0b)}
 .xc .ov{position:absolute;left:10px;right:10px;bottom:8px;z-index:1}
 .xc .ov .rk{display:inline-block;background:rgb(18,32,58);color:#f6d77a;border:1px solid #3f6fb8;border-radius:3px;font-size:11px;padding:1px 7px;letter-spacing:.06em}
 .xc .ov .nm{font-family:Dela,sans-serif;font-size:28px;color:#f6d77a;line-height:1.15;text-shadow:0 2px 6px #000,0 0 1px #000;white-space:nowrap}
 .xc .seal{display:flex;gap:6px;padding:8px 10px 2px}
 .xc .seal div{flex:1;text-align:center;border:1px solid #c9a24a66;border-radius:5px;padding:3px 0;font-size:10px;color:#9b8f77}
 .xc .seal b{display:block;font:700 15px var(--min,serif);color:#f3e7c9}
 .xc .pf{font-size:11px;color:#b9ad93;padding:4px 10px 0}
 .xc .sts{display:grid!important;grid-template-columns:28px 1fr 26px;gap:3px 6px;align-items:center;font-size:10.5px;color:#9b8f77;padding:6px 10px}
 .xc .sts>span:nth-child(-n+6),.xc .sts>div:nth-child(-n+6){display:none!important}
 .xc .sts .gg{height:4px!important;background:#2c271f!important;border-radius:2px}
 @media(max-width:500px){.rgw .cards{grid-template-columns:1fr 1fr!important;gap:8px}.xc .pic{height:200px}.xc .ov .nm{font-size:21px}.xc .seal b{font-size:13px}.xc .sts{grid-template-columns:24px 1fr 20px}}
 .xc .ft{margin-top:auto;border-top:1px solid #c9a24a33;padding:5px 10px 7px;font-size:11px;color:#9b8f77}.xc .ft b{color:#e9dcc0}`};
 let st=document.getElementById('rks');if(!st){st=document.createElement('style');st.id='rks';document.head.appendChild(st);}st.textContent=css[V];
 document.querySelectorAll('details.kacc').forEach((d,i)=>{if(i<3)d.open=true;});
 document.querySelectorAll('.rgw .card[onclick^="showR("]').forEach(c=>{
  const id=+c.getAttribute('onclick').match(/\d+/)[0];const r=G.R[id];if(!r)return;
  const q=s=>c.querySelector(s);const inf=[...q('.info').children];
  const rk=(q('.rk')||{}).textContent||'';const pf=(inf[1]||{}).textContent||'';const ty=(inf[2]||{}).textContent||'';
  const cm=(q('.kcm')||{}).textContent||'';const sts=q('.sts');const last=((q('.mute')||{}).textContent||'').replace('前場所','').trim();
  const fb=(typeof piOfR==='function'&&piOfR(r))||'';const face=((q('.rkf')||{}).style||{}).backgroundImage||'';
  const big=fb?'url("'+fb+'")':face;const sg=[...sts.children].map(x=>x.textContent);const gr=sg[2]||'',so=sg[5]||'';
  let h='';
  if(V==='A')h='<div class="hd"><span>'+rk+'</span><small>'+esc(G.heya[r.h].n)+'部屋</small></div><div class="bd"><div class="pic" style=\'background-image:'+big+'\'></div><div class="rt"><div class="nm">'+esc(r.n)+'</div><div class="pf">'+pf+'・'+ty+'</div><div class="cm">'+cm+'</div>'+sts.outerHTML+'</div></div><div class="ft"><span>前場所</span><b>'+last+'</b></div>';
  if(V==='B')h='<div class="pic" style=\'background-image:'+(face||big)+'\'></div><div class="id"><span class="rk">'+rk+'</span><div class="nm">'+esc(r.n)+'</div></div><div class="mid">'+pf+'・'+ty+'<div class="cm">'+cm+'</div></div>'+sts.outerHTML+'<div class="ft">前場所<b>'+last+'</b></div>';
  if(V==='C')h='<div class="pic" style=\'background-image:'+big+'\'><div class="ov"><span class="rk">'+rk+'</span><div class="nm">'+esc(r.n)+'</div></div></div><div class="seal"><div>総合<b>'+gr+'</b></div><div>素質<b>'+so+'</b></div></div><div class="pf">'+pf+'・'+ty+'</div>'+sts.outerHTML+'<div class="ft">前場所 <b>'+last+'</b></div>';
  c.className='card x'+V.toLowerCase();c.innerHTML=h;});
};
