# v238 -> v239:本場所の画面で、取組の欄の中で流れる一番の「実況のひとこと」が 1 文字ずつの縦書きのようになって切れていた(ダルマさん「動画の解説が切れて見えない」)。
#  原因:欄が狭いと .dhbox の 2 列(土俵 260〜420px+解説)のうち解説の列が 1 文字幅しか残らない。欄の中(.dhin)では解説を土俵の下に置く。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=238;\nconst SAVE='sumoManager238',SAVE237", "const APPV=239;\nconst SAVE='sumoManager239',SAVE238='sumoManager238',SAVE237")
rep('[SAVE237,SAVE236', '[SAVE238,SAVE237,SAVE236')
rep('<title>Grand Sumo Manager v238', '<title>Grand Sumo Manager v239')
CSS = """<style>/* v239:欄の中の一番は、実況のひとことを土俵の下に横書きで */
.dhin .dhbox{grid-template-columns:1fr!important;gap:6px}.dhin .dhbox>div:first-child{max-width:520px;width:100%}
.dhin .dhph{writing-mode:horizontal-tb!important;min-height:2.6em}.dhin .dhph li.now{font-size:15px;line-height:1.5;white-space:normal;word-break:normal}</style>"""
rep('</body>\n</html>', CSS + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
