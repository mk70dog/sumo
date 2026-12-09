# 見本 coq1〜coq3:「こんな親方に来てほしい」をわかりやすく(ダルマさん 2026-12-09「わかりやすく表示 サンプル3」)
# 本体の画面(スタッフ → 雇う)に、見本の中身を差しこんで写真を撮る。
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];outdir=sys.argv[2]
CSS=r"""
.cq{font:13px/1.55 var(--kaku,sans-serif);color:var(--sumi,#eee)}
.cq .flow{display:flex;gap:6px;align-items:stretch;margin:4px 0 10px}
.cq .flow div{flex:1;border:1px solid #6b5a33;border-radius:6px;padding:6px 8px;background:rgba(201,162,74,.06)}
.cq .flow b{display:block;color:#e0b44a;font:bold 14px var(--min,serif)}
.cq .flow i{align-self:center;font-style:normal;color:#c9a24a}
.cq .g3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.cq .cd{border:1px solid #6b5a33;border-radius:8px;padding:8px 10px;background:rgba(20,16,12,.6);cursor:pointer;position:relative}
.cq .cd.on{border-color:#e0b44a;box-shadow:0 0 0 2px #e0b44a inset;background:rgba(201,162,74,.14)}
.cq .cd h4{margin:0 0 4px;font:bold 15px var(--min,serif);color:#f3e7c9}
.cq .cd .mk{display:inline-block;width:22px;height:22px;border-radius:50%;background:#7a1d10;color:#fff;text-align:center;font:bold 13px/22px sans-serif;margin-right:6px}
.cq .cd p{margin:2px 0}.cq .cd .k{color:#bfae86;font-size:12px}
.cq .tag{display:inline-block;background:#e0b44a;color:#1a140c;border-radius:9px;padding:0 7px;font-size:11px;font-weight:bold;position:absolute;right:8px;top:8px}
.cq .go{display:flex;gap:10px;align-items:center;margin-top:10px;padding:8px 10px;border:1px dashed #c9a24a;border-radius:8px}
.cq .go .btn{flex:none}.cq .note{font-size:12px;opacity:.7;margin-top:6px}
.cq table{width:100%;border-collapse:collapse}.cq th,.cq td{border-bottom:1px solid #3d3322;padding:6px 6px;text-align:left;vertical-align:middle}
.cq th{font:bold 12px var(--kaku,sans-serif);color:#bfae86}.cq tr.on td{background:rgba(201,162,74,.16)}.cq tr.on td:first-child{box-shadow:inset 4px 0 0 #e0b44a}
.cq .cbar{display:inline-block;height:8px;border-radius:4px;background:#c9a24a;vertical-align:middle;margin-right:4px}
.cq .rad{display:inline-block;width:16px;height:16px;border-radius:50%;border:2px solid #c9a24a;vertical-align:middle;margin-right:6px}.cq tr.on .rad{background:#e0b44a}
.cq .ask{display:flex;gap:12px;border:1px solid #c9a24a;border-radius:10px;padding:10px 12px;background:rgba(201,162,74,.08)}
.cq .ask .pf{flex:none;width:64px;height:64px;border-radius:50%;background:#2a2218;border:2px solid #c9a24a;display:flex;align-items:center;justify-content:center;font:bold 22px var(--min,serif);color:#e0b44a}
.cq .ask b.big{font:bold 18px var(--min,serif);color:#f3e7c9}
.cq .mini{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.cq .mini span{border:1px solid #6b5a33;border-radius:14px;padding:3px 10px;font-size:12px}
.cq .st{margin-top:10px;border:1px solid #3d6b8a;border-radius:8px;padding:8px 10px;background:rgba(61,107,138,.12)}
.cq .st .dots span{display:inline-block;width:34%;height:8px;border-radius:4px;background:#3d3322;margin-right:4px}.cq .st .dots span.d{background:#6fa8d0}
"""
JS=r"""
()=>{
const own2=own();const n=(fn)=>own2.filter(fn).length;
const tp=r=>r.tk&&r.tk.p;
const fit={osh:n(r=>tp(r)==='O'||tp(r)==='X'),yot:n(r=>tp(r)==='R'||tp(r)==='L'||tp(r)==='X'),waz:n(r=>tp(r)==='W'),tai:n(r=>r.d>=3),hito:n(r=>(r.tr==null?50:r.tr)<45),waka:n(r=>r.d>=2)};
const D={osh:['押','押しを教えられる親方','押し指導 14〜17','押し相撲を目指す弟子',fit.osh+' 人'],
 yot:['四','四つを教えられる親方','四つ指導 14〜17','四つ相撲を目指す弟子',fit.yot+' 人'],
 waz:['技','技を教えられる親方','技指導 14〜17','業師を目指す弟子',fit.waz+' 人'],
 tai:['体','体作りの上手な親方','体作り 14〜17','三段目より下の若い弟子',fit.tai+' 人'],
 hito:['心','人望のある相談相手','人柄 14〜18・心の指導 12〜16','親方への信頼が低い弟子',fit.hito+' 人'],
 waka:['若','若い衆を任せられる親方','人柄・教え方 12〜16・体作り 11〜15','幕下より下の弟子',fit.waka+' 人']};
window.__D=D;window.__fit=fit;
const best=Object.keys(fit).filter(k=>k!=='waka').sort((a,b)=>fit[b]-fit[a])[0];window.__best=best;
return [fit,best];}
"""
def page(pg,html):
    pg.evaluate("h=>{const c=document.querySelector('.cop');c.innerHTML=h;const d=c.closest('details');if(d)d.open=true;}",html)
    pg.evaluate("()=>{const c=document.querySelector('.cop');(c.closest('details')||c).scrollIntoView({block:'start'});const p=document.querySelector('.pvb');if(p)p.scrollTop-=70;else window.scrollBy(0,-70);}")
    pg.wait_for_timeout(300)

S1=r"""()=>{const D=__D,sel='%s';
const cards=Object.keys(D).map(k=>{const d=D[k];return '<div class="cd'+(k===sel?' on':'')+'">'+(k===__best?'<span class="tag">おすすめ</span>':'')+'<h4><span class="mk">'+d[0]+'</span>'+d[1]+'</h4><p class="k">来る親方の強み</p><p><b>'+d[2]+'</b></p><p class="k">合う弟子(いまの部屋)</p><p>'+d[3]+' <b>'+d[4]+'</b></p></div>';}).join('');
return '<h2>こんな親方に来てほしい<span class="sub">条件を出して一門に声をかける</span></h2><div class="cq">'+
'<div class="flow"><div><b>① 条件を選ぶ</b>どんな親方がほしいか</div><i>▶</i><div><b>② 一門に声をかける</b>交際費 20 万円</div><i>▶</i><div><b>③ 候補が来る</b>次の 2 場所、「雇える人」に 1〜2 人</div><i>▶</i><div><b>④ 話を持ちかける</b>来てくれるかは評判・関取の数・一門で決まる</div></div>'+
'<div class="g3">'+cards+'</div>'+
'<div class="go"><span>選んだ条件:<b>'+D[sel][1]+'</b>(来る親方の強み '+D[sel][2]+')</span><span style="flex:1"></span><button class="btn main">一門に声をかける(20 万円)</button></div>'+
'<p class="note">数字は推定。実際も部屋の移籍は協会の理事会の承認が要り、同じ一門の部屋に移る例が多いです。</p></div>';}"""

S2=r"""()=>{const D=__D,sel='%s';const mx=Math.max(1,...Object.values(__fit));
const rows=Object.keys(D).map(k=>{const d=D[k],c=__fit[k];return '<tr class="'+(k===sel?'on':'')+'"><td><span class="rad"></span><b>'+d[1]+'</b>'+(k===__best?' <span style="background:#e0b44a;color:#1a140c;border-radius:9px;padding:0 6px;font-size:11px;font-weight:bold">おすすめ</span>':'')+'</td><td>'+d[2]+'</td><td>'+d[3]+'</td><td style="white-space:nowrap"><span class="cbar" style="width:'+Math.round(60*c/mx)+'px"></span>'+d[4]+'</td></tr>';}).join('');
return '<h2>こんな親方に来てほしい<span class="sub">条件を出して一門に声をかける</span></h2><div class="cq">'+
'<p style="margin:2px 0 8px">ほしい親方を 1 つ選んで一門に声をかけると、<b>次の 2 場所</b>、「雇える人」に条件に合う親方が <b>1〜2 人</b>出ます。</p>'+
'<table><tr><th>ほしい親方</th><th>来る親方の強み</th><th>合う弟子</th><th>いまの部屋</th></tr>'+rows+'</table>'+
'<div class="go"><span>交際費 <b>20 万円</b>・候補が来てくれるかは、評判・関取の数・同じ一門か・型の合う弟子で決まります(推定)。</span><span style="flex:1"></span><button class="btn main">声をかける</button></div></div>';}"""

S3=r"""()=>{const D=__D,b=__best;
const mini=Object.keys(D).filter(k=>k!==b).map(k=>'<span>'+D[k][1]+'</span>').join('');
return '<h2>こんな親方に来てほしい<span class="sub">条件を出して一門に声をかける</span></h2><div class="cq">'+
'<div class="ask"><div class="pf">師</div><div style="flex:1"><p style="margin:0 0 4px">親方のひとこと:「いまの部屋なら、<b class="big">'+D[b][1]+'</b> がほしいな。'+D[b][3]+'が <b>'+D[b][4]+'</b> いるからね。」</p>'+
'<p class="k" style="margin:2px 0">来る親方の強み:<b>'+D[b][2]+'</b> ・ 次の 2 場所、「雇える人」に 1〜2 人</p>'+
'<div class="btns" style="margin-top:6px"><button class="btn main">この条件で一門に声をかける(20 万円)</button></div></div></div>'+
'<p style="margin:10px 0 0;font-size:12px;opacity:.8">ほかの条件にする:</p><div class="mini">'+mini+'</div>'+
'<div class="st"><b>声をかけたあとの表示</b>(例):いま探している <b>押しを教えられる親方</b><div class="dots" style="margin:6px 0"><span class="d"></span><span></span></div>1 場所目:候補 2 人が「雇える人」に来ています ▶ 見る ・ あと 1 場所</div>'+
'<p class="note">数字は推定。</p></div>';}"""

with sync_playwright() as p:
    b=p.chromium.launch()
    for i,S in enumerate([S1,S2,S3],1):
        pg=b.new_page(viewport={'width':1180,'height':820})
        pg.goto('file://'+f);pg.wait_for_timeout(800)
        pg.evaluate("()=>{localStorage.clear();newGameReal('立浪');doWeek();UI.view='staff';UI.stT='hire';render();}")
        pg.add_style_tag(content=CSS);pg.wait_for_timeout(300)
        fit=pg.evaluate(JS)
        sel=fit[1]
        page(pg,pg.evaluate(S%sel) if '%s' in S else pg.evaluate(S))
        pg.screenshot(path=f'{outdir}/coq{i}.png')
        pg.close()
    print(fit)
