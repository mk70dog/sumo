from playwright.sync_api import sync_playwright
CSS='''body{margin:0;background:#15120e;font-family:"Hiragino Sans","Noto Sans CJK JP",sans-serif;color:#e9dcc0;padding:16px;width:1100px}
h2.t{color:#e7b94a;font-size:20px;margin:0 0 6px}.cap{color:#9a8a6a;font-size:13px;margin:0 0 12px}
.pn{border:1px solid #3a3024;border-radius:10px;background:#1b1712;padding:12px 14px;margin-bottom:12px}
.tabs{display:flex;gap:8px;margin:4px 0 12px}.tabs span{border:1px solid #8a7040;border-radius:18px;padding:6px 14px;font-size:14px;color:#e7c46a}.tabs span.on{background:#1d2a44;border-color:#3d6ea8;color:#9cc3f0}
.bd{display:inline-block;font-size:11px;background:#c9a24a;color:#1d1a16;border-radius:9px;padding:1px 7px;margin-left:4px;font-weight:700}
.row{display:flex;gap:10px}.c{flex:1;border:1px solid #4a3c26;border-radius:10px;padding:10px;background:#211b13;position:relative}
.fc{display:flex;gap:10px;align-items:center}.fc .im{width:40px;height:60px;border-radius:4px;background:linear-gradient(#cfc2a4,#8c7a5a)}
.nm{font-size:18px;font-weight:800}.mute{color:#9a8a6a;font-size:12px}
.chip{display:inline-block;font-size:13px;padding:3px 10px;border-radius:12px;margin:6px 6px 0 0;font-weight:700}
.today{background:#c9a24a;color:#1d1a16}.tom{background:#1d3a66;color:#cfe3ff;border:1px solid #5d8ed0}.off{background:#2a2620;color:#8a7d66;border:1px dashed #5a4c36}
.win{color:#f08a7a}.lose{color:#9cc3f0}
.glow{border:2px solid #e7b94a;box-shadow:0 0 0 3px rgba(231,185,74,.25)}
.rib{position:absolute;top:-10px;left:10px;background:#e7b94a;color:#1d1a16;font-size:12px;font-weight:800;padding:2px 10px;border-radius:10px}
.note{border:1px dashed #5a4c36;border-radius:8px;padding:8px 12px;color:#bba98a;font-size:14px;margin-top:8px}
.sched{display:flex;gap:3px;margin-top:6px}.sched i{width:18px;height:18px;border-radius:4px;border:1px solid #4a3c26;font-style:normal;font-size:10px;display:flex;align-items:center;justify-content:center;color:#7a6c54}
.sched i.w{background:#f2e4c4;color:#1d1a16}.sched i.l{background:#3a3024}.sched i.td{outline:2px solid #e7b94a}.sched i.tm{border:2px dashed #5d8ed0}.sched i.no{background:transparent}
.big{font-size:15px;font-weight:800}
'''
A='''<h2 class="t">案 1:いちばん上に「注目の選手」の帯(どの小タブでも出る)</h2><p class="cap">5 日目の取組の前。今日(4 日目)の結果と明日(5 日目)の予定を、一人ずつ札で並べる。色:金=今日取った、青=明日取組あり、点線=取組なし。</p>
<div class="pn"><div class="mute" style="margin-bottom:6px">★ 注目の選手</div><div class="row">
<div class="c"><div class="fc"><div class="im"></div><div><div class="nm">熱海富士</div><div class="mute">関脇・4勝0敗</div></div></div>
<span class="chip today">今日 ○ 勝ち(寄り切り)</span><span class="chip tom">明日 取組あり:安青錦(大関)</span></div>
<div class="c"><div class="fc"><div class="im"></div><div><div class="nm">三重ノ富士</div><div class="mute">幕下29・0勝2敗</div></div></div>
<span class="chip off">今日 取組なし</span><span class="chip tom">明日 取組あり:大凜山</span></div>
<div class="c"><div class="fc"><div class="im"></div><div><div class="nm">宮富士</div><div class="mute">序ノ口20・1勝0敗</div></div></div>
<span class="chip today">今日 ● 負け</span><span class="chip off">明日は取組なし</span></div></div></div>
<div class="tabs"><span class="on">明日の取組<span class="bd">★2</span></span><span>取組板・星取表</span><span>部屋の星取表</span><span>優勝争い</span><span>過ごし方</span></div>'''
B='''<h2 class="t">案 2:一覧の中で目立たせる(金の枠+帯)</h2><p class="cap">「明日の取組」「今日の結果」の小タブで、注目の選手の札を金の枠で光らせ、いちばん上にまとめる。取組がない注目の選手は、その下に一行で知らせる。</p>
<div class="tabs"><span class="on">明日の取組<span class="bd">★2</span></span><span>取組板・星取表</span><span>部屋の星取表</span></div>
<div class="pn"><div class="big" style="color:#e7b94a;margin-bottom:12px">★ 注目の選手の明日(5 日目)の取組</div><div class="row">
<div class="c glow"><span class="rib">★ 明日 取組あり</span><div class="nm" style="margin-top:6px">熱海富士 <span class="mute">関脇・4-0</span></div><div style="margin-top:8px">対 <b>安青錦</b> <span class="mute">大関・2勝2敗</span></div><div class="mute" style="margin-top:6px">互角・作戦 おまかせ</div></div>
<div class="c glow"><span class="rib">★ 明日 取組あり</span><div class="nm" style="margin-top:6px">三重ノ富士 <span class="mute">幕下29・0-2</span></div><div style="margin-top:8px">対 <b>大凜山</b> <span class="mute">幕下32・0勝2敗</span></div><div class="mute" style="margin-top:6px">有利・作戦 おまかせ</div></div>
<div class="c" style="opacity:.0"></div></div>
<div class="note">宮富士(序ノ口20)は、明日は取組がありません。幕下以下は 15 日で 7 番です。</div></div>'''
C='''<h2 class="t">案 3:注目の選手の「15 日の予定表」</h2><p class="cap">いちばん上に一人 1 行。15 日のます目で、白=勝ち・黒=負け・金の枠=今日・青い点線=明日の取組・空き=取組なし。幕下以下が何日目に取るかがひと目でわかる。</p>
<div class="pn"><div class="mute" style="margin-bottom:8px">★ 注目の選手の予定(4 日目まで)</div>
<div style="display:grid;grid-template-columns:200px 1fr 260px;gap:8px 12px;align-items:center">
<div><b>熱海富士</b> <span class="mute">関脇 4-0</span></div><div class="sched"><i class="w">1</i><i class="w">2</i><i class="w">3</i><i class="w td">4</i><i class="tm">5</i><i>6</i><i>7</i><i>8</i><i>9</i><i>10</i><i>11</i><i>12</i><i>13</i><i>14</i><i>15</i></div><div><span class="chip today" style="margin:0">今日 勝ち</span> <span class="chip tom" style="margin:0">明日 安青錦</span></div>
<div><b>三重ノ富士</b> <span class="mute">幕下29 0-2</span></div><div class="sched"><i class="l">1</i><i class="no">2</i><i class="l">3</i><i class="no td">4</i><i class="tm">5</i><i>6</i><i>7</i><i>8</i><i>9</i><i>10</i><i>11</i><i>12</i><i>13</i><i>14</i><i>15</i></div><div><span class="chip off" style="margin:0">今日 なし</span> <span class="chip tom" style="margin:0">明日 大凜山</span></div>
<div><b>宮富士</b> <span class="mute">序ノ口20 1-1</span></div><div class="sched"><i class="no">1</i><i class="w">2</i><i class="no">3</i><i class="l td">4</i><i class="no">5</i><i>6</i><i>7</i><i>8</i><i>9</i><i>10</i><i>11</i><i>12</i><i>13</i><i>14</i><i>15</i></div><div><span class="chip today" style="margin:0">今日 負け</span> <span class="chip off" style="margin:0">明日 なし</span></div>
</div></div>'''
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':1132,'height':500},device_scale_factor=1.5)
  for nm,body in [('os1',A),('os2',B),('os3',C)]:
    pg.set_content('<style>'+CSS+'</style>'+body);pg.screenshot(path=f'/mnt/user-data/outputs/{nm}.png',full_page=True)
  b.close()
