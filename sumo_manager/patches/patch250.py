# v246 -> v247:全画面の再生の東西の札の四股名を縦書きに(ダルマさん「四股名は縦書きにする」・iPad の写真)。
#   札の字の部分(.tx)を縦書きにし、東西の印・四股名・番付と成績を右から順に並べる。四股名は折り返さない。
#   あわせて、決まり手の札(.kmo)が出ている間は東西の札を薄くする(写真で決まり手の札と東の札が重なっていた)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=246;\nconst SAVE='sumoManager246',SAVE245", "const APPV=247;\nconst SAVE='sumoManager247',SAVE246='sumoManager246',SAVE245")
rep('[SAVE245,SAVE244', '[SAVE246,SAVE245,SAVE244')
rep('<title>Grand Sumo Manager v246', '<title>Grand Sumo Manager v247')
css = ('<style>/* v247 東西の札の四股名を縦書きに・決まり手の札が出ている間は薄く */'
       '#fsov .wcc{align-items:stretch;transition:opacity .3s}'
       '#fsov .wcc .tx{writing-mode:vertical-rl;display:flex;flex-direction:row;align-items:flex-start;gap:4px;white-space:nowrap}'
       '#fsov .wcc .sd{padding:4px 1px;font-size:10px;line-height:1}'
       '#fsov .wcc .nm{font-size:clamp(14px,1.9vw,24px);letter-spacing:2px;overflow:visible;text-overflow:clip}'
       '#fsov .wcc .ln{font-size:clamp(9px,.95vw,11px);line-height:1.3}'
       '#fsov .dhw:has(.kmo) .wcc{opacity:.18}</style>\n')
rep('</body>\n</html>', css + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
