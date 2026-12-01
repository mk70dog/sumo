# 本場所の画面の見本:けがの知らせ kg1〜kg3/明日の一番(アドバイス)ad1〜ad3(ダルマさん「場所中 所属力士 所属注目力士 が怪我をしたことがわかりにくい 原因などもわかるように」
# 「場所中の力士へのアドバイスなど色々わかりやすくできるようにする」→ 案 →「実施」)。勝ち目は本体の fight() を 300 回試して数える(見本の数字は実際の計算)。
# usage: python3 tools/mkbssamples.py 本体.html 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f=os.path.abspath(sys.argv[1]); out=sys.argv[2] if len(sys.argv)>2 else 'samples'
SETUP="""()=>{localStorage.clear();newGameReal('高田川');UI.title=false;UI.start=null;while(G.ev.length)resolveEv(G.ev[0].id,0);nextCycle();while(G.ev.length)resolveEv(G.ev[0].id,0);
 while(G.phase==='train')doWeek();for(let i=0;i<4;i++)advanceDay();while(G.ev.length)resolveEv(G.ev[0].id,0);go('basho');
 [...document.querySelectorAll('body *')].forEach(e=>{const c=getComputedStyle(e);if(c.position==='fixed'&&e.offsetHeight>300&&e.id!=='pv'&&!e.closest('#pv'))e.remove();});}"""
JS=r"""(v)=>{const B=G.B;const nx=B.cur.filter(p=>G.R[p[0]].h===ME()||G.R[p[1]].h===ME());
const pr=p=>{const a=G.R[p[0]].h===ME()?G.R[p[0]]:G.R[p[1]];return [a,a===G.R[p[0]]?G.R[p[1]]:G.R[p[0]]];};
const sim=(a,o,ta,ku)=>{let w=0;const N=300;for(let i=0;i<N;i++){const f=fight(a,o,{day:B.day+1,big:false,tA:{ta:ta,kumi:ku},tB:null,nar:false});if(f.w===a)w++;}return Math.round(w/N*100);};
const wd=x=>x>=70?['有利','g']:x>=57?['やや有利','g']:x>=44?['五分','m']:x>=31?['やや不利','b']:['不利','b'];
const [A,O]=pr(nx[0]);const tac={任:sim(A,O,'任','任'),真:sim(A,O,'真','任'),張:sim(A,O,'張','Y'),O:sim(A,O,'任','O'),Y:sim(A,O,'任','Y'),変:sim(A,O,'変','任')};
let best='任';['真','張','O','Y'].forEach(k=>{if(tac[k]>tac[best])best=k;});
const TN={任:'おまかせ',真:'真っ向から',張:'張り差しで組みに行く',O:'押しに徹する',Y:'四つに組む',変:'変化(立ち合いで横に動く)'};
const TD={任:'本人のいつもの相撲',真:'正面から当たる',張:'当たりは少し弱いが、組みやすい',O:'突き押しの形に持ち込む',Y:'まわしを取って組む形に持ち込む',変:'相手の踏み込みが鋭いほど決まる。外れると大きく不利。評判が少し下がる'};
const chips=[['+','兄弟子の助言','同じ相手に勝っている兄弟子から、攻め方を聞いた'],['+','研究','映像で相手の癖を見た'],['−','疲れ','疲れが少したまっている'],['+','体重で勝る','相手より 12kg 重い']];
const meter=x=>{const w=wd(x);return '<span class="adm '+w[1]+'"><b>'+w[0]+'</b><small>勝ち目 およそ '+x+'%</small></span>';};
const RS='<p class="mute" style="font-size:11px;margin:6px 0 0">勝ち目は、ゲームの中の取組の計算を 300 回ためして数えたもの(毎回少し変わります)。</p>';
// けが
const K=pr(nx[1]||nx[0])[0];const KO=pr(nx[1]||nx[0])[1];const kd=B.day;
const kgCause=['疲れがたまっていた(疲れ 62)','古傷の右膝をまた痛めた','負けた一番で土俵下へ落ちた'];
let h='';
if(v==='kg1'){h='<div class="kgm"><div class="kgh">けがの知らせ<small>'+kd+'日目</small></div><div class="kgn"><b>'+esc(K.n)+'</b>('+esc(K.rkS)+')</div>'+
 '<table class="kgt"><tr><th>取組</th><td>'+kd+'日目 対 '+esc(KO.n)+'(寄り倒しで負け)</td></tr><tr><th>けが</th><td><b class="shu">右膝・中くらい</b> 全治およそ 4 週</td></tr><tr><th>おもな原因</th><td>'+kgCause.map(x=>'・'+x).join('<br>')+'</td></tr><tr><th>明日から</th><td>方針「おまかせ」→ 師匠の判断で<b>休場</b>させます</td></tr></table>'+
 '<div class="btns"><button class="btn main">休場させる</button><button class="btn">出場を続ける</button><button class="btn">あとで決める</button></div></div>';}
if(v==='kg2'){h='<div class="kgb"><span class="kgi">けが</span><b>'+esc(K.n)+'</b>('+esc(K.rkS)+')が'+kd+'日目、'+esc(KO.n)+'との一番で<b>右膝</b>を痛めました(中くらい・全治およそ 4 週)。明日から休場します。<button class="btn sm">くわしく ▼</button></div>'+
 '<div class="pn"><h2>'+kd+'日目の結果</h2><div class="kgr inj"><span class="lb">●</span><b>'+esc(K.n)+'</b> 寄り倒し '+esc(KO.n)+' <span class="tag shu">けが</span></div><div class="kgr"><span class="lb">○</span><b>'+esc(A.n)+'</b> 押し出し '+esc(O.n)+'</div></div>';}
if(v==='kg3'){h='<div class="pn"><h2>'+kd+'日目の結果</h2><div class="kgr"><span class="lb">○</span><b>'+esc(A.n)+'</b> 押し出し '+esc(O.n)+'</div><div class="kgr inj open"><span class="lb">●</span><b>'+esc(K.n)+'</b> 寄り倒し '+esc(KO.n)+' <span class="tag shu">けが ▲</span>'+
 '<div class="kgx"><b>右膝・中くらい</b>(全治およそ 4 週)。明日から休場。<br>原因:'+kgCause.join('/')+'<div class="btns" style="margin-top:4px"><button class="btn sm main">休場させる</button><button class="btn sm">出場を続ける</button></div></div></div></div>'+
 '<div class="pn"><h2>部屋の星取表</h2><table class="tb"><tr><td>'+esc(K.rkS)+'</td><td>'+esc(K.n)+' <span class="tag shu">右膝</span></td><td>○●○<span class="kgd">●<i>痛</i></span>や</td></tr></table></div>';}
// アドバイス
const tacBtns=(cur)=>['任','真','張','O','Y','変'].map(k=>'<button class="adb'+(k===cur?' on':'')+(k===best?' rec':'')+'"><b>'+TN[k]+(k===best?' <em>おすすめ</em>':'')+'</b><small>'+TD[k]+'</small><span class="'+wd(tac[k])[1]+'">'+wd(tac[k])[0]+' '+tac[k]+'%</span></button>').join('');
if(v==='ad1'){h='<div class="pn"><h2>'+(B.day+1)+'日目の一番<span class="sub">作戦を決められます</span></h2><div class="adc"><div class="adt"><div><b class="nm">'+esc(A.n)+'</b><small>'+esc(A.rkS)+'・'+B.rec[A.id].w+'勝'+B.rec[A.id].l+'敗</small></div><div class="vs">対</div><div><b class="nm">'+esc(O.n)+'</b><small>'+esc(O.rkS)+'・'+styleName(O)+'</small></div>'+meter(tac[best])+'</div>'+
 '<div class="ado">親方「相手は'+styleName(O)+'。'+TN[best]+'でいけ」<span class="mute">(おまかせ '+tac['任']+'% → '+tac[best]+'%)</span><button class="btn sm main">おすすめにする</button></div>'+
 '<div class="adk">'+chips.map(c=>'<span class="'+(c[0]==='+'?'p':'n')+'">'+c[0]+c[1]+'</span>').join('')+'</div><div class="adg">'+tacBtns(best)+'</div>'+
 '<div class="adp"><b>過ごし方</b> 朝稽古 <button class="pc on">軽め</button><button class="pc">しっかり</button><button class="pc">休む</button> 午後 <button class="pc on">昼寝</button><button class="pc">治療</button><button class="pc">自由</button></div>'+RS+'</div></div>';}
if(v==='ad2'){h='<div class="pn"><h2>'+(B.day+1)+'日目の一番</h2><div class="ad2"><div class="ad2s"><b class="nm">'+esc(A.n)+'</b><small>'+esc(A.rkS)+'</small><ul><li>調子:'+condWord(A)+'</li><li>疲れ:'+fatWord(A)+'</li><li>得意:'+styleName(A)+'</li></ul></div><div class="ad2m">'+meter(tac['任'])+'<div class="vs">対</div></div><div class="ad2s"><b class="nm">'+esc(O.n)+'</b><small>'+esc(O.rkS)+'</small><ul><li>得意:'+styleName(O)+'</li><li>立ち合い:'+lvWord(O.a.tac)+'</li><li>対戦:0勝0敗</li></ul></div></div>'+
 '<div class="adk">'+chips.map(c=>'<span class="'+(c[0]==='+'?'p':'n')+'" title="'+c[2]+'">'+c[0]+c[1]+'</span>').join('')+'</div>'+
 '<div class="ado"><b>親方のおすすめ</b>:'+TN[best]+'(勝ち目 '+tac['任']+'% → '+tac[best]+'%)<button class="btn sm main">これにする</button></div>'+
 '<div class="adr"><span>立ち合い</span>'+['任','真','張','変'].map(k=>'<button class="pc'+(k===(best==='張'?'張':'任')?' on':'')+'">'+TN[k].replace(/[(で].*$/,'')+' '+tac[k]+'%</button>').join('')+'</div><div class="adr"><span>組み手</span>'+['任','O','Y'].map(k=>'<button class="pc'+(k==='任'?' on':'')+'">'+TN[k].replace(/(に徹する|に組む)/,'')+' '+tac[k]+'%</button>').join('')+'</div>'+RS+'</div>';}
if(v==='ad3'){const rows=nx.slice(0,6).map(p=>{const [a,o]=pr(p);const x=sim(a,o,'任','任');let bk='任',bv=x;['張','O','Y'].forEach(k=>{const t=k==='張'?sim(a,o,'張','Y'):sim(a,o,'任',k);if(t>bv){bv=t;bk=k;}});
  return '<tr><td><b>'+esc(a.n)+'</b><small>'+esc(a.rkS)+'</small></td><td>'+esc(o.n)+'<small>'+styleName(o)+'</small></td><td>'+meter(x)+'</td><td>'+(bk==='任'?'おまかせのまま':TN[bk]+'<small>'+x+'% → '+bv+'%</small>')+'</td><td>'+(a.fat>50?'<span class="tag shu">疲れ</span>':'')+(a.inj?'<span class="tag shu">けが</span>':'')+'</td><td><button class="btn sm">くわしく</button></td></tr>';}).join('');
 h='<div class="pn"><h2>'+(B.day+1)+'日目の取組と作戦<span class="sub">部屋の力士 '+nx.length+' 番</span></h2><div class="btns"><button class="btn main">全員おすすめの作戦にする</button></div><table class="tb ad3"><tr><th>力士</th><th>相手</th><th>見込み</th><th>おすすめ</th><th>気がかり</th><th></th></tr>'+rows+'</table>'+RS+'</div>';}
document.head.insertAdjacentHTML('beforeend','<style>.kgm{max-width:560px;margin:10px auto;border:2px solid #c0503a;border-radius:10px;padding:12px 16px;background:var(--paper)}.kgh{font:bold 18px sans-serif;color:#c0503a;margin-bottom:4px}.kgh small{font-weight:normal;font-size:12px;margin-left:8px;opacity:.7}.kgn{font-size:20px;margin-bottom:6px}.kgt{width:100%;font-size:14px;border-collapse:collapse}.kgt th{text-align:left;width:6em;vertical-align:top;opacity:.75;font-weight:normal;padding:4px}.kgt td{padding:4px}'+
 '.kgb{display:flex;align-items:center;gap:8px;flex-wrap:wrap;border:2px solid #c0503a;background:rgba(192,80,58,.15);border-radius:8px;padding:8px 12px;margin-bottom:10px;font-size:14px}.kgi{background:#c0503a;color:#fff;border-radius:6px;padding:2px 8px;font-weight:bold}.kgb .btn{margin-left:auto}'+
 '.kgr{padding:6px 4px;border-bottom:1px solid var(--line);font-size:15px}.kgr .lb{display:inline-block;width:1.6em}.kgr.inj{background:rgba(192,80,58,.12)}.kgx{margin:6px 0 2px 1.6em;font-size:13px;line-height:1.6;border-left:3px solid #c0503a;padding-left:8px}.kgd{position:relative}.kgd i{position:absolute;top:-10px;left:0;font-size:9px;color:#fff;background:#c0503a;border-radius:3px;padding:0 2px;font-style:normal}'+
 '.adc{border:1px solid var(--line);border-radius:8px;padding:10px}.adt{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.adt small,.ad2s small{display:block;font-size:12px;opacity:.7}.adt .nm,.ad2s .nm{font-size:20px}.vs{opacity:.6}'+
 '.adm{display:inline-flex;flex-direction:column;align-items:center;border-radius:8px;padding:4px 12px;margin-left:auto}.adm b{font-size:18px}.adm small{font-size:11px}.adm.g{background:rgba(111,174,124,.25);color:#8fd19c}.adm.m{background:rgba(201,162,74,.25);color:#e0c16a}.adm.b{background:rgba(192,80,58,.25);color:#ff8a70}'+
 '.ado{margin:8px 0;padding:8px 10px;border-left:4px solid #c9a24a;background:rgba(201,162,74,.1);display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:14px}.ado .btn{margin-left:auto}.adk{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}.adk span{font-size:12px;border-radius:10px;padding:1px 8px}.adk .p{background:#3f7a4b;color:#fff}.adk .n{background:#9a3524;color:#fff}'+
 '.adg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.adb{text-align:left;border:1px solid var(--line);border-radius:8px;padding:6px 8px;background:transparent;color:inherit}.adb b{display:block;font-size:14px}.adb em{font-style:normal;font-size:10px;background:#c9a24a;color:#1a140c;border-radius:6px;padding:0 4px}.adb small{display:block;font-size:11px;opacity:.75}.adb span{font-size:12px;font-weight:bold}.adb span.g{color:#8fd19c}.adb span.m{color:#e0c16a}.adb span.b{color:#ff8a70}.adb.on{border:2px solid #c9a24a;background:rgba(201,162,74,.12)}'+
 '.adp{margin-top:8px;font-size:13px;display:flex;gap:6px;align-items:center;flex-wrap:wrap}.pc{border:1px solid var(--line);border-radius:14px;padding:3px 10px;background:transparent;color:inherit;font-size:13px}.pc.on{background:#c9a24a;color:#1a140c;border-color:#c9a24a}'+
 '.ad2{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;align-items:center}.ad2s ul{margin:4px 0 0;padding-left:16px;font-size:13px}.ad2m{text-align:center}.adr{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:4px 0;font-size:13px}.adr>span{width:5em;opacity:.75}'+
 '.ad3 td small{display:block;font-size:11px;opacity:.7}.ad3 .adm{margin:0;padding:2px 8px}.ad3 .adm b{font-size:14px}@media(max-width:820px){.adg{grid-template-columns:1fr 1fr}}</style>');
const pb=document.querySelector('#pv .pvb');pb.innerHTML=h;pb.scrollTop=0;}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for v in ('kg1','kg2','kg3','ad1','ad2','ad3'):
        for W,H,suf in ((1180,820,'_ipad'),(820,1180,'_ipadv')):
            pg=b.new_page(viewport={'width':W,'height':H});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto('file://'+f);pg.wait_for_timeout(1200);pg.evaluate(SETUP);pg.wait_for_timeout(300);pg.evaluate(JS,v);pg.wait_for_timeout(300)
            pg.screenshot(path=f'{out}/{v}{suf}.png');print(v,suf,errs[:2]);pg.close()
