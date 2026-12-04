# v381 -> v382:新弟子の札を押すと、くわしい中身をポップアップ(窓)で開く(見本 scr16、ダルマさん「ポップアップで開く 実施」12-04)
# 閉じる:右上の「閉じる」・窓の外・Esc。窓の中のボタンを押して画面が作り直されても、同じ候補を開いたまま。画面は patches/np385_ui.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=381;\nconst SAVE='sumoManager381',SAVE380", "const APPV=382;\nconst SAVE='sumoManager382',SAVE381='sumoManager381',SAVE380")
rep('[SAVE380,SAVE379', '[SAVE381,SAVE380,SAVE379')
rep('<title>Grand Sumo Manager v381', '<title>Grand Sumo Manager v382')
js = open(os.path.join(here, 'np385_ui.js'), encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
