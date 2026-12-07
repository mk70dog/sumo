# v454 新弟子の小さな札に「入門の見込み」と情報(見本 mc_3。ダルマさん「見込みは変動する? 小さなカードに表示する」→ C →「見に行った回数など 表示しているとイイ情報も追加」→「3」)
# ・入門の見込み:手厚く勧誘したときの見込み(offerPv(p,1)、10% きざみ。くわしい画面と同じ)を棒と % で。先週からの増え減り(↑10・↓10・→)。
#   先週の値は scoutWeek(週の終わりに関心などが動く)の前に p.opL として覚える。初めて見る週は矢印なし。
# ・札:会いに行った回数(今週済)・親方が行った・取り合い(ほかに N 部屋/取り合いなし)・断られた回数・同郷の弟子あり・母校の先輩あり。
# ・下に:手厚く勧誘のお金と、いま勧誘できるか(断られたばかり・本場所中・宿舎がいっぱい)。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
rep("const APPV=453;", "const APPV=454;")
rep("const SAVE='sumoManager453',SAVE452", "const SAVE='sumoManager454',SAVE453='sumoManager453',SAVE452")
rep('[SAVE452,SAVE451,SAVE450', '[SAVE453,SAVE452,SAVE451,SAVE450')
rep("<title>It's a Sumo World v453", "<title>It's a Sumo World v454")
js=r"""<script>/* v454 新弟子の小さな札:入門の見込みと情報(見本 mc_3) */
(function(){
const pc=v=>Math.round(v*10)*10;
const sw0=scoutWeek;scoutWeek=function(){try{(G.pros||[]).forEach(p=>{p.opL=pc(offerPv(p,1));});}catch(e){}return sw0.apply(this,arguments);};
const col=v=>v>=50?'#d8b45a':v>=30?'#c9a24a':'#a0603a';
const chip=(t,c)=>'<span class="opc"'+(c?' style="border-color:'+c+';color:'+c+'"':'')+'>'+t+'</span>';
function canOffer(p){if(G.phase==='basho')return '本場所中は勧誘できない';if((p.ng||0)>=2)return 'もう勧誘できない(2 回断られた)';if(p.cool>G.wn)return 'あと '+(p.cool-G.wn)+' 週は勧誘できない';if(ownAll().length>=cap())return '宿舎がいっぱい(広げると勧誘できる)';return 'いつでも勧誘できる';}
function deco(){if(UI.view!=='scout')return;const used=new Set();
 document.querySelectorAll('#app .nr .bd').forEach(bd=>{if(bd.querySelector('.opw'))return;const nm=((bd.querySelector('.t b')||{}).textContent||'').trim();
  const p=(G.pros||[]).find(x=>x.n===nm&&!used.has(x.cid));if(!p)return;used.add(p.cid);
  const b=pc(offerPv(p,1));let ar='';if(p.opL!=null){const d=b-p.opL;ar=d>0?' <b class="opu">↑'+d+'</b>':d<0?' <b class="opd">↓'+(-d)+'</b>':' <span class="ops">→</span>';}
  const vc=prVc(p),riv=prosRiv(p),now=p.lastV===vWk();const same=!p.r.fr&&own().some(r=>r.home===p.r.home);const alm=p.sch&&alumni(ME(),p.sch);
  let h='<div class="opw"><div class="row"><span>入門の見込み</span><div class="ivb"><i style="width:'+b+'%;background:'+col(b)+'"></i></div><em>'+b+'%'+ar+'</em></div>'+
   '<div>'+chip('会いに行った '+vc+' 回'+(now?'・今週済':''))+(p.visOy?chip('親方 ✓','#d8b45a'):'')+(riv?chip('ほかに '+riv+' 部屋','#e8806a'):chip('取り合いなし','#6fbf73'))+((p.ng||0)?chip('断られ '+p.ng+'/2','#e8806a'):'')+(same?chip('同郷の弟子あり','#7fb0e0'):'')+(alm?chip('母校の先輩あり','#7fb0e0'):'')+'</div>'+
   '<div class="opn">手厚く勧誘 '+man(offerCost(p,1))+'・'+canOffer(p)+'</div></div>';
  const rows=[...bd.querySelectorAll(':scope > .row')];const last=rows[rows.length-1];if(last)last.insertAdjacentHTML('afterend',h);else bd.insertAdjacentHTML('beforeend',h);});}
const R0=render;render=function(){const x=R0.apply(this,arguments);try{deco();}catch(e){console.error(e);}return x;};
})();
</script><style>.opw{margin-top:2px}.opw .row em{white-space:nowrap}.opu{color:#6fbf73}.opd{color:#e8806a}.ops{color:#9c8f78}
.opc{display:inline-block;border:1px solid #6b5a33;color:#d9cfb8;border-radius:10px;padding:0 7px;margin:2px 3px 0 0;font-size:11px;line-height:1.6}
.opn{font-size:11px;color:#9c8f78;margin-top:3px}</style>"""
end='</body>\n</html>'
assert s.count(end)==1
s=s.replace(end,js+'\n'+end)
open(dst,'w',encoding='utf-8').write(s)
