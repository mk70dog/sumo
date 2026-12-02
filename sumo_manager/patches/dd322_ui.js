<script>/* v319 独立する親方の札に「詳細」(見本 dd4。ダルマさん「実施」)
 ・詳細の窓:タブ「親方」(絵・経歴・能力)と「内弟子の候補」(絵・体・入門・学校・最高位・ついて来る見込みと内訳)。
 ・親方の能力 dokSk:現役の最高位(rankQ)と親方になってからの年数から推定。名前から決まる乱れで、何度始めても同じ値。
   独立するとこの能力で部屋を始める。ふつうに始めたときの部屋付き親方(staffFromToshi)も同じ値にする。
 ・ついて来る見込み dokMik(推定):もと 30%・同じ大学 +25・同じ高校 +20・同郷 +15・引退後に入門 +10・引退から 5 年以内 +5・入門 3 年以内 +5・関取 −10・記事で内弟子 +45。親子 95%。15〜95%。 */
(function(){
const ryOf=x=>x&&x.ret?(+x.ret.slice(0,4)+(+x.ret.slice(5,7)-1)/12):2020;
const dyOf=n=>{const db=DEBUT[n];if(!db||!db[0])return null;const p=String(db[0]).split('-');return +p[0]+((+p[1]||1)-1)/12;};
window.dokMik=function(w,x){const L=[];let p=30;const add=(t,n)=>{L.push([t,n]);p+=n;};
 if(w.tg.includes('親子'))return {p:95,L:[['親子',0]]};
 if(w.tg.includes('内弟子(記事あり)'))add('内弟子と記事にある',45);
 w.tg.forEach(t=>{if(/^同じ.+大$/.test(t))add(t,25);});
 if(w.tg.includes('同じ高校'))add('同じ高校',20);
 w.tg.forEach(t=>{if(/^同郷/.test(t))add(t,15);});
 const dy=dyOf(w.n);
 if(w.tg.includes('引退後に入門')){add('引退後に入門',10);if(dy!=null&&dy-ryOf(x)<=5)add('引退から 5 年以内に入門',5);}
 if(dy!=null&&2026.87-dy<=3)add('入門 3 年以内',5);
 if(/^(幕内|十両|関脇|小結)/.test(w.rk))add('関取(元の部屋での立場がある)',-10);
 return {p:Math.max(15,Math.min(95,p)),L:L};};
const ws0=dokWs;
dokWs=function(x){if(x._ws&&x._ws2)return x._ws;const ws=ws0(x);ws.forEach(w=>{w.m=dokMik(w,x);w.p=w.m.p;w.sc=w.p>=80?3:w.p>=60?2:1;});ws.sort((a,b)=>b.p-a.p);x._ws2=1;return ws;};
dokGo=function(x,names){const L=dokWs(x).filter(w=>names.includes(w.n));const go=[],stay=[];
 L.forEach(w=>{(Math.random()<w.p/100?go:stay).push(w.n);});
 if(!go.length&&L.length){go.push(L[0].n);stay.splice(stay.indexOf(L[0].n),1);}return {go,stay};};
/* 独立の門出の場面(v142 の dpStart)も、新しい見込みを使う */
if(typeof dpStart==='function'){const dps0=dpStart;dpStart=function(x,names,oyT,rnd){const d=dps0(x,names,oyT,rnd);const ws=dokWs(x);d.L.forEach(w=>{const y=ws.find(z=>z.n===w.n);if(y)w.p=y.p;});return d;};
 dpBase=function(w,sb){return (w.p!=null?w.p/100:(w.sc>=3?.9:w.sc>=2?.8:.65))-(sb?.05:0);};}
/* 親方の能力(推定) */
window.dokSk=function(n){const t=TOSHI.find(t=>t[0]===n);if(!t)return null;let h=0;for(const c of n)h=(h*31+c.charCodeAt(0))>>>0;
 const rn=()=>{h=(h*1103515245+12345)>>>0;return (h>>>8)/16777216;};const nz=()=>(rn()+rn()+rn()-1.5)*2.4;
 const q=rankQ(t[5]);const yy=Math.max(0,2026.87-ryOf({ret:t[7]}));
 const sk={osh:q+nz(),yot:q+nz(),waz:q+nz(),tai:q-1+nz(),sei:9+Math.min(4,yy/5)+nz(),meki:8+Math.min(5,yy/4)+nz()};
 for(const k in sk)sk[k]=Math.round(Math.max(1,Math.min(20,sk[k])));return sk;};
const sft0=staffFromToshi;
staffFromToshi=function(t,k){const s=sft0(t,k);const sk=t&&dokSk(t.n);if(sk)s.sk=Object.assign({},sk);return s;};
const ngd0=newGameDok;
newGameDok=function(en,wsN,oyT){ngd0(en,wsN,oyT);const sk=dokSk(en);if(sk&&G&&G.heya&&G.heya[0])G.heya[0].oy=Object.assign({},sk);};
/* 独立の窓:取り口は能力のいちばん高いものを始めに選ぶ。候補に見込みを出す */
const ds0=dokSheet;
dokSheet=function(n){ds0(n);const x=dokList().find(y=>y.n===n);if(!x)return;const sk=dokSk(n);
 const sel=$('#r_t');if(sel&&sk){const b=[['押',sk.osh],['四',sk.yot],['技',sk.waz]].sort((a,b)=>b[1]-a[1])[0][0];sel.value=b;}
 const ws=dokWs(x);document.querySelectorAll('.dkw .dkc').forEach(l=>{const i=l.querySelector('input');const w=i&&ws.find(y=>y.n===i.value);if(w)l.insertAdjacentHTML('beforeend','<em class="dktg dkp">見込み '+w.p+'%</em>');});
 const p=[...document.querySelectorAll('#hsheet .in p.kaku')].find(e=>/札の多い力士ほど/.test(e.textContent));
 if(p)p.innerHTML=p.innerHTML.replace('札の多い力士ほど、ついて来てくれる見込みが高くなります','「見込み」は推定で、内訳は「詳細」で見られます');
 const h2=$('#hsheet .in h2');if(h2&&!h2.querySelector('.ddx'))h2.insertAdjacentHTML('beforeend','<button class="x ddx" onclick="dokDet(\''+n+'\',0)">詳細</button>');};
/* 詳細の窓 */
const yrs=s=>{if(!s)return '';return Math.floor(2026.87-ryOf({ret:s}))+' 年';};
const face=(n,f,rk)=>{if(typeof PIMG!=='undefined'&&PIMG[n])return PIMG[n];if(typeof FACE2==='undefined')return '';let h=0;for(const c of n)h=(h*31+c.charCodeAt(0))>>>0;
 const home=f[2]||'',w=+f[6]||140;if(!/[都道府県]$/.test(home)){const k=typeof frReg==='function'?frReg({home:home}):'mn';const L=FACE2.fr[k]||FACE2.fr.mn;return L[h%L.length];}
 if(/^[YOSK]$/.test(f[0])||/^(幕内|十両)/.test(rk||''))return FACE2.sk[h%FACE2.sk.length];const L=FACE2.cm[w<120?0:w<150?1:2];return L[h%L.length];};
window.dokDet=function(n,tab){const x=dokList().find(y=>y.n===n);if(!x)return;UI.ddt=tab;const T=(typeof KEIT!=='undefined'&&KEIT[x.sh])||[];
 const oimg=(typeof PIMGO!=='undefined'&&PIMGO[x.sh])||'';const cut=s=>(s||'').replace(/[(（].*$/,'');const fam=(T[6]||'').split(';').filter(s=>s);
 const ph=s=>s?'<img src="'+s+'" alt="">':'<div class="ph"></div>';const sk=dokSk(n)||{};
 const oyDL='<dl><dt>年寄名</dt><dd>'+esc(x.n)+'(元'+esc(x.sh)+')</dd><dt>現役の最高位</dt><dd>'+esc(x.top)+'</dd><dt>引退</dt><dd>'+esc(x.ret||'—')+(x.ret?'(引退して '+yrs(x.ret)+')':'')+'</dd><dt>年齢</dt><dd>'+x.age+' 歳(定年 65 歳まで あと '+(65-x.age)+' 年)</dd><dt>出身</dt><dd>'+esc(T[0]||x.home||'—')+'</dd><dt>学校</dt><dd>'+esc([cut(T[2]),cut(T[3])].filter(s=>s).join('→')||'分かっていません')+'</dd><dt>いま</dt><dd>'+esc(x.par)+'部屋の部屋付き親方('+esc(ICR[x.ic])+'一門)</dd>'+(fam.length?'<dt>家族</dt><dd>'+esc(fam.join('・'))+'</dd>':'')+'<dt>部屋を興す条件</dt><dd>'+(/^(横綱|大関)/.test(x.top)?'満たしている(横綱・大関)':'三役 25 場所以上か幕内 60 場所以上が必要')+'</dd></dl>';
 const skH='<div class="ddsh">親方の能力 <small>(1〜20・推定。14 以上で得意、17 以上で名人)</small></div><div class="ddsk">'+
  ['osh','yot','waz','tai','sei','meki'].map(k=>'<span>'+TOKN[k]+'</span><div class="ddbar"><i style="width:'+(sk[k]||0)*5+'%"></i></div><span>'+(sk[k]||'—')+(sk[k]>=17?' <span class="tokt tm">名人</span>':sk[k]>=14?' <span class="tokt">得意</span>':'')+'</span>').join('')+'</div>'+
  '<p class="kaku mute ddn">現役の最高位と、親方になってからの年数から推定した値です(親方ごとに決まっていて、始めるたびに変わりません)。独立すると、この能力で部屋を始めます。</p>';
 const ws=dokWs(x);
 const cH=ws.map(w=>{const l=REALB.find(s=>s.split('|')[1]===w.n)||'';const f=l.split('|');const k=(typeof KEI!=='undefined'&&KEI[w.n])||[];const db=DEBUT[w.n]||[];const rp=(typeof RPROF!=='undefined'&&RPROF[w.n])||[];const sch=cut(k[3]||k[2]||'');
  return '<div class="ddc">'+ph(face(w.n,f,w.rk))+'<div class="b"><b>'+esc(w.n)+'</b> <span class="mute">'+esc((rp[1]||'').split(' ')[0])+'</span><br>'+w.rk+'・'+w.age+' 歳'+(f[5]?'・'+f[5]+'cm '+f[6]+'kg':'')+(f[2]?'・'+esc(f[2]):'')+'<br>入門 '+esc(db[0]||'—')+(sch?'・'+esc(sch):'')+(db[1]?'・最高位 '+esc(db[1]):'')+
   '<div class="ddp"><span>ついて来る見込み <b>'+w.p+'%</b></span><div class="ddbar"><i style="width:'+w.p+'%"></i></div></div><div class="mute ddw">内訳:'+(w.m.L.length===1&&w.m.L[0][0]==='親子'?'親子 95%':'もと 30'+w.m.L.map(a=>'・'+esc(a[0])+(a[1]>0?' +'+a[1]:' '+a[1])).join(''))+'</div></div></div>';}).join('');
 $('#hsheet .in').innerHTML='<h2>'+esc(x.n)+' 親方 '+hIc(x)+'<button class="x" onclick="heyaClose()">閉じる</button></h2><div class="ddtabs"><button class="'+(tab===0?'on':'')+'" onclick="dokDet(\''+n+'\',0)">親方</button><button class="'+(tab===1?'on':'')+'" onclick="dokDet(\''+n+'\',1)">内弟子の候補 '+ws.length+' 人</button></div>'+
  (tab===0?'<div class="ddo">'+ph(oimg)+'<div style="flex:1;min-width:0">'+oyDL+skH+'</div></div>':cH+'<p class="kaku mute ddn">内弟子かどうかはほとんど公表されていないので、つながりから推定した候補です。見込みは推定(もと 30%・同じ大学 +25・同じ高校 +20・同郷 +15・引退後に入門 +10・引退から 5 年以内 +5・入門 3 年以内 +5・関取 −10。親子 95%。15〜95% におさめる)。</p>')+
  '<div class="btns" style="margin-top:10px"><button class="btn main" onclick="dokSheet(\''+n+'\')">この親方で独立する(内弟子を選ぶ)</button><button class="btn" onclick="heyaClose()">閉じる</button></div>';
 const inn=$('#hsheet .in');inn.scrollTop=0;$('#hsheet').classList.add('on');$('#hcover').classList.add('on');document.body.classList.add('hs-open');};
})();
</script><style>
.hcard.dd{position:relative;padding-bottom:46px}.hcard.dd .ddb{position:absolute;right:10px;bottom:8px;background:transparent;border:1px solid #c9a24a;color:#e0b44a;border-radius:4px;padding:4px 14px;font:14px var(--kaku);cursor:pointer}
.ddtabs{display:flex;gap:6px;margin:10px 0 8px}.ddtabs button{flex:1;padding:7px;border:1px solid #c9a24a;background:transparent;color:#e0b44a;border-radius:4px;font:15px var(--kaku)}.ddtabs button.on{background:#c9a24a;color:#1d1a16;font-weight:bold}
.ddo{display:flex;gap:14px;align-items:flex-start}.ddo>img,.ddo>.ph{width:120px;height:170px;object-fit:cover;object-position:top;border:1px solid #c9a24a;border-radius:4px;flex:none;background:#3a332a}#hsheet .ddo dl{margin:0}
.ddsh{margin:10px 0 2px;font:bold 16px var(--min)}.ddsh small{font:12px var(--kaku);opacity:.7}.ddsk{display:grid;grid-template-columns:auto 1fr auto;gap:4px 10px;align-items:center;font:14px var(--kaku)}.ddsk .ddbar{height:10px}
.ddn{font-size:12px;margin:6px 0 0}
.ddc{display:flex;gap:10px;border:1px solid #6b5a33;border-radius:6px;padding:8px;margin:6px 0;background:rgba(255,255,255,.05)}.ddc>img,.ddc>.ph{width:64px;height:80px;object-fit:cover;object-position:top;border-radius:4px;flex:none;background:#3a332a}.ddc .b{flex:1;min-width:0;font:13px/1.55 var(--kaku)}.ddc .b>b{font:bold 17px var(--min)}
.ddp{display:flex;align-items:center;gap:8px;margin-top:2px}.ddp span{white-space:nowrap}.ddp b{font-size:15px;color:#e0b44a}.ddp .ddbar{flex:1}.ddw{font-size:12px}
.ddbar{height:8px;background:#3a332a;border-radius:4px;overflow:hidden}.ddbar i{display:block;height:100%;background:#b8862e}
.dkp{color:#b8862e;font-weight:bold}
@media(max-width:600px){.ddo{flex-direction:column}.ddo>img,.ddo>.ph{width:130px;height:184px}}
</style>
