# v511 見本:本場所のわかりやすい・盛り上がる見せ方(ダルマさん 12-18「本場所のわかりやすい 盛り上がる見せ方を検討する 重要」)
# bs1=本場所タブの上「スカウト組の土俵」(ふたりのスカウト組・7 つの星・今日の一番・大一番の札・対抗の得点)
# bs2=大一番の予告と結果の大きな札 / bs3=千秋楽のあと「来場所の番付予想」(十両昇進なるか)
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];O='samples/img/'
CSS=""".sk2{border:1px solid #c9a24a;border-radius:12px;background:#120e08;padding:12px 14px;margin:0 0 12px;color:#eadfc6;font-family:var(--kaku,sans-serif)}
.sk2 .hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.sk2 .hd b{font-size:18px;color:#f6d77a}.sk2 .hd .day{margin-left:auto;font-size:13px;color:#a99d84}
.sk2 .score{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;margin:10px 0;background:#1d160c;border-radius:10px;padding:8px 12px}
.sk2 .score .s{text-align:center}.sk2 .score .s b{display:block;font-size:30px;color:#f6d77a;line-height:1.1}.sk2 .score .s.me b{color:#8fb8f0}.sk2 .score .s small{color:#a99d84;font-size:12px}.sk2 .score .vs{font-size:13px;color:#a99d84;text-align:center}
.sk2 .grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:600px){.sk2 .grid{grid-template-columns:1fr}}
.sk2 .col h4{margin:0 0 6px;font-size:14px;color:#c9b98f}.sk2 .col.me h4{color:#8fb8f0}
.sk2 .r{border:1px solid #4a3d2a;border-radius:9px;padding:8px 10px;margin-bottom:8px;background:#1a140c;position:relative}.sk2 .r.big{border:2px solid #d9534f;background:linear-gradient(90deg,#3a1210,#1a140c)}
.sk2 .r .top{display:flex;align-items:baseline;gap:8px}.sk2 .r .nm{font-family:var(--shiko,serif);font-weight:700;font-size:18px;color:#f3e7c9}.sk2 .r .rk{font-size:12px;color:#a99d84}
.sk2 .stars{display:flex;gap:4px;margin:5px 0}.sk2 .stars i{width:18px;height:18px;border-radius:50%;border:1.5px solid #8a7d66;display:inline-block}.sk2 .stars i.w{background:#f3e7c9;border-color:#f3e7c9}.sk2 .stars i.l{background:#111;border-color:#f3e7c9;box-shadow:inset 0 0 0 4px #111,inset 0 0 0 9px #f3e7c9}.sk2 .stars i.t{border-color:#e0b44a;border-style:dashed}
.sk2 .r .line{font-size:12.5px;color:#e8d9b0}.sk2 .r .line b{color:#f6d77a}.sk2 .r .tag{position:absolute;right:8px;top:8px;font-size:12px;font-weight:700;padding:2px 8px;border-radius:10px;background:#d9534f;color:#fff}.sk2 .r .tag.g{background:#c9a24a;color:#1b1206}
.sk2 .r .bt{display:flex;gap:6px;margin-top:6px}.sk2 .r .bt button{font-size:12.5px;padding:4px 10px;border-radius:8px;border:1px solid #c9a24a;background:#2a2010;color:#f3d27a;font-family:inherit}
.sk2 .r .meter{display:inline-block;font-size:11.5px;padding:1px 8px;border-radius:9px;background:#24361f;color:#9fd18b;margin-left:6px}.sk2 .r .meter.b{background:#3a1d1d;color:#f0a0a0}
.sk2 .nav{display:flex;gap:8px;flex-wrap:wrap;margin-top:4px}.sk2 .nav button{font-family:inherit}
.bigban{position:fixed;left:50%;top:40%;transform:translate(-50%,-50%);z-index:9999;min-width:520px;text-align:center;border:3px solid #e0b44a;border-radius:16px;background:radial-gradient(circle at 50% 30%,#4a3410,#120e08);padding:22px 26px;color:#f6d77a;box-shadow:0 0 60px #e0b44a55;font-family:var(--kaku,sans-serif)}
.bigban .k{font-size:15px;color:#e8d9b0}.bigban b{display:block;font-size:40px;margin:8px 0;font-family:var(--shiko,serif)}.bigban .s{font-size:16px;color:#fff}.bigban .s em{font-style:normal;color:#f6d77a}
.yokoku{border:2px solid #d9534f;border-radius:12px;background:linear-gradient(90deg,#3a1210,#120e08);color:#f3e7c9;padding:10px 14px;margin:0 0 12px;font-family:var(--kaku,sans-serif)}.yokoku b{color:#ff8a80;font-size:17px}.yokoku .nm{font-family:var(--shiko,serif);font-size:19px;color:#fff}.yokoku small{color:#e0c0b0}
.bzy{border:1px solid #c9a24a;border-radius:12px;background:#120e08;color:#eadfc6;padding:12px 14px;font-family:var(--kaku,sans-serif)}.bzy h3{margin:0 0 8px;color:#f6d77a}.bzy table{width:100%;border-collapse:collapse;font-size:14px}.bzy td{padding:6px 8px;border-top:1px solid #3a3020}.bzy .nm{font-family:var(--shiko,serif);font-weight:700}.bzy .up{color:#8fd18b;font-weight:700}.bzy .hot{color:#ff8a80;font-weight:700}.bzy .mute{color:#a99d84;font-size:12px}"""
def shut(pg):
  for _ in range(8):
    bt=pg.locator('button:visible',has_text='わかった')
    if bt.count()==0: bt=pg.get_by_role('button',name='OK',exact=True)
    if bt.count()==0: break
    try: bt.first.click(timeout=2000)
    except Exception: break
    pg.wait_for_timeout(200)
def stars(s): return '<div class="stars">'+''.join('<i class="'+{'o':'w','x':'l','t':'t','-':''}[c]+'"></i>' for c in s)+'</div>'
def r(nm,rk,st,line,tag='',big=False,meter='',btn=True):
  return '<div class="r'+(' big' if big else '')+'">'+('<span class="tag'+(' g' if tag and not big else '')+'">'+tag+'</span>' if tag else '')+'<div class="top"><span class="nm">'+nm+'</span><span class="rk">'+rk+'</span></div>'+stars(st)+'<div class="line">'+line+meter+'</div>'+('<div class="bt"><button>▶ 土俵で見る</button><button>作戦:おすすめ</button></div>' if btn else '')+'</div>'
BAND=('<div class="sk2"><div class="hd"><b>スカウト組の土俵</b><span class="mute" style="font-size:12px;color:#a99d84">ふたりがスカウトした弟子だけ</span><span class="day">九州場所 7日目</span></div>'
 '<div class="score"><div class="s me"><b>11</b><small>峰崎部屋(あなた)の白星</small></div><div class="vs">スカウト組<br>対抗戦</div><div class="s"><b>9</b><small>間垣部屋の白星</small></div></div>'
 '<div class="grid"><div class="col me"><h4>峰崎部屋(あなた)</h4>'+
 r('天翔龍','西幕下3','ooot---','今日 4番相撲:<b>対 琴ノ若輝(幕下2)</b>。<b>勝てば十両昇進が見えてくる</b>','大一番',True,'<span class="meter">やや有利 57%</span>')+
 r('風雅','三段目41','oxot---','今日:対 朝陽(三段目40)','',False,'<span class="meter b">五分 48%</span>')+
 r('海翔','序二段12','oo-----','今日は取組なし(次は 9 日目)','',False,'',False)+
 '</div><div class="col"><h4>間垣部屋</h4>'+
 r('夢之翔','幕下12','ooot---','今日:<b>対 天翔龍?</b> いいえ:対 北勝丸(幕下13)。全勝なら十両の目安','全勝',False,'<span class="meter">有利 66%</span>')+
 r('満月丸','三段目80','xxt----','今日:対 大和(三段目79)。あと 2 敗で負け越し','',False,'<span class="meter b">やや不利 38%</span>')+
 '</div></div><div class="nav"><button class="btn main">▶▶ 次のスカウト組の取組まで</button><button class="btn">今日をまとめて見る(3 番)</button><button class="btn">星取表</button></div></div>')
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('L',1180,820),('P',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});pg.goto('file://'+f);pg.wait_for_timeout(1800)
    pg.evaluate("()=>{localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;const st=()=>{while(G.ev.length)resolveEv(G.ev[0].id,0);if(G.phase==='train')doWeek();else if(G.phase==='basho')advanceDay();else{G.ev=[];nextCycle();}};while(G.phase!=='basho')st();st();while(G.ev.length)resolveEv(G.ev[0].id,0);for(let k=0;k<6;k++){try{closeM()}catch(e){}};document.querySelectorAll('.cvov').forEach(e=>e.remove());go('basho');window.scrollTo(0,0);}")
    pg.wait_for_timeout(700);shut(pg);pg.add_style_tag(content=CSS)
    pg.evaluate("(h)=>{const app=document.getElementById('app');const t=[...app.children].find(e=>e.getBoundingClientRect().height>200&&e.getBoundingClientRect().top>60);const d=document.createElement('div');d.innerHTML=h;t.parentNode.insertBefore(d.firstChild,t);}",BAND.replace('対 天翔龍?</b> いいえ:対 ','対 '))
    pg.wait_for_timeout(200);pg.locator('.sk2').screenshot(path=O+'bs1_%s.png'%nm)
    # 予告+大きな札
    pg.evaluate("()=>{document.querySelector('.sk2').insertAdjacentHTML('beforebegin','<div class=\"yokoku\"><b>明日は大一番</b> <span class=\"nm\">天翔龍</span>(幕下3・3勝0敗)対 <span class=\"nm\">琴ノ若輝</span>(幕下2・3勝0敗)<br><small>全勝どうし。勝てば 4 連勝で十両昇進が大きく近づく。取組は土俵で、結果を伏せて見られます。</small></div>');window.scrollTo(0,0);document.body.insertAdjacentHTML('beforeend','<div class=\"bigban\"><div class=\"k\">九州場所 13日目・7番相撲</div><b>天翔龍 7戦全勝!</b><div class=\"s\">幕下3枚目で全勝。<em>十両昇進が確実</em>になりました<br><span style=\"font-size:13px;color:#e8d9b0\">目標「先に十両へ」— 来場所の番付発表で決まります</span></div></div>');}")
    pg.wait_for_timeout(300);pg.screenshot(path=O+'bs2_%s.png'%nm)
    pg.evaluate("()=>{document.querySelector('.bigban').remove();openM('<div class=\"bzy\"><h3>来場所の番付予想(千秋楽のあと)</h3><table><tr><td class=\"nm\">天翔龍</td><td>幕下3 → <span class=\"up\">十両(新十両)濃厚</span></td><td class=\"mute\">7戦全勝・幕下15枚目以内の全勝</td></tr><tr><td class=\"nm\">夢之翔</td><td>幕下12 → <span class=\"hot\">十両の当落線</span></td><td class=\"mute\">6勝1敗。十両から落ちる人の数しだい</td></tr><tr><td class=\"nm\">風雅</td><td>三段目41 → 三段目上位</td><td class=\"mute\">5勝2敗</td></tr><tr><td class=\"nm\">満月丸</td><td>三段目80 → 序二段へ落ちそう</td><td class=\"mute\">2勝5敗</td></tr></table><div class=\"mute\" style=\"margin-top:8px\">予想です。決まるのは番付編成会議(番付発表の日)。</div><div class=\"btns\" style=\"margin-top:10px\"><button class=\"btn main\">閉じる</button></div></div>');}")
    pg.wait_for_timeout(300);pg.screenshot(path=O+'bs3_%s.png'%nm)
    pg.close()
  b.close()
