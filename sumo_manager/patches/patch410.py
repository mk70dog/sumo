# v406 -> v407:部屋タブの絵の左右を、最初の画面の左の帯と同じ藍色に(見本 hb410b、ダルマさん 12-05「トップ画面の左側の青の感じを部屋タブの両サイドも同じように」→「B」)
# 欄(.hbp)の板をなくし、絵(.hbs)の左右のはしから藍色(18,32,58)がだんだん消える帯を :before/:after で敷く。どの着せかえでも同じ。
# 欄の板は v114 の漆黒の半透明(body.sk-… .hbleft .hbp に !important)より強くするため #app を付ける。欄が絵の下に並ぶ狭い形(.hbs.nar。スマホ・iPad 縦)では帯を出さず、欄も今までどおり。
# 見本の道具 tools/mkhb410samples.py
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=406;\nconst SAVE='sumoManager406',SAVE405", "const APPV=407;\nconst SAVE='sumoManager407',SAVE406='sumoManager406',SAVE405")
rep('[SAVE405,SAVE404', '[SAVE406,SAVE405,SAVE404')
rep('<title>Grand Sumo Manager v406', '<title>Grand Sumo Manager v407')
I = '18,32,58'
css = ('<style id="hb410">/* v407 部屋タブの絵の左右を藍色の帯に(見本 hb410b) */'
  '.hbs:not(.nar):before,.hbs:not(.nar):after{content:"";position:absolute;top:0;bottom:0;width:32%;z-index:1;pointer-events:none}'
  '.hbs:not(.nar):before{left:0;background:linear-gradient(90deg,rgba(I,.96) 0%,rgba(I,.9) 70%,rgba(I,0))}'
  '.hbs:not(.nar):after{right:0;background:linear-gradient(270deg,rgba(I,.96) 0%,rgba(I,.9) 70%,rgba(I,0))}'
  'html body #app .hbs:not(.nar) .hbslot .hbp{background:transparent!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;border-color:transparent!important;box-shadow:none!important}'
  '</style>').replace('I', I)
rep('</body>\n</html>', css + '\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
