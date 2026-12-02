# v327 -> v328:明日の取組を、今日の結果を見なくても見られるようにする(ダルマさん「選択なしで可能にする」)。中身は patches/nx331_ui.js。
import sys, os
src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=327;\nconst SAVE='sumoManager327',SAVE326", "const APPV=328;\nconst SAVE='sumoManager328',SAVE327='sumoManager327',SAVE326")
rep('[SAVE326,SAVE325', '[SAVE327,SAVE326,SAVE325')
rep('<title>Grand Sumo Manager v327', '<title>Grand Sumo Manager v328')
rep("function popOn(){try{return localStorage.getItem('smPop')!=='0';}catch(e){return true;}}", "function popOn(){return false;}")  # 保存の消えた端末でも窓にならないように
rep('</body>\n</html>', open(os.path.join(here, 'nx331_ui.js'), encoding='utf-8').read() + '</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
