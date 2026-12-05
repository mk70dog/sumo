# v413 -> v414:ほかのタブの選んでいるボタンも藍色に(見本 on416 の z。ダルマさん 12-06「残りの 2 つも藍色にそろえる」)
# 稽古タブの小ボタン(.kseg button.on 赤 #9a2b1d)→ 藍+金のふち・白い字。スタッフ・経営・記録の小タブ(.krt button.on 金)と、
# ダルマさん 12-06 0:20「赤を蒼に変える」(稽古タブの写真)で足した:番付ごとの見出し(.kgh 赤 #c0503a → 蒼)、育つ環境の帯が悪いとき(.kenv.bad の左の線・点数・「とても悪い」)、
# 育つ環境の詳しい画面の弱い所(.cr・.row.low・棒)。
# 新弟子タブの「今年の候補/見守りの名簿」(.srt button.on 金。on416 の見本に入っていた)→ 藍+金のふち・金の字。見本の道具 tools/mkon416samples.py
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=413;\nconst SAVE='sumoManager413',SAVE412", "const APPV=414;\nconst SAVE='sumoManager414',SAVE413='sumoManager413',SAVE412")
rep('[SAVE412,SAVE411', '[SAVE413,SAVE412,SAVE411')
rep('<title>Grand Sumo Manager v413', '<title>Grand Sumo Manager v414')
css = ('<style id="on416">/* v414 ほかのタブの選んでいるボタンも藍色に(見本 on416 z) */'
  'html body #app .kseg button.on{background:rgb(18,32,58)!important;color:#fff!important;border-color:#c9a24a!important}'
  'html body #app .srt button.on,html body #app .krt button.on{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#c9a24a!important}'
  'html body #app .kg .kgh,html body #app .kg .kgh b,html body #app .kg .kgh small{color:#8fb4ea!important}'
  'html body #app .kenv.bad{border-left-color:#3f6fb8!important}html body #app .kenv.bad em,html body #app .kenv.bad .lv,html body #app .kenv .lv{color:#8fb4ea!important}'
  'html body #app .cr,html body #app .cr small{color:#8fb4ea!important}html body #app .row.low{border-left-color:#3f6fb8!important}html body #app .row.low .bar i{background:#3f6fb8!important}'
  '</style>')
rep('</body>\n</html>', css + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
