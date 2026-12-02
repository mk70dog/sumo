# 経営タブの見直し・マネージャーの助言・借り入れの見本 ks1(まとめ)・ks2(お金と借り入れ)・ks3(借り入れの窓)・ks4(施設)
# (ダルマさん「経営に対するマネージャーからのアドバイスなどはある? 経営タブの内容の見直し」「借金して施設を増やすことは可能?」→「実施」)
# usage: python3 tools/mkkssamples.py 本体.html 保存データ.txt 出力フォルダ
from playwright.sync_api import sync_playwright
import sys, os
f = os.path.abspath(sys.argv[1]); sv = open(sys.argv[2], encoding='utf-8').read(); out = sys.argv[3]
JS = r"""(v)=>{const pv=document.querySelector('.pvb');const F=G.fin;const M=G.staff.filter(s=>s.role==='sc').sort((a,b)=>(b.sk.jim+b.sk.eig)-(a.sk.jim+a.sk.eig));const mg=M[0];
const yy=G.yfin.slice(-5);const ylast=yy[yy.length-1];
const css='<style>.krt{position:sticky;top:0;z-index:5;display:flex;gap:6px;flex-wrap:wrap;padding:8px 0;background:var(--bg,#141210)}.krt button{flex:1;min-width:90px;padding:9px 6px;border:1px solid #c9a24a;background:transparent;color:#e0b44a;border-radius:6px;font:15px var(--kaku)}.krt button.on{background:#c9a24a;color:#1d1a16;font-weight:bold}'+
 '.ksbx{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:10px 12px;margin:8px 0}.ksbx h3{margin:0 0 6px;font:bold 17px var(--min);color:#e0b44a}'+
 '.kssum{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.kssum div{background:rgba(20,16,12,.92);border:1px solid #6b5a33;border-radius:6px;padding:8px 12px}.kssum small{display:block;font:12px var(--kaku);opacity:.8}.kssum b{font:bold 26px var(--min);color:#f0d68a}.kssum b.p{color:#8fd08f}.kssum b.m{color:#e8806a}.kssum i{font-style:normal;font-size:12px;opacity:.75;margin-left:6px}'+
 '.ksbar{display:flex;height:22px;border-radius:4px;overflow:hidden;margin:4px 0 2px}.ksbar span{display:block;height:100%}.kslg{display:flex;flex-wrap:wrap;gap:4px 12px;font:12px var(--kaku)}.kslg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}'+
 '.ksadv{display:flex;gap:10px;align-items:flex-start;border-top:1px dotted #4a3f2c;padding:8px 0}.ksadv:first-of-type{border-top:0}.ksadv .ic{flex:none;width:26px;height:26px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:bold 14px var(--kaku)}.ksadv .ic.r{background:#7a1d10;color:#fff}.ksadv .ic.y{background:#c9a24a;color:#1d1a16}.ksadv .ic.g{background:#3f6b4a;color:#fff}.ksadv .t{flex:1;font:14px/1.6 var(--kaku)}.ksadv .t b{font-size:15px}.ksadv .btn{flex:none}'+
 '.kswho{display:flex;gap:10px;align-items:center;margin-bottom:4px;font:13px var(--kaku);opacity:.85}.kswho b{font:bold 15px var(--min);opacity:1}'+
 '.kstb{width:100%;border-collapse:collapse;font:14px var(--kaku)}.kstb td,.kstb th{padding:5px 8px;border-bottom:1px solid #4a3f2c;text-align:left}.kstb th{color:#e0b44a;font-weight:normal;font-size:13px}.kstb td.r{text-align:right}'+
 '.kssm{font-size:12px;opacity:.75}.ksopt{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:6px 0}.ksopt div{border:1px solid #6b5a33;border-radius:6px;padding:8px 10px;font:13px/1.5 var(--kaku)}.ksopt div.on{border-color:#e0b44a;background:rgba(201,162,74,.12)}.ksopt b{font:bold 16px var(--min);display:block}'+
 '@media(max-width:700px){.kssum,.ksopt{grid-template-columns:1fr}}</style>';
document.head.insertAdjacentHTML('beforeend',css);
const tabs=[['sum','まとめ'],['oka','お金'],['fac','施設'],['sup','後援会・評判'],['ich','部屋と一門']];
const bar=t=>'<div class="krt">'+tabs.map(x=>'<button class="'+(x[0]===t?'on':'')+'">'+x[1]+'</button>').join('')+'</div>';
const pal=['#c9a24a','#7fa8d8','#8fd08f','#d88fb8','#e8a86a','#9a8f7a'];
const bars=(L,tot)=>{const T=L.slice().sort((a,b)=>b[1]-a[1]);const top=T.slice(0,5);const rest=T.slice(5).reduce((s,x)=>s+x[1],0);if(rest)top.push(['そのほか',rest]);
 return '<div class="ksbar">'+top.map((x,i)=>'<span style="width:'+(x[1]/tot*100)+'%;background:'+pal[i]+'"></span>').join('')+'</div><div class="kslg">'+top.map((x,i)=>'<span><i style="background:'+pal[i]+'"></i>'+x[0].replace(/\(.*$/,'')+' '+man(x[1])+'</span>').join('')+'</div>';};
const head='<h2 style="margin:0 0 4px">経営</h2>';
const loan='<div class="ksbx"><h3>借り入れ</h3><table class="kstb"><tr><th>借りた先</th><th>残り</th><th>利息(年)</th><th>毎場所の返済</th><th>終わる場所</th></tr><tr><td>地元の信用金庫(稽古場の拡張)</td><td class="r">2,500万円</td><td class="r">4.0%</td><td class="r">102万円</td><td>2035年 九州場所</td></tr></table>'+
 '<p class="kaku kssm" style="margin:6px 0">借りられるのは あと 6,000 万円まで(1 年の収入・評判・関取の数・建物から)。返済は場所ごとに支出に入ります。払えないと資金がマイナスになり、借金(マイナス)が 2,000 万円をこえると部屋を閉じることになります。</p><div class="btns"><button class="btn main">借りる</button><button class="btn">まとめて返す</button></div></div>';
let h='';
if(v===1){const net=F.net,yn=ylast.i-ylast.o;
 h=bar('sum')+'<div class="kssum"><div><small>いまの資金</small><b>'+man(G.money)+'</b><i>借り入れ残り 2,500万円</i></div><div><small>前の場所の差し引き</small><b class="'+(net>=0?'p':'m')+'">'+(net>=0?'+':'')+man(net)+'</b><i>収入 '+man(F.tin)+'・支出 '+man(F.tout)+'</i></div><div><small>この 1 年('+ylast.y+')</small><b class="'+(yn>=0?'p':'m')+'">'+(yn>=0?'+':'')+man(yn)+'</b><i>年末に税金 約 '+man(Math.round(typeof taxY==='function'?taxY(Math.max(0,yn-150)):yn*.4))+'(推定)</i></div></div>'+
 '<div class="ksbx"><h3>マネージャーの助言</h3><div class="kswho"><b>'+esc(mg.n)+'</b>マネージャー・事務 '+mg.sk.jim+'・営業 '+mg.sk.eig+'(場所ごとに見直します)</div>'+
 '<div class="ksadv"><span class="ic y">!</span><div class="t"><b>資金がたまっています。稽古場を広げませんか。</b><br>いま段階 1。300 万円で段階 2 に広げると、稽古の伸びが +4% になります。年末の税金も少し減ります。</div><button class="btn sm main">施設を見る</button></div>'+
 '<div class="ksadv"><span class="ic g">○</span><div class="t"><b>宿舎は最高(35 人)ですが、いま 25 人。あと 10 人取れます。</b><br>新弟子の候補が 18 人います。入門の時期(春場所前)までに声をかけておきましょう。</div><button class="btn sm">新弟子を見る</button></div>'+
 '<div class="ksadv"><span class="ic y">!</span><div class="t"><b>付け人の借り受けが場所ごとに 110 万円かかっています。</b><br>関取 11 人に対して部屋の若い衆が足りません。新弟子が増えれば、この出費が減ります。</div></div>'+
 '<p class="kaku kssm" style="margin:6px 0 0">助言の中身は実際の数字から作ります。能力の高いマネージャーほど、先の見通し(1 年後の資金など)まで当て、気づくことも増えます(推定)。急ぎの助言は、場所が終わったときに部屋の知らせにも出ます。</p></div>'+
 '<div class="ksbx"><h3>前の場所のお金の出入り</h3><div class="kssm">収入 '+man(F.tin)+'</div>'+bars(F.in,F.tin)+'<div class="kssm" style="margin-top:8px">支出 '+man(F.tout)+'</div>'+bars(F.out,F.tout)+'</div>'+
 '<div class="ksbx"><h3>資金の移り変わり(年末)</h3><svg viewBox="0 0 600 170" style="width:100%;height:auto"><g font-size="11" fill="#bfae86">'+[0,5000,10000,15000,20000].map(y=>{const yy2=150-y/20000*130;return '<line x1="50" x2="590" y1="'+yy2+'" y2="'+yy2+'" stroke="#4a3f2c"/><text x="44" y="'+(yy2+4)+'" text-anchor="end">'+(y/10000)+'億</text>';}).join('')+
 '<line x1="50" x2="590" y1="163" y2="163" stroke="#e8806a" stroke-dasharray="4 3"/><text x="590" y="160" text-anchor="end" fill="#e8806a">−2,000万円で部屋を閉じる</text></g><polyline fill="none" stroke="#f0d68a" stroke-width="2.5" points="'+yy.concat([{y:'いま',m:G.money}]).map((x,i,a)=>(60+i*520/(a.length-1))+','+(150-x.m/20000*130)).join(' ')+'"/>'+yy.concat([{y:'いま',m:G.money}]).map((x,i,a)=>'<text x="'+(60+i*520/(a.length-1))+'" y="'+(140-x.m/20000*130)+'" font-size="11" fill="#f0d68a" text-anchor="middle">'+x.y.replace('年','')+'</text>').join('')+'</svg></div>';}
if(v===2){h=bar('oka')+loan+'<details class="krs" open><summary><span>前の場所の収支</span><small>差し引き +'+man(F.net)+'</small></summary><div class="ksbx" style="margin:0 8px 8px">'+finHTML(F)+'</div></details><details class="krs"><summary><span>年ごとの収支</span><small>'+yy.length+' 年</small></summary></details>';}
if(v===4){h=bar('fac')+'<div class="ksbx"><h3>部屋の施設</h3><table class="kstb"><tr><th>施設</th><th>段階</th><th>いま → 広げると</th><th></th></tr>'+
 '<tr><td>稽古場</td><td>■□□□□</td><td>稽古の伸び +0% → +4%</td><td><button class="btn sm main">広げる 300万円</button></td></tr><tr><td>医務室</td><td>■■□□□</td><td>けがの手当て +6 点 → +9 点</td><td><button class="btn sm main">広げる 700万円</button></td></tr><tr><td>食堂</td><td>■■□□□</td><td>栄養 +3 点 → +4.5 点</td><td><button class="btn sm">借りて広げる 700万円</button><br><span class="kssm">資金が足りないとき</span></td></tr><tr><td>宿舎</td><td>■■■■■</td><td>弟子 35 人まで</td><td>最高</td></tr></table>'+
 '<p class="kaku kssm">資金が足りないときは「借りて広げる」で、借り入れの窓に進みます。維持費は場所ごとに 段階 × 8 万円。</p></div>';}
pv.innerHTML='<div class="pn">'+h+'</div>';
if(v===3){pv.innerHTML='<div class="pn">'+bar('oka')+loan+'</div>';openM('<button class="btn sm x">閉じる</button><h2>お金を借りる</h2>'+
 '<label class="kaku">借りる先</label><div class="ksopt"><div class="on"><b>地元の信用金庫・銀行</b>利息 年 4.0%(推定)<br>あと 6,000 万円まで</div><div><b>後援者(タニマチ)</b>利息 年 1.0%(推定)<br>あと 2,000 万円まで<br><span class="kssm">返せないと後援者との関係が冷える</span></div><div><b>自前の建物を担保に</b>利息 年 3.0%(推定)<br>建物がある部屋だけ</div></div>'+
 '<label class="kaku">借りる金額</label><div class="btns"><button class="btn sm">500万円</button><button class="btn sm main">1,000万円</button><button class="btn sm">3,000万円</button><button class="btn sm">5,000万円</button></div>'+
 '<label class="kaku">返す期間</label><div class="btns"><button class="btn sm">3 年(18 場所)</button><button class="btn sm main">5 年(30 場所)</button><button class="btn sm">10 年(60 場所)</button></div>'+
 '<div class="ksbx"><table class="kstb"><tr><td>毎場所の返済</td><td class="r"><b>約 36 万円</b>(元金 33 万円+利息)</td></tr><tr><td>利息の合計</td><td class="r">約 102 万円</td></tr><tr><td>前の場所の差し引きとくらべて</td><td class="r">+'+man(F.net)+' → +'+man(F.net-36)+'</td></tr></table>'+
 '<p class="kaku" style="margin:6px 0 0;font-size:14px"><b>'+esc(mg.n)+'</b>「いまの収入なら無理なく返せます。施設に使えば、2 年ほどで元が取れる見込みです。」</p></div>'+
 '<div class="btns"><button class="btn main">1,000万円を借りる</button><button class="btn">やめる</button></div>');}
pv.scrollTop=0;return 1;}"""
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for v, name in ((1, 'ks1'), (2, 'ks2'), (3, 'ks3'), (4, 'ks4')):
        for nm, vp in (('pad', (1180, 820)), ('phone', (390, 844))):
            pg = br.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=2); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + f); pg.wait_for_timeout(1200)
            pg.evaluate("(s)=>{localStorage.clear();G=migrate(JSON.parse(s));applyMode(!!G.real);UI.title=false;UI.start=null;try{applySkin('urushik')}catch(e){};UI.view='keiei';render();document.querySelectorAll('.cvov').forEach(e=>e.remove());try{closeM()}catch(e){}}", sv); pg.wait_for_timeout(500)
            pg.wait_for_timeout(900); pg.evaluate("()=>{try{closeM()}catch(e){};document.querySelectorAll('.cvov').forEach(e=>e.remove());}"); pg.wait_for_timeout(300); pg.evaluate(JS, v); pg.wait_for_timeout(400)
            pg.screenshot(path=os.path.join(out, name + ('' if nm == 'pad' else '_phone') + '.png'))
            print(name, nm, errs[:2]); pg.close()
