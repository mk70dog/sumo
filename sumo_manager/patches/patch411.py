# v407 -> v408:読み込み中に古い形の最初の画面が出ないように(ダルマさん 12-05 20:52「またこの画面が最初に開いた」=v407 でも黒い題の箱と下の 3 枚の札)
# 原因:本体 48.8MB のうち、最初の画面を描く render() は先頭から約 5MB の所。そのあと絵や追加の仕組み 43MB を読み終えてから、
#   最後にある左の帯の script(mn409)が動く。iPad で読み込みに時間がかかる間、古い形が見えていた(Chrome は一瞬なので見えない)。
# 直し方:<head> に「読み終わるまで(html に c3ready が付くまで)最初の画面の題・ボタンを隠し、『読み込み中』を出す」CSS を置く。
#   c3ready は mn409 の最後で付ける。念のため window の load でも付ける(script が動かなかったときに隠れたままにならない)。
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=407;\nconst SAVE='sumoManager407',SAVE406", "const APPV=408;\nconst SAVE='sumoManager408',SAVE407='sumoManager407',SAVE406")
rep('[SAVE406,SAVE405', '[SAVE407,SAVE406,SAVE405')
rep('<title>Grand Sumo Manager v407', '<title>Grand Sumo Manager v408')
head = ('<style id="c3wait">/* v408 読み終わるまで最初の画面の題・ボタンを隠す */'
  'html:not(.c3ready) body.st-top #app>.st-title,html:not(.c3ready) body.st-top #app>.st-go,html:not(.c3ready) body.st-top #app>.st-tr{visibility:hidden}'
  'html:not(.c3ready) body.st-top #app:after{content:"読み込み中…";position:fixed;left:0;top:0;bottom:0;width:min(400px,40vw);z-index:4;display:flex;align-items:center;justify-content:center;'
  'background:linear-gradient(90deg,rgba(18,32,58,.96) 0%,rgba(18,32,58,.92) 75%,rgba(18,32,58,0));color:#e7c165;font:18px/1.6 serif;letter-spacing:.2em}'
  '@media(max-width:700px){html:not(.c3ready) body.st-top #app:after{width:100%;background:rgba(18,32,58,.85)}}'
  '</style><script>window.addEventListener("load",function(){document.documentElement.classList.add("c3ready");});</script>\n</head>')
rep('</head>', head)
rep("window.c3Top=c3Top;c3Safe();", "window.c3Top=c3Top;c3Safe();document.documentElement.classList.add('c3ready');")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
