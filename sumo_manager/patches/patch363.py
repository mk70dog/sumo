# v359 -> v360:二人相撲は親と子の進め方のうち短いほうに合わせる。中身は patches/ak363_ui.js と mpHostTick の置き換え
import sys, os
here=os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n: raise SystemExit('一致数 %d (期待 %d): %r' % (c, n, old[:120]))
    s = s.replace(old, new)
rep("const APPV=359;\nconst SAVE='sumoManager359',SAVE358", "const APPV=360;\nconst SAVE='sumoManager360',SAVE359='sumoManager359',SAVE358")
rep('[SAVE358,SAVE357', '[SAVE359,SAVE358,SAVE357')
rep('<title>Grand Sumo Manager v359', '<title>Grand Sumo Manager v360')
rep("const k=m.act;m.act=null;", "const k=(typeof mpPickAct==='function'?mpPickAct(m.act,(g.n===m.n&&g.ready)?g.act:null):m.act);m.act=null;", 2)
js = open(os.path.join(here,'ak363_ui.js'),encoding='utf-8').read()
rep('</body>\n</html>', '<script>' + js + '</script>\n</body>\n</html>')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
