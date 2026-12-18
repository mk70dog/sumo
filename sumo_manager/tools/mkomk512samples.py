# v509 見本:おまかせ二人相撲(ダルマさん 12-18「二人相撲のモードを追加 おまかせ2人相撲 …」→ 設計案 → 出来事は大事なものだけ・場所ごとに進める・勝った人が次を選ぶ・連れて行くのは 3 人まで)
# omk1=二人相撲の最初の画面 / omk2=始める窓 / omk3=部屋タブの上のスカウト比べ / omk4=目標達成の窓
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];O='samples/img/'
CSS=""".omk{font-family:var(--kaku,sans-serif);color:#eadfc6}.omk h3{font-size:16px;color:#f6d77a;margin:12px 0 6px;letter-spacing:.05em}
.omk .st{display:flex;gap:8px;align-items:center;margin:4px 0}.omk .no{width:22px;height:22px;border-radius:50%;background:#c9a24a;color:#1b1206;display:inline-flex;align-items:center;justify-content:center;font-weight:700;font-size:13px;flex:none}
.omk .pick{display:flex;gap:10px;align-items:center;border:1px solid #c9a24a;border-radius:8px;padding:8px 12px;background:#1b1408}.omk .pick b{font-size:17px;color:#f6d77a}.omk .pick small{color:#a99d84}
.omk .kids{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.omk .kid{border:1px solid #5a4c36;border-radius:8px;padding:6px 8px;background:#211a10;font-size:13px}.omk .kid b{display:block;font-size:15px;color:#f3e7c9}.omk .kid small{color:#a99d84}
.omk .goal{border:1px solid #e0b44a;border-radius:8px;padding:8px 12px;background:linear-gradient(90deg,#3a2c0c,#1b1408)}.omk .goal b{color:#f6d77a;font-size:16px}
.omk .au{display:grid;grid-template-columns:1fr 1fr;gap:4px 14px;font-size:13px}.omk .au span:before{content:'✓ ';color:#5cb85c}.omk .au span.me:before{content:'★ ';color:#e0b44a}
.omk .mute{color:#a99d84;font-size:12px}
.skb{margin:0 0 12px;border:1px solid #c9a24a;border-radius:10px;background:#16120b;padding:10px 14px;font-family:var(--kaku,sans-serif);color:#eadfc6}
.skb .hd{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}.skb .hd b{font-size:17px;color:#f6d77a}.skb .hd .g{border:1px solid #e0b44a;border-radius:12px;padding:1px 10px;font-size:13px;color:#f6d77a}.skb .hd .mute{color:#a99d84;font-size:12px;margin-left:auto}
.skb .two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px}.skb .pl{border:1px solid #5a4c36;border-radius:8px;padding:8px 10px;background:#211a10}.skb .pl.me{border-color:#5d8ed0}
.skb .pl .t{display:flex;justify-content:space-between;font-size:14px}.skb .pl .t b{font-size:15px}.skb .pl .w{color:#f6d77a;font-weight:700}
.skb .row{display:grid;grid-template-columns:5.5em 1fr 4.2em;gap:6px;align-items:center;font-size:12.5px;margin-top:5px}.skb .bar{height:8px;border-radius:4px;background:#ffffff1a;position:relative;overflow:hidden}.skb .bar i{position:absolute;left:0;top:0;bottom:0;background:#c9a24a}.skb .bar.b i{background:#5d8ed0}
.skb .nm{font-family:var(--shiko,serif);font-weight:700}.skb .ft{margin-top:6px;font-size:12px;color:#a99d84}
.gw .gl{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}.gw .gl button{text-align:left;border:1px solid #5a4c36;border-radius:8px;background:#211a10;color:#eadfc6;padding:8px 10px;font-family:inherit}.gw .gl button b{display:block;color:#f3e7c9;font-size:15px}.gw .gl button small{color:#a99d84;font-size:12px}.gw .gl button.on{border-color:#e0b44a;background:#3a2c0c}
.gw .won{font-size:18px;color:#f6d77a;text-align:center;margin:6px 0}"""
def shut(pg):
  for _ in range(8):
    bt=pg.locator('button:visible',has_text='わかった')
    if bt.count()==0: bt=pg.get_by_role('button',name='OK',exact=True)
    if bt.count()==0: break
    try: bt.first.click(timeout=2000)
    except Exception: break
    pg.wait_for_timeout(200)
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,w,h in [('L',1180,820),('P',390,844)]:
    pg=b.new_page(viewport={'width':w,'height':h});pg.goto('file://'+f);pg.wait_for_timeout(1800)
    pg.get_by_text('二人相撲',exact=False).first.click();pg.wait_for_timeout(700)
    pg.evaluate("""()=>{const bt=[...document.querySelectorAll('button')].find(x=>x.textContent.startsWith('親になる'));const n=bt.cloneNode(true);n.innerHTML='<b>おまかせ二人相撲</b><small>スカウトと本場所だけ。ほかは親方におまかせ</small>';bt.after(n);}""")
    pg.screenshot(path=O+'omk1_%s.png'%nm)
    # 始める窓
    pg.add_style_tag(content=CSS)
    pg.evaluate("""()=>{
      openM('<div class="omk"><h2>おまかせ二人相撲を始める</h2>'+
      '<h3><span class="no">1</span> 独立する部屋を選ぶ</h3><div class="pick"><div><b>伊勢ヶ濱部屋</b> から独立 → <b>新しい部屋</b><br><small>ふたりとも実在の部屋を 1 つずつ。同じ部屋は選べません。</small></div><button class="btn sm" style="margin-left:auto">部屋を選ぶ</button></div>'+
      '<h3><span class="no">2</span> 連れて行く弟子(幕下以下から 3 人・自動)</h3><div class="kids"><div class="kid"><b>伯桜鵬山</b><small>幕下12・21 歳</small></div><div class="kid"><b>錦富海</b><small>三段目40・19 歳</small></div><div class="kid"><b>翠浪</b><small>序二段8・17 歳</small></div></div><div class="mute" style="margin-top:4px">若くて伸びしろのある順に選びます。実際の独立も、連れて行くのは内弟子 3 人ほど。</div>'+
      '<h3><span class="no">3</span> 最初の目標</h3><div class="goal"><b>自分でスカウトした弟子を、先に十両へ</b><div class="mute">年数の制限なし。達成したら勝った人が次の目標を選んで続けます。</div></div>'+
      '<h3><span class="no">4</span> 親方におまかせ</h3><div class="au"><span>稽古(親方・部屋付き親方)</span><span>週の予定・外出</span><span>お金・後援会・スタッフ</span><span>付け人・部屋の悩みごと</span><span>週の出来事(大事なものだけ聞く)</span><span>本場所の作戦(おすすめ作戦)</span><span class="me">新弟子のスカウト=あなた</span><span class="me">スカウトした弟子の取組=あなた</span></div>'+
      '<div class="btns" style="margin-top:12px"><button class="btn main">この形で始める</button><button class="btn">やめる</button></div></div>');}""")
    pg.wait_for_timeout(300);pg.screenshot(path=O+'omk2_%s.png'%nm)
    pg.evaluate("()=>{closeM();localStorage.clear();newGameReal('高田川');UI.title=0;UI.start=0;while(G.ev.length)resolveEv(G.ev[0].id,0);for(let k=0;k<5;k++){try{closeM()}catch(e){}};go('home');window.scrollTo(0,0)}")
    pg.wait_for_timeout(800);shut(pg)
    for _ in range(6):
      pg.evaluate("()=>{try{closeM()}catch(e){};document.querySelectorAll('.cvov').forEach(e=>e.remove())}");pg.wait_for_timeout(150)
    pg.add_style_tag(content=CSS)
    pg.evaluate("""()=>{const m=document.querySelector('#app .hbs')||document.querySelector('#app .hm6g');const d=document.createElement('div');d.className='skb';
      const row=(lab,v,mx,t,bl)=>'<div class="row"><span>'+lab+'</span><span class="bar'+(bl?' b':'')+'"><i style="width:'+Math.round(v/mx*100)+'%"></i></span><span>'+t+'</span></div>';
      d.innerHTML='<div class="hd"><b>スカウト比べ</b><span class="g">目標 2:スカウトした弟子を先に幕内へ</span><span class="mute">2029年 春場所・稽古 第2週</span></div>'+
      '<div class="two"><div class="pl me"><div class="t"><b>あなた(高田川から独立)</b><span class="w">勝ち 1</span></div>'+row('入門させた',6,10,'6 人',1)+row('いちばん上',0,1,'')+'<div class="row"><span>いちばん上</span><span class="nm">天翔龍</span><span>十両9</span></div>'+row('幕内まで',5,9,'あと 4 枚',1)+'</div>'+
      '<div class="pl"><div class="t"><b>ハルさん(佐渡ヶ嶽から独立)</b><span class="w">勝ち 0</span></div>'+row('入門させた',8,10,'8 人')+'<div class="row"><span>いちばん上</span><span class="nm">琴光輝</span><span>幕下2</span></div>'+row('幕内まで',2,9,'十両から')+'</div></div>'+
      '<div class="ft">これまで:目標 1「先に十両へ」=あなたの勝ち(2028年 九州場所、天翔龍)。押すとスカウトした弟子の一覧へ。</div>';
      d.querySelectorAll('.row').forEach(r=>{if(r.textContent==='いちばん上')r.remove();});m.parentNode.insertBefore(d,m);}""")
    pg.wait_for_timeout(200)
    pg.locator('.skb').screenshot(path=O+'omk3_%s.png'%nm)
    pg.evaluate("""()=>{openM('<div class="omk gw"><h2>目標達成</h2><div class="won">🎉 天翔龍(あなたがスカウト)が新十両!<br><small class="mute">目標 1「先に十両へ」はあなたの勝ち。勝ち 1 − 0</small></div>'+
      '<h3>次の目標を選んでください(勝った人が選びます)</h3><div class="gl">'+
      [['先に幕内へ','スカウトした弟子が新入幕'],['もう 1 人を十両へ','2 人目の関取を先に'],['先に三役へ','小結・関脇'],['先に幕内優勝','いちばん難しい'],['先に大関へ',''],['先に横綱へ','']].map((x,i)=>'<button class="'+(i===0?'on':'')+'"><b>'+x[0]+'</b><small>'+x[1]+'</small></button>').join('')+
      '</div><div class="btns" style="margin-top:12px"><button class="btn main">この目標で続ける</button></div><div class="mute">相手がこの場所のうちに選ばないときは「先に幕内へ」になります。</div></div>');}""")
    pg.wait_for_timeout(300);pg.screenshot(path=O+'omk4_%s.png'%nm)
    pg.close()
  b.close()
