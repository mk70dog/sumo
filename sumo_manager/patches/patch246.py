# v242 -> v243:取組の再生を全画面のポップアップで(ダルマさん「取り組み動画再生はポップアップで全画面で表示 サンプル」→ 見本 fs1〜fs3 →「3」)。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=242;\nconst SAVE='sumoManager242',SAVE241", "const APPV=243;\nconst SAVE='sumoManager243',SAVE242='sumoManager242',SAVE241")
rep('[SAVE241,SAVE240', '[SAVE242,SAVE241,SAVE240')
rep('<title>Grand Sumo Manager v242', '<title>Grand Sumo Manager v243')
ui = open(os.path.join(here, 'fs243_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', ui + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
