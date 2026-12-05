# v414 -> v415:力士の窓の水色を蒼に(ダルマさん 12-06「水色を蒼に変える」。力士の窓の「能力・状態」タブの写真)
# .rtabs の選んでいるタブ(水色 #8fb0e0 の地)→ 藍 rgb(18,32,58)+金の字、タブの下の線 → 蒼 #3f6fb8。同じ水色の地の .evb button.on(育つ環境の切りかえ)も同じに。
# 字の水色(見出し・番付など。暗い地で読むための色)はそのまま。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=414;\nconst SAVE='sumoManager414',SAVE413", "const APPV=415;\nconst SAVE='sumoManager415',SAVE414='sumoManager414',SAVE413")
rep('[SAVE413,SAVE412', '[SAVE414,SAVE413,SAVE412')
rep('<title>Grand Sumo Manager v414', '<title>Grand Sumo Manager v415')
css = ('<style id="rt418">/* v415 力士の窓の水色を蒼に */'
  'html body .rtabs{border-bottom-color:#3f6fb8!important}'
  'html body .rtabs button.on,html body .evb button.on{background:rgb(18,32,58)!important;color:#f6d77a!important;border-color:#3f6fb8!important}'
  '</style>')
rep('</body>\n</html>', css + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
