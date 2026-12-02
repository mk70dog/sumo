# v323 -> v324:スタッフタブを見やすく(見本 st2。ダルマさん「2」)。中身は patches/st327_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=323;\nconst SAVE='sumoManager323',SAVE322", "const APPV=324;\nconst SAVE='sumoManager324',SAVE323='sumoManager323',SAVE322")
rep('[SAVE322,SAVE321', '[SAVE323,SAVE322,SAVE321')
rep('<title>Grand Sumo Manager v323', '<title>Grand Sumo Manager v324')
rep('</body>\n</html>', open(os.path.join(here, 'st327_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
