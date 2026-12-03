# v360 -> v361:稽古タブをわかりやすく(見本 samples/keiko364_a_*)。中身は patches/kt364_ui.js(描いたあとに並べ替える)
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=360;\nconst SAVE='sumoManager360',SAVE359", "const APPV=361;\nconst SAVE='sumoManager361',SAVE360='sumoManager360',SAVE359")
rep('[SAVE359,SAVE358', '[SAVE360,SAVE359,SAVE358')
rep('<title>Grand Sumo Manager v360', '<title>Grand Sumo Manager v361')
js = open(os.path.join(here,'kt364_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
