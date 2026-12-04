# v379 -> v380:新弟子タブの新しい候補に印(ダルマさん「新しい候補には マークをつける サンプル」→ 見本 scr15a〜c →「scr15c」12-04)
# 不具合も直す:v194 の「新」の印が札(v363)より前に名前へ付いていたため、名前に「新」がくっつき、顔の絵と素質の札が出ず、「新しい候補」の見出しも空になっていた。
# v194 の新弟子タブの分を止め、patches/nw384_ui.js(MODE='c')で札のあとに付ける:新しい候補を先にまとめ、名前の前に朱の判子「新」、札の左に朱の線。
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=379;\nconst SAVE='sumoManager379',SAVE378", "const APPV=380;\nconst SAVE='sumoManager380',SAVE379='sumoManager379',SAVE378")
rep('[SAVE378,SAVE377', '[SAVE379,SAVE378,SAVE377')
rep('<title>Grand Sumo Manager v379', '<title>Grand Sumo Manager v380')
rep("window.nwMark=function(){if(UI.view==='scout')mkS();", "window.nwMark=function(){/* v380 新弟子タブの分は nw384 で付ける */if(false&&UI.view==='scout')mkS();")
js = open(os.path.join(here, 'nw384_ui.js'), encoding='utf-8').read().replace('__MODE__', 'c')
rep('</body>\n</html>', '<script>/* v380 */' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
