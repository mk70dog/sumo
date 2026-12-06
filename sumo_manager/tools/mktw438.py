from playwright.sync_api import sync_playwright
CSS='''body{margin:0;background:#1d1a16;font-family:"Hiragino Sans","Noto Sans CJK JP",sans-serif;color:#e8e2d6;padding:18px;width:900px}
h2{color:#e7b94a;font-size:20px;margin:0 0 10px}.st{color:#8a9ab0;font-size:13px;margin:16px 0 4px}
.trbox{margin:6px 0;padding:12px 14px;border:1px solid #3a4f6a;border-radius:10px;background:#0f1620}.trbox h4{margin:0 0 8px;font-size:15px;color:#9cc3f0}
.mute{color:#8a9ab0;font-size:13px}
/* A */
.sa{font-size:16px;line-height:1.6}.sa b{color:#f2d27a}.qc{display:flex;gap:10px;margin-top:8px}.qc div{flex:1;border:1px solid #4a6a90;border-radius:10px;padding:8px 12px;background:#13202e}.qc div i{font-style:normal;color:#9cc3f0;font-size:20px;margin-right:6px}
.big{display:flex;align-items:center;gap:14px;border:2px solid #c9a24a;border-radius:12px;padding:10px 14px;background:#1f1a10}.big .nm{font-size:22px;font-weight:800;color:#f2d27a}.big .mk{font-size:30px;font-weight:800;color:#7fd18b}.big .why{font-size:13px;color:#cbd8e8}
.tip{margin-top:8px;font-size:13px;color:#e8c46a;background:#2a2310;border-radius:8px;padding:6px 10px}
/* B */
table{width:100%;border-collapse:collapse;font-size:15px}td,th{padding:6px 8px;border-bottom:1px solid #26354a;text-align:left}th{color:#8a9ab0;font-weight:400;font-size:12px}
tr.dim td{color:#56657a}tr.cand td:first-child{color:#e8e2d6}tr.hit{background:#2a2310}tr.hit td{color:#f2d27a;font-weight:700}
.tg{display:inline-block;padding:2px 10px;border-radius:10px;font-size:13px}.t1{background:#1e3350;color:#9cc3f0}.t2{background:#c9a24a;color:#1d1a16;font-weight:700}.t0{color:#56657a}
.m{font-weight:800;font-size:17px}.mg{color:#7fd18b}.my{color:#e8c46a}.mr{color:#e07a6a}
/* C */
.steps{display:flex;align-items:center;gap:6px;margin-bottom:10px;font-size:13px;color:#8a9ab0}.dot{width:26px;height:26px;border-radius:50%;border:2px solid #4a5a70;display:flex;align-items:center;justify-content:center;font-size:12px}.dot.on{background:#3d6ea8;border-color:#3d6ea8;color:#fff}.ln{width:40px;height:2px;background:#4a5a70}.ln.on{background:#3d6ea8}
.chips{display:flex;gap:10px;align-items:center}.chip{font-size:18px;padding:8px 16px;border-radius:24px;border:2px solid #9cc3f0;color:#e8f0fa;background:#13202e}.or{color:#8a9ab0}
.gold{display:inline-block;font-size:20px;font-weight:800;padding:8px 18px;border-radius:24px;background:#c9a24a;color:#1d1a16}
.meter{display:flex;gap:4px;margin-top:10px;align-items:center;font-size:14px}.meter span{width:60px;height:10px;border-radius:5px;background:#2a3648}.meter span.f{background:#7fd18b}
'''
A=['''<div class="st">会う前</div><div class="trbox"><h4>本人が大事にしていること</h4><div class="sa">まだわかりません。<span class="mute">会いに行くと、少しずつわかってきます。</span></div></div>
<div class="st">1 回会ったあと</div><div class="trbox"><h4>本人が大事にしていること</h4><div class="sa">次の <b>どちらか</b> のようです。もう一度会うとはっきりします。</div>
<div class="qc"><div><i>?</i>親方の人柄</div><div><i>?</i>学校の先輩</div></div></div>
<div class="st">2 回会ったあと</div><div class="trbox"><h4>本人が大事にしていること</h4>
<div class="big"><div><div class="mute">いちばん大事にしているのは</div><div class="nm">親方の人柄</div></div><div style="margin-left:auto;text-align:right"><div class="mute">うちの部屋は</div><div class="mk">◎ よく合う</div></div></div>
<div class="why" style="margin-top:6px;font-size:13px;color:#cbd8e8">わけ:親方の人望が高い・親方が自分で会いに行った</div>
<div class="tip">効くひと押し:「親方が直接頼む」</div></div>''']
B=['''<div class="st">1 回会ったあと</div><div class="trbox"><h4>本人が大事にしていること</h4>
<table><tr><th>大事にしていそうなこと</th><th>本人</th><th>うちの部屋</th></tr>
<tr class="cand"><td>親方の人柄</td><td><span class="tg t1">候補</span></td><td class="m mg">◎</td></tr>
<tr class="dim"><td>関取が多い</td><td><span class="tg t0">ちがう</span></td><td class="m my">○</td></tr>
<tr class="dim"><td>同じ県の兄弟子</td><td><span class="tg t0">ちがう</span></td><td class="m mr">△</td></tr>
<tr class="cand"><td>学校の先輩</td><td><span class="tg t1">候補</span></td><td class="m mr">△</td></tr>
<tr class="dim"><td>稽古の厳しさ</td><td><span class="tg t0">ちがう</span></td><td class="m my">○</td></tr></table>
<div class="mute" style="margin-top:6px">候補は 2 つ。もう一度会うと 1 つに決まります。◎○△ は、うちの部屋が合っているか。</div></div>
<div class="st">2 回会ったあと</div><div class="trbox"><h4>本人が大事にしていること</h4>
<table><tr><th>大事にしていそうなこと</th><th>本人</th><th>うちの部屋</th></tr>
<tr class="hit"><td>親方の人柄</td><td><span class="tg t2">これ!</span></td><td class="m mg">◎</td></tr>
<tr class="dim"><td>関取が多い</td><td></td><td class="m my">○</td></tr>
<tr class="dim"><td>同じ県の兄弟子</td><td></td><td class="m mr">△</td></tr>
<tr class="dim"><td>学校の先輩</td><td></td><td class="m mr">△</td></tr>
<tr class="dim"><td>稽古の厳しさ</td><td></td><td class="m my">○</td></tr></table></div>''']
C=['''<div class="st">1 回会ったあと</div><div class="trbox"><h4>本人が大事にしていること</h4>
<div class="steps"><div class="dot on">1</div><div class="ln on"></div><div class="dot">2</div><span style="margin-left:8px">会った回数 1/2 ・あと 1 回で決まる</span></div>
<div class="chips"><span class="chip">親方の人柄</span><span class="or">か</span><span class="chip">学校の先輩</span></div></div>
<div class="st">2 回会ったあと</div><div class="trbox"><h4>本人が大事にしていること</h4>
<div class="steps"><div class="dot on">1</div><div class="ln on"></div><div class="dot on">2</div><span style="margin-left:8px">わかりました</span></div>
<span class="gold">親方の人柄</span>
<div class="meter">うちの部屋との合い具合 <span class="f"></span><span class="f"></span><span class="f"></span><b style="color:#7fd18b;margin-left:6px">◎ よく合う</b></div></div>''']
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':936,'height':600},device_scale_factor=2)
  for nm,t,body in [('tw1','案 1:ことばで書く',A[0]),('tw2','案 2:一覧表(うちの部屋の合い具合も全部)',B[0]),('tw3','案 3:しぼりこみの進み具合',C[0])]:
    pg.set_content('<style>'+CSS+'</style><h2>'+t+'</h2>'+body);pg.screenshot(path=f'/mnt/user-data/outputs/{nm}.png',full_page=True)
  b.close()
