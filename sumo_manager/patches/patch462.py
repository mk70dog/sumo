# v459 番付表を「本物の形の 1 枚」でも見られるように(見本 A_potta。ダルマさん「A ポッタワン」→「実施」)
# ・番付の画面に「段ごと / 1 枚(本物の形)」の切り替え。段ごとのタブはそのまま残す。選んだ方は端末に覚える。
# ・1 枚:5 段(幕内/十両+幕下/三段目/序二段の上/序二段の下+序ノ口)、真ん中に蒙御免・場所・会場・千穐萬歳大々叶・日本相撲協会。
#   上の段ほど字を大きく。名前は段の高さいっぱいに縦に伸ばす。「大きく」で横 2400px に広げてスクロール。
# ・字は Potta One(SIL Open Font License)。番付に出る字だけ(約 580 字)を埋め込み(約 180KB)。ない字は明朝で出る。
# ・フルネーム:実在の力士は公開されている四股名の下の名前(RPROF と GNX。出典は引き継ぎ資料)。データのない実在力士は四股名だけ。
#   ゲームで生まれた力士は、和名なら本人(架空)の名、外国出身などは名前の候補から決まった 1 つ。
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: raise SystemExit(f'count {c}!={n}: {a[:60]}')
    s=s.replace(a,b)
B64=open('/tmp/pf/bz.b64').read().strip()
rep("const APPV=458;", "const APPV=459;")
rep("const SAVE='sumoManager458',SAVE457", "const SAVE='sumoManager459',SAVE458='sumoManager458',SAVE457")
rep('[SAVE457,SAVE456,SAVE455', '[SAVE458,SAVE457,SAVE456,SAVE455')
rep("<title>It's a Sumo World v458", "<title>It's a Sumo World v459")
# 段ごとの表にも下の名前
rep("""<span class="bznm" style="font-size:'+fs+'px">'+esc(r.n)+'</span>'+""","""<span class="bznm style="font-size:'+fs+'px">'+esc(r.n)+'</span>'+(window.bzGN&&bzGN(r)?'<span class="bznm bzgn" style="font-size:'+Math.max(7,Math.round(fs*.6))+'px">'+esc(bzGN(r))+'</span>':'')+""")
JS=r"""<style>@font-face{font-family:'PottaBZ';src:url(data:font/woff2;base64,""" + B64 + r""") format('woff2');font-display:swap}</style>
<script>/* v459 番付表 1 枚(本物の形)・フルネーム・相撲字ふう(Potta One) */
(function(){
/* 実在力士の四股名の下の名前(RPROF にないもの)。出典は引き継ぎ v230 */
const GNX={"尊富士":"弥輝也","風賢央":"厳太","大青山":"大介","一意":"虎風","湘南乃海":"桃太郎","佐田の海":"貴士","玉正鳳":"萬平","竜電":"剛至","輝":"大士","炎鵬":"晃"};
const GNP=['大輝','翔太','拓海','大和','颯太','悠斗','陽翔','健太','隼人','勇気','翼','誠','剛','力','大地','海斗','龍之介','航','一郎','健二','勝','豪','光','太郎','大介','健一','和也','直樹','雄大','勇人','剛史','哲也','秀樹','浩二','智也','大樹','翔','亮','隆','武','守','実','正人','康平','拓也','優斗','将太','竜也','慎太郎','栄治','一輝','大翔','晴樹'];
window.bzGN=function(r){if(!r)return '';const p=(typeof RPROF!=='undefined'&&RPROF[r.n]&&RPROF[r.n][0])||GNX[r.n];if(p&&(r.real===1||r.real===true))return p;
 if(r.real===1||r.real===true)return '';
 if(typeof r.real==='string'&&r.real.indexOf(' ')>0)return r.real.split(' ')[1];
 return GNP[((r.id|0)*7919+13)%GNP.length];};
const RK=r=>String(r.rkS||r.rk||'').replace(/^[東西]/,'').replace(/[0-9]+$/,'');
const NUM=r=>parseInt(String(r.rkS||r.rk||'').replace(/\D/g,''))||1;
const sideOf=r=>/^西/.test(r.rk||r.rkS||'')?'w':'e';
function home(r){let h=String(r.home||'');if(r.fr&&!/[県府都道]$/.test(h))return h;return h.replace(/(都|府|県)$/,'');}
/* 字の大きさの倍率(本物の写真から。推定) */
const MUL=r=>r.d===0?({横綱:2.3,大関:2.0,関脇:1.7,小結:1.5}[RK(r)]||(1.15-0.02*NUM(r))):r.d===1?1.35:1;
const DIVN=['幕内','十両','幕下','三段目','序二段','序ノ口'];
function fitS(cls,txt,fs,H){const n=[...txt].length||1;fs=Math.max(1.5,Math.min(fs,H/(n*.45)));let sc=H/(n*fs),ls=0;if(sc>3){ls=(H/3-n*fs)/n;sc=3;}
 return '<span class="'+cls+'" style="height:'+H.toFixed(1)+'px"><i style="font-size:'+fs.toFixed(2)+'px;letter-spacing:'+ls.toFixed(2)+'px;transform:scaleY('+sc.toFixed(3)+')">'+esc(txt)+'</i></span>';}
function col(r,prev,b,A){const m=MUL(r);const w=b*m;const fs=w*.95;const t=RK(r);
 const k=(t==='前頭')?'前頭':(prev&&RK(prev)===t?'同':(['横綱','大関','関脇','小結'].includes(t)?t:DIVN[r.d]));
 const g=bzGN(r);let nm;if(!g)nm=fitS('n',r.n,fs,A[2]);else{const a=A[2]*([...r.n].length/([...r.n].length+[...g].length*.6));nm=fitS('n',r.n,fs,a)+fitS('g',g,fs*.62,A[2]-a);}
 return '<div class="rc'+(r.h===ME()?' me':'')+'" style="width:'+w.toFixed(2)+'px" onclick="showR('+r.id+')">'+fitS('k',k,fs*.7,A[0])+fitS('h',home(r)||'　',fs*.5,A[1])+nm+'</div>';}
window.bzOne=function(v){UI.bzOne=v;try{localStorage.setItem('sumoBzOne',String(v));}catch(e){}render();};
window.bzBig=function(){UI.bzBig=!UI.bzBig;render();setTimeout(()=>{const w=document.querySelector('.bz3w');if(w)w.scrollLeft=w.scrollWidth;},30);};
const TG=()=>'<div class="bztg"><button class="'+(UI.bzOne?'':'on')+'" onclick="bzOne(0)">段ごと</button><button class="'+(UI.bzOne?'on':'')+'" onclick="bzOne(1)">1 枚(本物の形)</button></div>'+(UI.bzOne?' <button class="bzbig" onclick="bzBig()">'+(UI.bzBig?'画面に合わせる':'大きく')+'</button>':'');
const BZ0=window.banzukeHTML;
window.banzukeHTML=function(){if(UI.bzOne==null){let v=null;try{v=localStorage.getItem('sumoBzOne');}catch(e){}UI.bzOne=v==null?1:+v;}if(!UI.bzOne){return BZ0.apply(this,arguments).replace('</h2>','</h2>'+TG());}
 const W=Math.min(window.innerWidth,1180);const SW=UI.bzBig?2400:Math.max(320,W-40);const MID=Math.round(SW*.08);const half=(SW-MID-30)/2;
 const L=d=>divIds(d);const k4=Math.min(L(4).length,Math.ceil((L(4).length+L(5).length)/4)*2);
 const T=[L(0),L(1).concat(L(2)),L(3),L(4).slice(0,k4),L(4).slice(k4).concat(L(5))];
 const tiers=T.map(ids=>{const A=ids.map(i=>G.R[i]).filter(Boolean);const E=A.filter(r=>sideOf(r)==='e'),Wv=A.filter(r=>sideOf(r)==='w');
  const wt=X=>X.reduce((t,r)=>t+MUL(r),0);const b=half/Math.max(wt(E),wt(Wv),1);
  const H=b*20;const A3=[H*.14,H*.22,H*.64];
  const row=X=>X.map((r,i)=>col(r,X[i-1],b,A3)).join('');return {H:H+12,e:row(E),w:row(Wv)};});
 const side=s=>'<div class="hf '+s+'">'+tiers.map(x=>'<div class="tr" style="height:'+x.H.toFixed(1)+'px">'+x[s]+'</div>').join('')+'</div>';
 const b=bname(G.bnum);const sm=Math.max(7,MID*.22);
 /* 会場:初・夏・秋=両国国技館、春=エディオンアリーナ大阪、名古屋=IGアリーナ(2025 年から)、九州=福岡国際センター */
 const mid='<div class="md" style="width:'+MID+'px"><b style="font-size:'+Math.round(MID*.78)+'px">蒙御免</b><small style="font-size:'+sm+'px">'+esc(b)+'</small><small style="font-size:'+sm+'px">'+(['両国国技館','エディオンアリーナ大阪','両国国技館','IGアリーナ','両国国技館','福岡国際センター'][(G.bnum-1)%6])+'</small><i></i><small style="font-size:'+sm+'px">千穐萬歳大々叶</small><b style="font-size:'+Math.round(MID*.36)+'px">日本相撲協会</b></div>';
 return '<div class="pn"><h2>番付表<span class="sub">'+b+'・名前を押すと力士の札。朱は自分の部屋。「大きく」か指で広げると読めます</span></h2>'+TG()+'<div class="bz3w"><div class="bz3" style="width:'+SW+'px"><div class="in">'+side('w')+mid+side('e')+'</div></div></div></div>';};
document.head.insertAdjacentHTML('beforeend','<style>.bztg{display:inline-flex;gap:0;margin:0 0 8px;border:1px solid #3f6fb8;border-radius:6px;overflow:hidden;vertical-align:middle}.bztg button{background:transparent;color:#d9cfb8;border:0;padding:6px 16px;font-size:14px}.bztg button.on{background:rgb(18,32,58);color:#f6d77a}.bzbig{margin:0 0 8px 8px;vertical-align:middle}.bz3w{overflow-x:auto}.bz3{background:#fbfaf6;border:8px solid #111;padding:5px;box-shadow:0 0 0 6px #d9c39a,0 8px 24px #000a;margin:6px auto 14px}'+
'.bz3 .in{display:flex;border:3px solid #111}.bz3 .hf{flex:1;display:flex;flex-direction:column;min-width:0}.bz3 .tr{display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:flex-start;border-bottom:3px solid #111;padding:5px 2px;overflow:hidden}.bz3 .hf.w .tr{flex-direction:row}.bz3 .tr:last-child{border-bottom:none}'+
'.bz3 .rc{display:flex;flex-direction:column;align-items:center;cursor:pointer;flex:none}.bz3 .rc span{display:block;overflow:hidden;width:100%;text-align:center;line-height:0}'+
'.bz3 .rc i{display:inline-block;font-style:normal;writing-mode:vertical-rl;line-height:1;white-space:nowrap;transform-origin:top center;color:#111;font-family:PottaBZ,"Hiragino Mincho ProN",serif;font-weight:400}'+
'.bz3 .rc.me i{color:#b3261e}'+
'.bz3 .md{flex:none;border-left:3px solid #111;border-right:3px solid #111;display:flex;flex-direction:column;align-items:center;padding:8px 0;gap:8px}.bz3 .md b{writing-mode:vertical-rl;font-family:PottaBZ,"Hiragino Mincho ProN",serif;font-weight:400;color:#111;line-height:1}.bz3 .md small{writing-mode:vertical-rl;color:#111;font-family:"Hiragino Mincho ProN",serif;font-weight:700;line-height:1.1}.bz3 .md i{flex:1}'+
'.bzr .bzgn{font-weight:700;margin-top:2px;opacity:.85}</style>');
})();
</script>
</body>"""
rep("</body>", JS)
open(dst,'w',encoding='utf-8').write(s)
