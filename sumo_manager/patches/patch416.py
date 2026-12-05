# v412 -> v413:新弟子タブの「新」の判子のほかの赤を蒼(藍)に(見本 sc419a。ダルマさん 12-06「新 以外の赤を蒼にする サンプル」→「a」)
# 選んでいる並べ方・しぼるボタン(.sxbar/.ckbar button.on)、新しい候補の左の線(.nwc2)、「前回見てから 新しい候補」の枠(.nwbar2)、
# 取り合いの枠(.nr.nc.hot2)を蒼に。説明の「赤い枠=ほかの部屋も強く狙っている」→「青い枠=…」。見本の道具 tools/mksc419samples.py
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=412;\nconst SAVE='sumoManager412',SAVE411", "const APPV=413;\nconst SAVE='sumoManager413',SAVE412='sumoManager412',SAVE411")
rep('[SAVE411,SAVE410', '[SAVE412,SAVE411,SAVE410')
rep('<title>Grand Sumo Manager v412', '<title>Grand Sumo Manager v413')
rep('赤い枠=ほかの部屋も強く狙っている(取り合い)', '青い枠=ほかの部屋も強く狙っている(取り合い)')
css = ('<style id="sc419">/* v413 新弟子タブ:「新」の判子のほかの赤を蒼に(見本 sc419a) */'
  'html body #app .sxbar button.on,html body #app .ckbar button.on{background:rgb(18,32,58)!important;color:#fff!important;border-color:#c9a24a!important}'
  'html body #app .nr.nwc2{border-left-color:#3f6fb8!important}'
  'html body #app .nwbar2{border-color:#3f6fb8!important;background:rgba(18,32,58,.7)!important}html body #app .nwbar2 b{color:#9cc3f0!important}'
  'html body #app .nl .nr.nc.hot2{border-color:#3f6fb8!important;box-shadow:0 0 0 1px #3f6fb855!important}'
  '</style>')
rep('</body>\n</html>', css + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
