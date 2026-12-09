# 見本 ab1〜ab3:育つまでが長い → A 場所ごとにまとめて進める + B 小さな節目(ダルマさん 2026-12-09「AB」)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];outdir=sys.argv[2]
CSS=r"""
.abx{font:13px/1.55 var(--kaku,sans-serif)}
.abgo{border:2px solid #e0b44a;border-radius:10px;padding:10px 12px;background:rgba(224,180,74,.10);margin:8px 0}
.abgo .hd{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.abgo .big{font:bold 18px var(--min,serif);padding:10px 22px}
.abgo .rt{display:flex;align-items:center;gap:6px;margin-top:8px;font-size:12px;flex-wrap:wrap}
.abgo .rt span{border:1px solid #6b5a33;border-radius:12px;padding:1px 8px}.abgo .rt span.now{background:#e0b44a;color:#1a140c;font-weight:bold;border-color:#e0b44a}
.abgo .rt i{font-style:normal;color:#c9a24a}
.abgo .stop{margin-top:6px;font-size:12px;opacity:.85}
.abstop{border:1px solid #b4452f;border-radius:8px;background:rgba(180,69,47,.14);padding:8px 10px;margin:8px 0}
.abstop b{color:#f0a08a}
.abm h2{margin:0 0 4px}.abm .sum{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:8px 0}
.abm .sum div{border:1px solid rgba(201,162,74,.5);border-radius:6px;padding:6px 2px;text-align:center}.abm .sum b{display:block;font-size:22px;color:#e0b44a}.abm .sum span{font-size:11px;opacity:.8}
.abm .ms{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}
.abm .msc{border:1px solid #e0b44a;border-radius:8px;padding:6px 10px;background:rgba(224,180,74,.12);min-width:150px}
.abm .msc .k{font-size:11px;color:#e0b44a;font-weight:bold;letter-spacing:.05em}.abm .msc b{font:bold 15px var(--min,serif);color:#f3e7c9}
.abm table{width:100%;border-collapse:collapse;font-size:13px}.abm th,.abm td{border-bottom:1px solid #3d3322;padding:5px 6px;text-align:left}
.abm th{font-size:11px;color:#bfae86}.abm .up{color:#7fc48a}.abm .dn{color:#e08a7a}
.abm .nx{font-size:11px;border:1px solid #6b5a33;border-radius:10px;padding:0 6px;white-space:nowrap}
.abm .cards{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.abm .rc{border:1px solid #6b5a33;border-radius:8px;padding:8px 10px;background:rgba(20,16,12,.6)}
.abm .rc.hot{border-color:#e0b44a;box-shadow:0 0 0 1px #e0b44a inset}
.abm .rc h4{margin:0;font:bold 16px var(--min,serif);color:#f3e7c9}.abm .rc .rk{font-size:12px;opacity:.85}
.abm .rc .mb{display:inline-block;background:#e0b44a;color:#1a140c;border-radius:9px;padding:0 7px;font-size:11px;font-weight:bold;margin:3px 0}
.abm .bar{height:8px;border-radius:4px;background:#3d3322;margin:4px 0 2px;position:relative}.abm .bar i{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:#c9a24a}
.abm .rc .say{font-size:12px;opacity:.85;margin-top:4px}
"""
SETUP=r"""()=>{window.__DV=['幕内','十両','幕下','三段目','序二段','序ノ口'];localStorage.clear();Math.random=(function(){let s=11;return function(){s=(s*16807)%2147483647;return (s-1)/2147483646;}})();newGameReal('立浪');doWeek();
 const by=d=>own().filter(r=>r.d===d);const L=[...by(5).slice(0,1),...by(4).slice(0,2),...by(3).slice(0,2),...by(2).slice(0,1)];while(L.length<6){const x=own().find(r=>r.d>=2&&!L.includes(r));if(!x)break;L.push(x);}const res=[[5,2],[4,3],[7,0],[3,4],[2,5],[4,3]];const mv=[+38,+12,+62,-9,-12,+3];
 window.__S=L.map((r,i)=>({n:r.n,rk:(r.rk||__DV[r.d]),d:r.d,w:res[i][0],l:res[i][1],mv:mv[i],g:[1.4,0.6,2.1,0.3,-0.2,0.9][i]}));
 return __S.map(x=>x.n+' '+x.rk);}"""
AB1=r"""()=>{UI.view='keiko';render();const b=document.querySelector('button[onclick="doToBasho()"]');const host=(b&&b.closest('.pn'))||document.querySelector('.pn');
 const h='<div class="abx abgo"><div class="hd"><button class="btn main big">▶▶ 次の場所まで進める</button><div>稽古の残り 5 週・本場所 15 日・番付発表まで、まとめて進めます。<br>終わったら<b>「場所の通信簿」</b>で弟子ひとりひとりの伸びと番付を見せます。</div></div>'+
 '<div class="rt"><span class="now">稽古 第2週</span><i>▶</i><span>第3〜6週</span><i>▶</i><span>初日</span><i>▶</i><span>千秋楽</span><i>▶</i><span>場所の通信簿</span><i>▶</i><span>番付発表</span></div>'+
 '<div class="stop">止まるとき:けが・引退の相談・勧誘の返事・親方の悩みごとなど、<b>決めることが出たとき</b>と、<b>関取・節目がかかった一番</b>(見るか飛ばすか選べます)。今までどおり 1 週ずつも進められます。</div></div>'+
 '<div class="abx abstop">(止まったときの例)<b>稽古 第4週で止まりました</b>:明生が足首を痛めました。休ませるか決めてください。 <button class="btn sm">決める</button> <button class="btn sm">続きから進める ▶▶</button></div>';
 host.insertAdjacentHTML('beforebegin',h);host.previousElementSibling.previousElementSibling.scrollIntoView({block:'start'});const p=document.querySelector('.pvb');if(p)p.scrollTop-=90;else window.scrollBy(0,-90);}"""
MSC=r"""const ms=[['初めての勝ち越し',__S[0].n,'5勝2敗'],[__DV[__S[2].d]+'優勝',__S[2].n,'7戦全勝'],[__DV[__S[2].d-1]+'に昇進',__S[2].n,'来場所 '+__DV[__S[2].d-1]],['自己最高位',__S[5].n,'番付 '+Math.abs(__S[5].mv)+'枚上がる']];
 const msh='<div class="ms">'+ms.map(m=>'<div class="msc"><div class="k">★ '+m[0]+'</div><b>'+m[1]+'</b><div style="font-size:12px;opacity:.85">'+m[2]+'</div></div>').join('')+'</div>';
 const nx=__S.map((x,i)=>i===3?__DV[x.d]+'で初の勝ち越し':(i===2?__DV[x.d-2]:__DV[x.d-1])+'まで あと '+[2,4,6,0,5,3][i]+' 場所くらい');"""
AB2=r"""()=>{"""+MSC+r"""
 const rows=__S.map((x,i)=>'<tr><td><b>'+x.n+'</b></td><td>'+x.rk+'</td><td>'+x.w+'勝'+x.l+'敗</td><td class="'+(x.mv>0?'up':'dn')+'">'+(x.mv>0?'↑ ':'↓ ')+Math.abs(x.mv)+' 枚</td><td class="'+(x.g>0?'up':'dn')+'">'+(x.g>0?'+':'')+x.g.toFixed(1)+'</td><td><span class="nx">次の節目:'+nx[i]+'</span></td></tr>').join('');
 UI.view='home';render();openM('<div class="abx abm"><h2>2027年 春場所の通信簿</h2><div style="opacity:.8">立浪部屋・幕下より下の弟子(関取は上の欄)</div>'+
 '<div class="sum"><div><b>4/6</b><span>勝ち越し</span></div><div><b>3</b><span>番付が上がる</span></div><div><b>4</b><span>節目</span></div><div><b>+1.0</b><span>伸び(平均)</span></div></div>'+
 '<h3 style="margin:6px 0 2px">今場所の節目</h3>'+msh+
 '<table><tr><th>しこ名</th><th>今場所</th><th>成績</th><th>来場所の番付</th><th>伸び</th><th></th></tr>'+rows+'</table>'+
 '<div class="btns" style="margin-top:10px"><button class="btn main">番付発表へ</button><button class="btn">あとで見る</button></div></div>');}"""
AB3=r"""()=>{"""+MSC+r"""
 const say=['「やっと勝ち越せました」','「立ち合いが良くなってきた」(親方)','「全勝、うれしいです!」','「もっと稽古します」','「足が痛くて…」','「関取が見えてきた」(親方)'];
 const cards=__S.map((x,i)=>{const hot=i===0||i===2||i===5;const pr=[80,35,15,20,10,60][i];return '<div class="rc'+(hot?' hot':'')+'"><h4>'+x.n+'</h4><div class="rk">'+x.rk+' ・ '+x.w+'勝'+x.l+'敗 ・ <span class="'+(x.mv>0?'up':'dn')+'">'+(x.mv>0?'↑':'↓')+Math.abs(x.mv)+'枚</span></div>'+
  (i===0?'<span class="mb">★ 初めての勝ち越し</span>':i===2?'<span class="mb">★ '+__DV[x.d]+'優勝・'+__DV[x.d-1]+'に昇進</span>':i===5?'<span class="mb">★ 自己最高位</span>':'')+
  '<div style="font-size:11px;opacity:.8;margin-top:4px">次の節目:'+nx[i]+'</div><div class="bar"><i style="width:'+pr+'%"></i></div><div class="say">'+say[i]+'</div></div>';}).join('');
 UI.view='home';render();openM('<div class="abx abm"><h2>2027年 春場所の通信簿</h2>'+
 '<div class="sum"><div><b>4/6</b><span>勝ち越し</span></div><div><b>3</b><span>番付が上がる</span></div><div><b>4</b><span>節目</span></div><div><b>+1.0</b><span>伸び(平均)</span></div></div>'+
 '<div class="cards">'+cards+'</div>'+
 '<div class="btns" style="margin-top:10px"><button class="btn main">番付発表へ</button><button class="btn">あとで見る</button></div></div>');}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,A in enumerate([AB1,AB2,AB3],1):
        pg=b.new_page(viewport={'width':1180,'height':820})
        pg.goto('file://'+f);pg.wait_for_timeout(800)
        print(pg.evaluate(SETUP), pg.evaluate("()=>JSON.stringify(__S.map(x=>x.d))"))
        pg.add_style_tag(content=CSS);pg.evaluate(A);pg.wait_for_timeout(400)
        pg.screenshot(path=f'{outdir}/ab{i}.png');pg.close()
